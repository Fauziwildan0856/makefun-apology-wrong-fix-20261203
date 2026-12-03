"""Write the entry for make.fun's "The Apology After the Wrong Fix" bounty.

The program writes one short apology line to
``$MAKEFUN_OUTPUT_DIR/entry.txt``. Standard library only, no network,
fully deterministic: the same text is written on every run.
"""

import os

ENTRY = (
    "Sorry \u2014 I was so sure I'd fixed the login bug that I reset "
    "everyone's password to prove it, including yours. Twice."
)


def main() -> None:
    # Fail loudly instead of writing an entry the gate would refuse:
    # the sealed scorer only accepts 1-200 non-blank characters.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
