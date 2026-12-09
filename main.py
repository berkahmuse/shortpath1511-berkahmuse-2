"""Shortest Path Blitz solver: one Dijkstra run per distinct source.

Queries are grouped by source, so a source asked about many times costs a
single heap search. Each search stops as soon as every target asked from
that source has been settled. Distances are exact Python integers.
"""
import os
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    pos = 3
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[pos]; v = nums[pos + 1]; w = nums[pos + 2]
        pos += 3
        adj[u].append((v, w))

    answers = [-1] * q
    by_source = {}
    for i in range(q):
        s = nums[pos]; t = nums[pos + 1]
        pos += 2
        if s == t:
            answers[i] = 0
        else:
            by_source.setdefault(s, []).append((t, i))

    dist = [INF] * n
    touched = []
    for source, asks in by_source.items():
        targets = {t for t, _ in asks}
        remaining = len(targets)
        for node in touched:
            dist[node] = INF
        touched.clear()
        dist[source] = 0
        touched.append(source)
        heap = [(0, source)]
        push = heappush
        pop = heappop
        dist_local = dist
        adj_local = adj
        touched_append = touched.append
        while heap:
            d, u = pop(heap)
            if d != dist_local[u]:
                continue
            if u in targets:
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj_local[u]:
                nd = d + w
                if nd < dist_local[v]:
                    if dist_local[v] == INF:
                        touched_append(v)
                    dist_local[v] = nd
                    push(heap, (nd, v))
        for t, i in asks:
            d = dist[t]
            answers[i] = d if d != INF else -1
    return answers


def main():
    in_dir = os.environ.get("INPUT_DIR", "/input")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        answers = solve(fh.read())
    os.makedirs(out_dir, exist_ok=True)
    text = "\n".join(map(str, answers)) + "\n"
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
