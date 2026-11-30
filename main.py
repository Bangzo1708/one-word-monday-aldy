"""One Word Monday — make.fun entry (program/v1).

Writes a single word describing Monday to /output/entry.txt.

The word: "reentry".
After two days floating free, Monday is atmospheric re-entry — the
sudden return of gravity, heat and pressure. It is the shock of the
weekend ending, not just being tired. One word, no explanation needed.
"""

import os
import tempfile

WORD = "reentry"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Atomic write: a reader never sees a half-written entry.
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(WORD)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
