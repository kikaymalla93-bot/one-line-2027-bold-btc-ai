#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt — exactly one line, at most 180 characters.

Why this line is checkable: Bitcoin's 2027 high is public market data
($250,000 either happens or it does not), and MicroStrategy's BTC
holdings are public filings, so "out-buys MicroStrategy" is a number
anyone can verify. No hedge, no essay.
"""

from pathlib import Path

# The prediction: a concrete price threshold ($250,000), a named event
# inside 2027 (the first AI-run fund out-buying MicroStrategy), and a
# claim a reader in 2027 can check and call wrong.
LINE = "Bitcoin tops $250,000 in 2027 when the first AI-run fund out-buys MicroStrategy — machines, not men, set the price."


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line must be 1-180 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the line, nothing else.
    out.write_text(LINE, encoding="utf-8")
    # Verify what was written: exactly one line, 1-180 characters.
    written = out.read_text(encoding="utf-8")
    assert written == LINE, "written file does not match the line"
    assert "\n" not in written and 1 <= len(written) <= 180
    print(f"Wrote {len(written)}-character line to {out}")


if __name__ == "__main__":
    main()
