import glob
import os

# Byte-level scan: only the six ASCII brackets count, every other
# byte (UTF-8 text, BOM, NUL, emoji) is ignored entirely.
PAIRS = {40: 41, 91: 93, 123: 125}  # ( [ { -> their closers
CLOSERS = {41, 93, 125}


def balanced(line):
    stack = []
    for byte in line:
        if byte in PAIRS:
            stack.append(PAIRS[byte])
        elif byte in CLOSERS:
            if not stack or stack.pop() != byte:
                return False
    return not stack


def solve(data):
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    return b"".join(b"true\n" if balanced(line) else b"false\n" for line in lines)


def main():
    inputs = sorted(glob.glob("/input/*.in"))
    os.makedirs("/output", exist_ok=True)
    for path in inputs:
        name = os.path.basename(path)[:-3] + ".out"
        with open(path, "rb") as f:
            data = f.read()
        with open(os.path.join("/output", name), "wb") as f:
            f.write(solve(data))


if __name__ == "__main__":
    raise SystemExit(main())
