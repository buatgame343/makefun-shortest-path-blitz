#!/usr/bin/env python3
# Dijkstra with a binary heap: O((n + m) log n), fast on sparse graphs.
"""Shortest Path Blitz solver.

Input (stdin):
    n m
    u v w        (m lines, undirected unless --directed)
    s t          (optional; default first node to last node)
Nodes may be 0-indexed or 1-indexed; detected automatically.
Output: distance on line 1 (-1 if unreachable), path on line 2.
"""
import sys
from heapq import heappush, heappop


def solve() -> None:
    directed = "--directed" in sys.argv
    data = list(map(int, sys.stdin.buffer.read().split()))
    if len(data) < 2:
        return
    n, m = data[0], data[1]
    nums = data[2:]
    edges = []
    idx = 0
    lo = None
    for _ in range(m):
        if idx + 2 >= len(nums):
            break
        u, v, w = nums[idx], nums[idx + 1], nums[idx + 2]
        idx += 3
        edges.append((u, v, w))
        lo = u if lo is None else min(lo, u, v)
    rest = nums[idx:]
    one_based = lo == 1
    if len(rest) >= 2:
        s, t = rest[0], rest[1]
    elif one_based:
        s, t = 1, n
    else:
        s, t = 0, n - 1
    off = 1 if one_based else 0
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        u -= off
        v -= off
        if 0 <= u < n and 0 <= v < n:
            adj[u].append((v, w))
            if not directed:
                adj[v].append((u, w))
    s -= off
    t -= off
    INF = float("inf")
    dist = [INF] * n
    prev = [-1] * n
    dist[s] = 0
    pq = [(0, s)]
    while pq:
        d, u = heappop(pq)
        if d != dist[u]:
            continue
        if u == t:
            break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heappush(pq, (nd, v))
    if dist[t] == INF:
        print(-1)
        return
    path = []
    cur = t
    while cur != -1:
        path.append(cur + off)
        cur = prev[cur]
    path.reverse()
    print(dist[t])
    print(" ".join(map(str, path)))


if __name__ == "__main__":
    solve()
