import os

# The printer excuse: it did not die, it protested.
# 400 copies of the error is the escalation everyone recognises.
# The one needed page held hostage is the deadline pain.
# One breath, one laugh, no technical explanation.
# Revised: protest framing kept, wording tightened.
LINE = (
    "The printer didn't die, it staged a protest: it printed 400 copies "
    "of 'PC LOAD LETTER' and kept the one page we needed as a hostage."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
