import os
import tempfile

LINE = (
    "I opened the fridge at midnight just for water \u2014 spoon in hand \u2014 "
    "and the leftover cake, somehow smaller than it was at 11:30, "
    "politely pretended this was my first visit."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.replace(tmp_path, entry_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
