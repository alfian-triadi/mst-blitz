"""Minimum spanning tree weight, fastest-solver entry.

Reads the only file in /input (<id>.in) and writes the answer to
/output/<id>.out: the exact total weight of a minimum spanning tree,
or -1 when the graph is not connected.

Strategy (Kruskal, tuned for CPython):
- Parse all integers at once with map(int, data.split()) -- both loops
  run in C.
- Pack each edge into a single int (w << 32) | (u << 16) | v
  (n <= 50000 < 65536, w < 2**62), so sorting is a fast sort of plain
  ints ordered by weight first.
- When a cheap sample suggests all weights are tiny (confirmed by a
  full max), bucket edges by weight instead of sorting.
- Union-find with path halving; parent[root] holds the negated tree
  size, so union-by-size needs no second list. Stop as soon as n-1
  edges are taken. Loops and repeated edges need no special casing:
  a loop's endpoints always share a root.
"""
from os import listdir


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n < 2:
        return "0"
    m = nums[1]
    parent = [-1] * n
    total = 0
    need = n - 1

    ws = nums[4::3]
    wmax = max(ws) if ws and max(ws[::613]) <= 16 else 17
    if wmax <= 16:
        # Tiny weights: counting-sort by bucket, no comparison sort.
        buckets = [[] for _ in range(wmax + 1)]
        for w, u, v in zip(ws, nums[2::3], nums[3::3]):
            buckets[w].append((u << 16) | v)
        for w, bucket in enumerate(buckets):
            for e in bucket:
                ru = e >> 16
                while parent[ru] >= 0:
                    p = parent[ru]
                    if parent[p] >= 0:
                        parent[ru] = parent[p]
                    ru = p
                rv = e & 65535
                while parent[rv] >= 0:
                    p = parent[rv]
                    if parent[p] >= 0:
                        parent[rv] = parent[p]
                    rv = p
                if ru != rv:
                    if parent[ru] > parent[rv]:
                        ru, rv = rv, ru
                    parent[ru] += parent[rv]
                    parent[rv] = ru
                    total += w
                    need -= 1
                    if not need:
                        return str(total)
        return "-1"

    edges = [(nums[i + 2] << 32) | (nums[i] << 16) | nums[i + 1]
             for i in range(2, 2 + 3 * m, 3)]
    edges.sort()
    for e in edges:
        ru = (e >> 16) & 65535
        while parent[ru] >= 0:
            p = parent[ru]
            if parent[p] >= 0:
                parent[ru] = parent[p]
            ru = p
        rv = e & 65535
        while parent[rv] >= 0:
            p = parent[rv]
            if parent[p] >= 0:
                parent[rv] = parent[p]
            rv = p
        if ru != rv:
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += e >> 32
            need -= 1
            if not need:
                return str(total)
    return "-1"


def main():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(answer + "\n")


if __name__ == "__main__":
    main()
