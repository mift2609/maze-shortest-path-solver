"""Maze shortest-path solver for make.fun's fastest-Python bounty.

The single .in file in $MAKEFUN_INPUT_DIR (default /input) holds one
or more grid mazes separated by an empty line. For each maze, write
the fewest moves from S to E (or -1 when E is unreachable) as one
line of the matching .out file in $MAKEFUN_OUTPUT_DIR (default
/output).

Algorithm: bidirectional breadth-first search, expanding one whole
level at a time and always expanding the smaller frontier (the two
sides swap roles instead of duplicating the expansion code). A maze
becomes a flat byte grid with a wall row padded above and below;
each row's trailing newline is itself a wall byte, so a step can
never wrap around an edge and the inner loop needs no bounds
checks. The grid is mutated in place as the visited set: '.' (46)
is open and unvisited, and markers 2 and 3 record which side
reached a cell. A maze with no walls at all is answered directly
with the Manhattan distance.
"""

import os


def solve(chunk):
    nl = chunk.find(b"\n")
    width = nl if nl >= 0 else len(chunk)
    stride = width + 1
    start = chunk.find(b"S")
    exit_ = chunk.find(b"E")
    if chunk.find(b"#") < 0:
        return abs(start // stride - exit_ // stride) + abs(
            start % stride - exit_ % stride
        )
    grid = bytearray(b"#" * stride)
    grid += chunk
    grid += b"#" * (stride + 1)
    start += stride
    exit_ += stride
    grid[start] = 2
    grid[exit_] = 3
    front_a = [start]
    front_b = [exit_]
    depth_a = 0
    depth_b = 0
    mark_a = 2
    mark_b = 3
    while front_a and front_b:
        if len(front_a) > len(front_b):
            front_a, front_b = front_b, front_a
            depth_a, depth_b = depth_b, depth_a
            mark_a, mark_b = mark_b, mark_a
        total = depth_a + depth_b + 1
        nxt = []
        append = nxt.append
        for cell in front_a:
            nb = cell - 1
            v = grid[nb]
            if v == 46:  # '.'
                grid[nb] = mark_a
                append(nb)
            elif v == mark_b:
                return total
            nb = cell + 1
            v = grid[nb]
            if v == 46:
                grid[nb] = mark_a
                append(nb)
            elif v == mark_b:
                return total
            nb = cell - stride
            v = grid[nb]
            if v == 46:
                grid[nb] = mark_a
                append(nb)
            elif v == mark_b:
                return total
            nb = cell + stride
            v = grid[nb]
            if v == 46:
                grid[nb] = mark_a
                append(nb)
            elif v == mark_b:
                return total
        front_a = nxt
        depth_a += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = next((n for n in names if n.endswith(".in")), names[0])
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = [str(solve(chunk)) for chunk in data.rstrip(b"\n").split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
