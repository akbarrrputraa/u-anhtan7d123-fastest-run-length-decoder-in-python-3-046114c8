import os
import re
from operator import mul

split = re.compile(rb"([a-z])").split


class Counts(dict):
    """Count bytes -> int, cached; small counts are prefilled.

    Most pairs carry a small count, so a dict hit in C beats int()
    per pair. Larger counts are parsed once via __missing__ and
    then cached too.
    """

    def __missing__(self, key):
        value = int(key)
        self[key] = value
        return value


def decode(data):
    counts = Counts((str(i).encode(), i) for i in range(1, 20))
    parts = split(data)
    return b"".join(map(mul, parts[1::2], map(counts.__getitem__, parts[2::2])))


def main():
    try:
        name = os.listdir("/input")[0]
    except (FileNotFoundError, IndexError):
        import sys

        sys.stdout.buffer.write(decode(sys.stdin.buffer.read()) + b"\n")
        return
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    fd = os.open("/output/" + out_name, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.writev(fd, [decode(data), b"\n"])
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
