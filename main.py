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

assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars, gate is 1-280"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
