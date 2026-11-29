"""Local approval and spending ledger for paid media requests."""

from contextlib import closing, contextmanager
from hashlib import sha256
import json
import sqlite3

from .media import MediaProviderError


def _units(value):
    if type(value) is not int or value < 0:
        raise ValueError("Spending amounts must be nonnegative integer units.")
    return value


def _fingerprint(url, payload):
    request = json.dumps([url, payload], sort_keys=True, separators=(",", ":"))
    return sha256(request.encode()).hexdigest()


class SpendingLedger:
    """Use one ledger per channel and run. fal uses USD micros, ElevenLabs uses credits."""

    def __init__(self, path):
        self.path = path
        with self._transaction() as db:
            db.execute("CREATE TABLE IF NOT EXISTS budgets (provider TEXT PRIMARY KEY, cap INTEGER)")
            db.execute("""
                CREATE TABLE IF NOT EXISTS approvals (
                    id TEXT PRIMARY KEY, provider TEXT NOT NULL, fingerprint TEXT NOT NULL,
                    ceiling INTEGER NOT NULL, reserved INTEGER, actual INTEGER
                )
            """)

    @contextmanager
    def _transaction(self):
        with closing(sqlite3.connect(self.path, isolation_level="IMMEDIATE")) as db, db:
            db.execute("BEGIN IMMEDIATE")
            yield db

    def set_budget(self, provider, units):
        """Set a run's cap once, before authorizing requests."""
        with self._transaction() as db:
            db.execute("INSERT INTO budgets VALUES (?, ?)", (provider, _units(units)))

    def approve(self, approval_id, provider, url, payload, ceiling):
        """Record an explicit human approval of the request and maximum charge."""
        if not approval_id:
            raise ValueError("An approval ID is required.")
        with self._transaction() as db:
            db.execute(
                "INSERT INTO approvals VALUES (?, ?, ?, ?, NULL, NULL)",
                (approval_id, provider, _fingerprint(url, payload), _units(ceiling)),
            )

    def reserve(self, approval_id, provider, url, payload, quote):
        if quote is None:
            raise MediaProviderError("A current provider estimate is required.")
        _units(quote)
        with self._transaction() as db:
            row = db.execute(
                "SELECT provider, fingerprint, ceiling, reserved FROM approvals WHERE id = ?",
                (approval_id,),
            ).fetchone()
            if row is None or row[:2] != (provider, _fingerprint(url, payload)) or row[3] is not None:
                raise MediaProviderError("An unused approval matching the exact request is required.")
            ceiling = row[2]
            if quote > ceiling:
                raise MediaProviderError("The estimate exceeds the approved amount.")
            cap = db.execute("SELECT cap FROM budgets WHERE provider = ?", (provider,)).fetchone()
            spent = db.execute(
                """SELECT COALESCE(SUM(COALESCE(actual, reserved)), 0)
                   FROM approvals WHERE provider = ?""", (provider,),
            ).fetchone()[0]
            if cap is None or spent + ceiling > cap[0]:
                raise MediaProviderError("The request exceeds the remaining provider budget.")
            db.execute("UPDATE approvals SET reserved = ? WHERE id = ?", (ceiling, approval_id))

    def reconcile(self, approval_id, actual):
        """Record a verified charge once. Unknown outcomes keep their reservation."""
        with self._transaction() as db:
            changed = db.execute(
                """UPDATE approvals SET actual = ?
                   WHERE id = ? AND reserved IS NOT NULL AND actual IS NULL""",
                (_units(actual), approval_id),
            ).rowcount
            if changed != 1:
                raise MediaProviderError("No unsettled reservation matches the approval.")
