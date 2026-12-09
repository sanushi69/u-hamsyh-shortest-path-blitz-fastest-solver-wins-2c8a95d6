# Shortest Path Blitz — fastest solver.
#
# Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
# (Standard input/output are NOT used: in grading stdin is closed and
# stdout is not read.)
#
# Design: Dijkstra once per distinct source, with an early stop as soon as
# every target asked from that source is settled. The graph is stored as
# flat CSR arrays (head offsets, edge heads, edge weights) so the relax
# loop touches plain lists, and distances live in one array that is reset
# only for the nodes a source actually touched, never rebuilt per source.
# Queries sharing a (source, target) pair are answered once. All weights
# stay exact Python ints (answers can pass 2**53), zero-weight edges,
# self-loops and parallel edges are all handled by plain Dijkstra.
import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def main():
    # Locate the single case file. Grading mounts it at /input/<id>.in;
    # two optional argv entries let the same program run locally on any
    # input/output pair without changing the graded path.
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        in_dir = "/input"
        name = os.listdir(in_dir)[0]
        in_path = os.path.join(in_dir, name)
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, name[:-3] + ".out")

    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Group queries by source, then by target, so a repeated (s, t) pair
    # is solved once and s == t is answered 0 without any search.
    # Queries sit after the M edge lines: nums[3+3*m .. 3+3*m+2*q).
    by_source = {}
    pos = 3 + 3 * m
    for qi in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        per_src = by_source.get(s)
        if per_src is None:
            by_source[s] = {t: [qi]}
        else:
            lst = per_src.get(t)
            if lst is None:
                per_src[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q

    # No edges at all: only s == t queries have an answer.
    if m == 0:
        for s, per_src in by_source.items():
            idxs = per_src.get(s)
            if idxs is not None:
                for qi in idxs:
                    ans[qi] = 0
        with open(out_path, "w") as f:
            f.write("\n".join(map(str, ans)))
            f.write("\n")
        return

    # Build flat CSR adjacency: head[u]..head[u+1] indexes edges out of u.
    # Two passes straight over nums, no intermediate edge lists.
    pos = 3
    degree = [0] * n
    for p in range(3, 3 + 3 * m, 3):
        degree[nums[p]] += 1
    head = [0] * (n + 1)
    for u in range(n):
        head[u + 1] = head[u] + degree[u]
    to = [0] * m
    wt = [0] * m
    fill = head[:-1]
    for p in range(3, 3 + 3 * m, 3):
        u = nums[p]
        j = fill[u]
        fill[u] = j + 1
        to[j] = nums[p + 1]
        wt[j] = nums[p + 2]

    dist = [INF] * n
    is_target = bytearray(n)
    heap = []
    push = heappush
    pop = heappop

    for s, per_src in by_source.items():
        # s == t answers itself; drop it from the search targets.
        self_idxs = per_src.pop(s, None)
        if self_idxs is not None:
            for qi in self_idxs:
                ans[qi] = 0
        if not per_src:
            continue
        for t in per_src:
            is_target[t] = 1
        remaining = len(per_src)
        touched = []
        dist[s] = 0
        touched.append(s)
        heap.append((0, s))
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if is_target[u]:
                is_target[u] = 0
                remaining -= 1
                for qi in per_src[u]:
                    ans[qi] = d
                if remaining == 0:
                    heap.clear()
                    break
            base = head[u]
            end = head[u + 1]
            for j in range(base, end):
                v = to[j]
                nd = d + wt[j]
                dv = dist[v]
                if nd < dv:
                    if dv == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for u in touched:
            dist[u] = INF
        for t in per_src:
            is_target[t] = 0

    with open(out_path, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
