import os
import tempfile
from pathlib import Path

LINE = "She typed long enough for my instant noodles to go soggy, then the dots left. Bold of us both to overcook it."


def main():
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    fd, tmp_name = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
            f.flush()
            os.fsync(f.fileno())
        # mkstemp makes the file 0600, the grader needs to read entry.txt
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
