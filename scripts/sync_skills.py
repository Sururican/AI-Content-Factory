"""Generate Codex skill discovery files from the repository's shared skills."""

import argparse
from pathlib import Path
import shutil
import sys


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills"
DESTINATION = ROOT / ".agents" / "skills"


def inventory(directory: Path) -> tuple[set[Path], dict[Path, bytes]]:
    """Read a regular directory tree without traversing links or junctions."""
    directories: set[Path] = set()
    files: dict[Path, bytes] = {}
    if directory.resolve() != directory:
        raise ValueError(f"Expected a local directory path: {directory}")
    if not directory.exists():
        return directories, files
    for entry in directory.iterdir():
        if entry.resolve() != entry or entry.is_symlink():
            raise ValueError(f"Links are unsupported in the skill tree: {entry}")
        if entry.is_dir():
            relative = entry.relative_to(directory)
            directories.add(relative)
            nested_directories, nested_files = inventory(entry)
            directories.update(relative / path for path in nested_directories)
            files.update({relative / path: data for path, data in nested_files.items()})
        else:
            files[entry.relative_to(directory)] = entry.read_bytes()
    return directories, files


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without writing.")
    args = parser.parse_args()

    try:
        expected_dirs, expected_files = inventory(SOURCE)
        for skill in SOURCE.iterdir():
            if skill.is_dir() and skill.relative_to(SOURCE) / "SKILL.md" not in expected_files:
                raise ValueError(f"Missing SKILL.md in {skill}")
        actual_dirs, actual_files = inventory(DESTINATION)
        if args.check:
            if (actual_dirs, actual_files) != (expected_dirs, expected_files):
                print("Run python scripts/sync_skills.py to refresh Codex skills.", file=sys.stderr)
                return 1
            print("Codex skills match the shared source.")
            return 0

        DESTINATION.mkdir(parents=True, exist_ok=True)
        for path in actual_files.keys() - expected_files.keys():
            (DESTINATION / path).unlink()
        for path in sorted(actual_dirs - expected_dirs, key=lambda path: len(path.parts), reverse=True):
            (DESTINATION / path).rmdir()
        for path in expected_dirs:
            (DESTINATION / path).mkdir(parents=True, exist_ok=True)
        for path, data in expected_files.items():
            if actual_files.get(path) != data:
                shutil.copyfile(SOURCE / path, DESTINATION / path)
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Skill sync failed: {error}", file=sys.stderr)
        return 1

    print("Codex skills synchronized.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())