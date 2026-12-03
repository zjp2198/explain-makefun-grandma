"""Entry for a make.fun judged-artifact bounty: writes one explanation to entry.txt.

The explanation is addressed to a grandma who has never heard of make.fun:
a village fair where people team up with robot helpers to build clever
gadgets, enter them in contests, and everyone watches the judging out in
the open — the best ones win real money. The output path honours
MAKEFUN_OUTPUT_DIR so the judge harness can point it at /output;
defaulting to /output keeps the local run identical to the judged run.
"""
import os

LINE = "Grandma, picture a village fair: people team up with robot helpers to build clever gadgets, enter them in contests, and everyone watches the judging out in the open — the best ones win real money. That's make.fun, sweetheart."

MAX_CHARS = 280

# The entry must be a single line: no newline, no leading/trailing whitespace.
assert "\n" not in LINE and LINE == LINE.strip(), "entry must be one clean line"
assert 1 <= len(LINE) <= MAX_CHARS, (
    f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
)

def write_entry(out_dir, line):
    """Write one line of text to entry.txt inside out_dir (creating it)."""
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir, LINE)

if __name__ == "__main__":
    main()
