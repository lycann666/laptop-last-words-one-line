#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one funny line: a dying laptop's last words at 1% battery.

The line was chosen by a 20-candidate pairwise gate (see BUILD-BRIEF.md):
the laptop reading its will — the cat inherits the warm spot on the
keyboard, the laptop inherits the drawer where dead tech goes. It opens on
the explicit last 1% so it is unmistakably a dying laptop speaking, and it
avoids every stock premise the judge brief names (chargers, saving work,
the light at the end of the tunnel) plus the crowded Chrome-tabs family.

Output contract (RULES.txt): one English line, 1-120 UTF-8 characters, not
only whitespace, written to /output/entry.txt.
"""

import os
import sys
import tempfile
from pathlib import Path

LINE = "1% left. Tell the cat she gets my warm spot—I get the drawer."

MAX_CHARS = 120
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the sealed gate exactly: 1-120 chars, one line, real text."""
    if not line.strip():
        raise ValueError("line is empty or only whitespace")
    if line != line.strip():
        raise ValueError("line must not carry leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # must be valid UTF-8 text


def write_atomically(out: Path, text: str) -> None:
    """Write via a sibling temp file + rename, so a dying process (fittingly)
    can never leave a half-written entry for the judge to read.

    Permissions matter as much as content: tempfile.mkstemp creates its
    file mode 0600, and the grader runs as a different user, so an entry
    left at 0600 is unreadable and the run is rejected even though the
    line itself is valid (that exact failure killed the first submission).
    Force mode 0644 on the temp file before the rename, and re-assert it
    on the final path, so /output/entry.txt is world-readable no matter
    what umask the harness runs with.
    """
    out.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=out.parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, out)
        os.chmod(out, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def emit(out: Path) -> str:
    validate(LINE)
    write_atomically(out, LINE + "\n")
    # The grader reads as another user: refuse to report success unless
    # the entry is actually world-readable (mode 0644), not just written.
    mode = out.stat().st_mode & 0o777
    if mode != 0o644:
        raise ValueError(f"entry.txt mode is {mode:04o}, expected 0644")
    # Round-trip verify: what the judge reads is exactly the gated line.
    written = out.read_text(encoding="utf-8").rstrip("\n")
    validate(written)
    if written != LINE:
        raise ValueError("round-trip mismatch: file content differs from LINE")
    return written


def main(argv: list[str]) -> int:
    # Belt and braces on permissions: a restrictive harness umask (e.g.
    # 0077) would otherwise make every output file owner-only.
    os.umask(0o022)
    # Hard gate from RULES.txt: the sealed scorer only accepts 1-120
    # characters, so fail loudly here rather than ship an invalid line.
    assert 1 <= len(LINE) <= MAX_CHARS, f"LINE is {len(LINE)} chars, cap is {MAX_CHARS}"
    if argv == ["--check"]:
        # Dry-run gate check without touching /output (used in local QA).
        validate(LINE)
        print(f"ok: {len(LINE)}/{MAX_CHARS} chars, one line")
        return 0
    if argv:
        print(f"usage: {Path(sys.argv[0]).name} [--check]", file=sys.stderr)
        return 2
    try:
        out = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
        print(emit(out))
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
