"""Fastest maze shortest-path solver.

Reads the single .in file in $MAKEFUN_INPUT_DIR (default /input), which
holds one or more grid mazes separated by an empty line, and writes one
answer per maze (fewest moves S to E, or -1) to the matching .out file
in $MAKEFUN_OUTPUT_DIR (default /output).

Method: bidirectional breadth-first search, one whole level at a time,
always expanding the smaller frontier. Each maze becomes a byte grid
with a wall row padded above and below; the newline at each row's end
is itself a wall, so no move can wrap around an edge and the inner
loop needs no bounds checks. The grid bytes are mutated in place as the visited set: '.' is an
open unvisited cell, and 2/3 mark cells visited from S/E (S and E
themselves are marked before the search starts). A maze with no walls at
all is answered directly with the Manhattan distance.
"""

import os


def solve(chunk):
    w = chunk.find(b"\n")
    if w < 0:
        w = len(chunk)
    stride = w + 1
    s = chunk.find(b"S")
    e = chunk.find(b"E")
    if chunk.find(b"#") < 0:
        return abs(s // stride - e // stride) + abs(s % stride - e % stride)
    g = bytearray(b"#" * stride)
    g += chunk
    g += b"#" * (stride + 1)
    s += stride
    e += stride
    g[s] = 2
    g[e] = 3
    fa = [s]
    fb = [e]
    da = 0
    db = 0
    while fa and fb:
        if len(fa) <= len(fb):
            total = da + db + 1
            nf = []
            ap = nf.append
            for c in fa:
                n = c - 1
                v = g[n]
                if v == 46:
                    g[n] = 2
                    ap(n)
                elif v == 3:
                    return total
                n = c + 1
                v = g[n]
                if v == 46:
                    g[n] = 2
                    ap(n)
                elif v == 3:
                    return total
                n = c - stride
                v = g[n]
                if v == 46:
                    g[n] = 2
                    ap(n)
                elif v == 3:
                    return total
                n = c + stride
                v = g[n]
                if v == 46:
                    g[n] = 2
                    ap(n)
                elif v == 3:
                    return total
            fa = nf
            da += 1
        else:
            total = da + db + 1
            nf = []
            ap = nf.append
            for c in fb:
                n = c - 1
                v = g[n]
                if v == 46:
                    g[n] = 3
                    ap(n)
                elif v == 2:
                    return total
                n = c + 1
                v = g[n]
                if v == 46:
                    g[n] = 3
                    ap(n)
                elif v == 2:
                    return total
                n = c - stride
                v = g[n]
                if v == 46:
                    g[n] = 3
                    ap(n)
                elif v == 2:
                    return total
                n = c + stride
                v = g[n]
                if v == 46:
                    g[n] = 3
                    ap(n)
                elif v == 2:
                    return total
            fb = nf
            db += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = [str(solve(chunk)) for chunk in data.rstrip(b"\n").split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
