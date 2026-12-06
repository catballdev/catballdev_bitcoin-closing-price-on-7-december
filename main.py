"""Emit the competition entry line deterministically to MAKEFUN_OUTPUT_DIR/entry.txt.

Reads line.txt beside this module, writes its exact UTF-8 bytes to entry.txt
inside MAKEFUN_OUTPUT_DIR (defaulting to /output), and sets mode 0644.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output when unset or empty."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Read line.txt beside this script and write it as entry.txt with mode 0644."""
    # Resolve relative to this script so invocations from any working directory work.
    base_dir = Path(__file__).resolve().parent
    line_path = base_dir / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    # Preserve exact UTF-8 bytes and trailing newline so output remains deterministic.
    entry_bytes = line_path.read_bytes()
    output_path.write_bytes(entry_bytes)
    # Apply explicit world-readable permissions regardless of the caller's umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
