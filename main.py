import os

ENTRY = (
    "I am holding between floors 7 and 8 because the man in 7B keeps "
    "stabbing my door-close button like it owes him money; his 9 a.m. "
    "can start without him."
)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
                f.write(ENTRY + "\n")
            return
        except OSError:
            pass
    fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(fallback, exist_ok=True)
    with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
