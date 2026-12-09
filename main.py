#!/usr/bin/env python3
"""64-Maze Blitz - fastest solver.
Reads a batch of mazes (stdin, or /input/<id>.in files if stdin is empty)
and writes, per maze, the minimum 4-directional steps from S to E, or -1.
Format per maze: R C, then R lines using '.', '#', 'S', 'E'.
"""
import os, sys
from collections import deque

def bfs(grid, R, C, s, e):
    if s == e: return 0
    flat = "".join(grid)
    visited = bytearray(R * C)
    dq = deque([s]); visited[s] = 1
    dist = 0
    while dq:
        dist += 1
        for _ in range(len(dq)):
            u = dq.popleft()
            r, c = divmod(u, C)
            # neighbours
            if r > 0:
                v = u - C
                if not visited[v] and flat[v] != '#':
                    if v == e: return dist
                    visited[v] = 1; dq.append(v)
            if r < R - 1:
                v = u + C
                if not visited[v] and flat[v] != '#':
                    if v == e: return dist
                    visited[v] = 1; dq.append(v)
            if c > 0:
                v = u - 1
                if not visited[v] and flat[v] != '#':
                    if v == e: return dist
                    visited[v] = 1; dq.append(v)
            if c < C - 1:
                v = u + 1
                if not visited[v] and flat[v] != '#':
                    if v == e: return dist
                    visited[v] = 1; dq.append(v)
    return -1

def solve_text(text):
    lines = [l for l in text.splitlines() if l.strip() != ""]
    if not lines: return ""
    it = iter(lines); t = int(next(it)); out = []
    for _ in range(t):
        try: R, C = map(int, next(it).split())
        except StopIteration: break
        grid = []
        for _ in range(R):
            try: grid.append(next(it).rstrip("\n"))
            except StopIteration: break
        s = e = -1
        for r in range(R):
            row = grid[r]
            if 'S' in row: s = r * C + row.index('S')
            if 'E' in row: e = r * C + row.index('E')
        out.append(str(bfs(grid, R, C, s, e)))
    return "\n".join(out) + "\n"

def main():
    data = sys.stdin.read()
    if data.strip():
        sys.stdout.write(solve_text(data)); return
    if os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        for name in sorted(os.listdir("/input")):
            if name.endswith(".in"):
                with open(f"/input/{name}") as f: text = f.read()
                with open(f"/output/{name[:-3]}.out", "w") as f:
                    f.write(solve_text(text))

if __name__ == "__main__":
    main()
