"""Write the one-word-for-Monday entry to the output directory.

Why a blend and not a plain adjective: one-word winners are almost
never descriptions of the feeling ("dreadful", "tiring") -- they are
portmanteaus or reframings that give the thing a persona. "Mondoom"
keeps Monday in the word so the judge cannot miss the target, and
fuses it with the doom the day is famous for.

The entry is exactly one word standing in for Monday. It is a blend of
"Monday" and "doom": the week's first day, named as the dread it
carries, in the blend-word shape that wins one-word bounties (a
familiar word fused with a second one that gives it a persona). The
program checks the sealed gate (1 to 20 characters, exactly one word,
no spaces) before writing anything, then writes the text to entry.txt
inside the output directory the harness provides through
MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "Mondoom"

MAX_CHARS = 20


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1 to 20 characters, got %d" % len(text))
    if len(text.split()) != 1:
        raise SystemExit("entry must be exactly one word")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    try:
        os.chmod(path, 0o644)
    except PermissionError:
        pass


if __name__ == "__main__":
    main()
