from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import unittest
from unittest.mock import patch

from content_factory.media import MediaProviderError
from content_factory.media_adapters import ElevenLabsSpeech
from content_factory.spending import SpendingLedger


class SpendingTests(unittest.TestCase):
    url = "https://api.elevenlabs.io/v1/text-to-speech/test?output_format=mp3_44100_128"
    payload = {"text": "Hallo", "language_code": "de", "model_id": "eleven_flash_v2_5"}

    def setUp(self):
        directory = self.enterContext(TemporaryDirectory())
        self.path = Path(directory) / "budget.sqlite3"
        self.ledger = SpendingLedger(self.path)
        self.ledger.set_budget("elevenlabs", 10)

    def approve(self, approval_id, ceiling=6):
        self.ledger.approve(approval_id, "elevenlabs", self.url, self.payload, ceiling)

    def reserve(self, approval_id, quote):
        self.ledger.reserve(approval_id, "elevenlabs", self.url, self.payload, quote)

    def test_caps_and_reconciliation_survive_reopening(self):
        self.approve("one")
        self.approve("two")
        self.reserve("one", 5)
        self.ledger = SpendingLedger(self.path)
        with self.assertRaisesRegex(MediaProviderError, "remaining"):
            self.reserve("two", 5)
        self.ledger.reconcile("one", 4)
        self.reserve("two", 5)
        with self.assertRaisesRegex(MediaProviderError, "unused approval"):
            self.reserve("one", 5)

    def test_unknown_and_increased_estimates_are_blocked(self):
        self.approve("one")
        with self.assertRaisesRegex(MediaProviderError, "current provider estimate"):
            self.reserve("one", None)
        with self.assertRaisesRegex(MediaProviderError, "approved amount"):
            self.reserve("one", 7)

    def test_concurrent_reservations_cannot_exceed_cap(self):
        self.approve("one")
        self.approve("two")

        def attempt(approval_id):
            try:
                self.reserve(approval_id, 5)
            except MediaProviderError:
                return False
            return True

        with ThreadPoolExecutor(max_workers=2) as workers:
            self.assertEqual(sorted(workers.map(attempt, ("one", "two"))), [False, True])

    @patch.dict(os.environ, {"ELEVENLABS_API_KEY": "synthetic"})
    @patch("content_factory.media_adapters._request")
    def test_adapter_binds_approval_and_holds_unknown_charge(self, request):
        self.approve("one")
        voice = ElevenLabsSpeech(ledger=self.ledger)
        with self.assertRaisesRegex(MediaProviderError, "exact request"):
            voice.synthesize("Changed", "test", "de", approval_id="one", quote=5)
        request.assert_not_called()
        request.side_effect = MediaProviderError("transport error")
        with self.assertRaisesRegex(MediaProviderError, "transport error"):
            voice.synthesize("Hallo", "test", "de", approval_id="one", quote=5)
        self.approve("two")
        with self.assertRaisesRegex(MediaProviderError, "remaining"):
            self.reserve("two", 5)
        request.assert_called_once()
