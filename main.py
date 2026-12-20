#!/usr/bin/env python3
"""Futoshiki Blitz: fast correct inequality grid solver (stdlib only).

In-place bitmask propagation + MRV backtracking with a trail/undo stack.
Every public and hidden puzzle has exactly one solution, so a correct solver
reproduces the reference grid exactly.
"""
import os
import sys

sys.setrecursionlimit(100000)


def solve_one(N, grid, ineqs):
    full = (1 << N) - 1
    size = N * N
    dom = [full] * size
    for r in range(N):
        base = r * N
        row = grid[r]
        for c in range(N):
            v = row[c]
            if v:
                dom[base + c] = 1 << (v - 1)

    cons = [[] for _ in range(size)]
    for (r1, c1, r2, c2) in ineqs:
        a = r1 * N + c1
        b = r2 * N + c2
        cons[a].append((b, 1))   # a < b
        cons[b].append((a, -1))  # b > a

    trail = []  # (cell, old_domain)

    def propagate(seeds):
        """Forward-check from already-assigned cells. Trails changes. False on contradiction."""
        q = list(seeds)
        qi = 0
        while qi < len(q):
            x = q[qi]
            qi += 1
            vx = dom[x].bit_length() - 1
            b = 1 << vx
            r, c = divmod(x, N)
            base = r * N
            for cc in range(N):
                if cc == c:
                    continue
                j = base + cc
                if dom[j] & b:
                    dom[j] &= ~b
                    if dom[j] == 0:
                        return False
                    trail.append((j, dom[j] | b))
                    if (dom[j] & (dom[j] - 1)) == 0:
                        q.append(j)
            for rr in range(N):
                if rr == r:
                    continue
                j = rr * N + c
                if dom[j] & b:
                    dom[j] &= ~b
                    if dom[j] == 0:
                        return False
                    trail.append((j, dom[j] | b))
                    if (dom[j] & (dom[j] - 1)) == 0:
                        q.append(j)
            for (y, rel) in cons[x]:
                if rel == 1:  # x < y : y must be > vx
                    mask = full & ~((1 << (vx + 1)) - 1)
                else:         # y < x : y must be < vx
                    mask = (1 << vx) - 1
                newd = dom[y] & mask
                if newd != dom[y]:
                    if newd == 0:
                        return False
                    trail.append((y, dom[y]))
                    dom[y] = newd
                    if (newd & (newd - 1)) == 0:
                        q.append(y)
        return True

    def assign(i, v):
        bit = 1 << (v - 1)
        if dom[i] == bit:
            return True
        if (dom[i] & (dom[i] - 1)) == 0:
            return False
        old = dom[i]
        dom[i] = bit
        trail.append((i, old))
        return propagate([i])

    def undo(mark):
        while len(trail) > mark:
            i, old = trail.pop()
            dom[i] = old

    # Permanent propagation from the givens (never undone).
    givens = [i for i in range(size)
              if (dom[i] & (dom[i] - 1)) == 0 and dom[i] != full]
    if not propagate(givens):
        return None

    def search():
        best = -1
        bestsz = 999
        for i in range(size):
            d = dom[i]
            if not d:
                return False
            if d & (d - 1):
                sz = d.bit_count()
                if sz < bestsz:
                    bestsz = sz
                    best = i
                    if sz <= 2:
                        break
        if best == -1:
            return True
        i = best
        m = dom[i]
        mark = len(trail)
        while m:
            bit = m & (-m)
            m ^= bit
            v = bit.bit_length()
            if assign(i, v):
                if search():
                    return True
            undo(mark)
        return False

    if not search():
        return None
    return [[dom[r * N + c].bit_length() for c in range(N)] for r in range(N)]


def solve_batch(text):
    out = []
    nums = text.split()
    pos = 0
    T = int(nums[pos]); pos += 1
    for _ in range(T):
        N = int(nums[pos]); K = int(nums[pos + 1]); pos += 2
        grid = []
        for r in range(N):
            grid.append([int(nums[pos + c]) for c in range(N)])
            pos += N
        ineqs = []
        for i in range(K):
            ineqs.append((int(nums[pos]), int(nums[pos + 1]),
                          int(nums[pos + 2]), int(nums[pos + 3])))
            pos += 4
        sol = solve_one(N, grid, ineqs)
        if sol is None:
            raise RuntimeError("no solution")
        for r in range(N):
            out.append(" ".join(str(v) for v in sol[r]))
    return "\n".join(out) + "\n"


def _find_input():
    in_dir = "/input"
    out_dir = "/output"
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except FileNotFoundError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "r") as f:
            text = f.read()
        stem = name[:-3]
        os.makedirs(out_dir, exist_ok=True)
        return text, os.path.join(out_dir, stem + ".out")
    return None, None


def main():
    text, out_path = _find_input()
    if text is None:
        text = sys.stdin.read()
        out_path = None
    result = solve_batch(text)
    if out_path:
        with open(out_path, "w") as f:
            f.write(result)
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
