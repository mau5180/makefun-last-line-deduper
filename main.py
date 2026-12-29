"""Entry program."""

import os, sys, select
def read_input():
    for p in ["/input/input.txt","/input/data.txt","/input/test.txt","input.txt","data.txt"]:
        if os.path.isfile(p):
            return open(p, encoding="utf-8").read()
    if os.path.isdir("/input"):
        for n in sorted(os.listdir("/input")):
            p = os.path.join("/input", n)
            if os.path.isfile(p):
                return open(p, encoding="utf-8").read()
    try:
        if select.select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.read()
    except Exception:
        pass
    return ""
def write_output(text):
    for d in ["/output", "."]:
        try:
            os.makedirs(d, exist_ok=True)
            for n in ["output.txt", "entry.txt"]:
                with open(os.path.join(d, n), "w", encoding="utf-8") as f:
                    f.write(text)
        except OSError:
            pass
    sys.stdout.write(text)


def solve(text):
    lines = text.splitlines()
    last = {}
    for i, line in enumerate(lines):
        last[line] = i
    kept = [line for i, line in enumerate(lines) if last[line] == i]
    return "\n".join(kept) + ("\n" if kept else "")
if __name__ == "__main__":
    write_output(solve(read_input()))

