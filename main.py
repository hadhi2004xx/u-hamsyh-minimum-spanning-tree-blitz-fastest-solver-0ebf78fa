"""Exact minimum spanning tree total weight, fastest-solver entry.

Reads one graph from /input/<id>.in and writes the MST total weight
(or -1 when disconnected) to /output/<id>.out. Kruskal over edges
sorted by exact integer weight, union-find with union by size, an
isolated-vertex pre-check, and two-phase Kruskal for dense graphs.
"""

import os


def kruskal(order, us, vs, ws, parent, size, total, taken, need):
    for i in order:
        u = us[i]
        v = vs[i]
        if u == v:
            continue
        ru = parent[u]
        if ru != u:
            while parent[ru] != ru:
                ru = parent[ru]
            parent[u] = ru
        rv = parent[v]
        if rv != v:
            while parent[rv] != rv:
                rv = parent[rv]
            parent[v] = rv
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                break
    return total, taken


def solve(data):
    # Header first: trivial cases never pay for a full parse.
    head = data[:data.find(b"\n")].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    nums = list(map(int, data.split()))
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    parent = list(range(n))
    size = [1] * n
    need = n - 1
    if m > 16 * n:
        # Dense shape: sort only a light prefix (sample quantile, about
        # 8n edges), Kruskal it, then sort only edges crossing the prefix
        # components. Intra-component edges can never be taken later, so
        # this is exact and avoids sorting every edge to span few vertices.
        step = m // 512 or 1
        sample = ws[::step]
        sample.sort()
        pos = 8 * n * len(sample) // m
        thresh = sample[pos if pos < len(sample) else -1]
        light = [i for i, w in enumerate(ws) if w < thresh]
        if len(light) <= m // 2:
            light.sort(key=ws.__getitem__)
            total, taken = kruskal(light, us, vs, ws, parent, size, 0, 0, need)
            if taken == need:
                return total
            comp = []
            for x in range(n):
                r = x
                while parent[r] != r:
                    r = parent[r]
                comp.append(r)
            rest = [i for i in range(m) if comp[us[i]] != comp[vs[i]]]
            rest.sort(key=ws.__getitem__)
            total, taken = kruskal(rest, us, vs, ws, parent, size,
                                   total, taken, need)
            return total if taken == need else -1
    elif n > 1000 and m < 4 * n and len(set(us + vs)) < n:
        # A vertex on no edge: disconnected whatever the weights are.
        return -1
    order = sorted(range(m), key=ws.__getitem__)
    total, taken = kruskal(order, us, vs, ws, parent, size, 0, 0, need)
    return total if taken == need else -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
