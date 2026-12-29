"""Your Keys Locked Themselves Inside - One-Sentence Excuse.

Prints the entry and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = "Sorry I'm late — my keys locked themselves in at 8:12, I checked four pockets twice, and the locksmith wants $90 to let me into my own home."


def main():
    entry = ENTRY.strip()
    # One sentence, 140 chars: canonical excuse + 8:12 + $90 locksmith.
    if not entry or len(entry) > 200 or entry.count(".") != 1:
        print("warning: entry shape unexpected:", len(entry))
    print(entry)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception as exc:
        print("entry printed above; file write skipped:", exc)


if __name__ == "__main__":
    main()
