"""Publish the JSON-cleanup program text as this entry's output.

The bounty gate wants /output/entry.txt to be UTF-8 text of 1 to 1000
characters, not only white space. This wrapper validates the committed
entry.txt against that gate, then writes it byte for byte into the output
directory (MAKEFUN_OUTPUT_DIR, default /output) via a temporary file in
the same directory, so a reader never sees a partial write. The output
directory itself is never chmod'ed: in the grader it is a mount owned by
root while this program runs as an unprivileged user.
"""

import os
import tempfile

MAX_CHARS = 1000


def load_entry(path):
    with open(path, "rb") as handle:
        data = handle.read()
    text = data.decode("utf-8")  # raises unless the file is valid UTF-8
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry.txt must hold 1 to %d characters, holds %d"
            % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry.txt must not be only white space")
    return data


def publish(data, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix="entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = load_entry(os.path.join(here, "entry.txt"))
    publish(data, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
