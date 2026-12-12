import sys
from heapq import heappush, heappop

def solve(data):
    it = iter(data.split())
    try:
        n = int(next(it)); m = int(next(it))
    except StopIteration:
        return ''
    g = [[] for _ in range(n)]
    for _ in range(m):
        try:
            u = int(next(it)); v = int(next(it)); w = int(next(it))
        except StopIteration:
            break
        if 0 <= u < n and 0 <= v < n:
            g[u].append((v, w))
            g[v].append((u, w))
    INF = 10**18
    dist = [INF] * n
    if n == 0:
        return ''
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        d, u = heappop(pq)
        if d != dist[u]:
            continue
        for v, w in g[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(pq, (nd, v))
    return ' '.join('-1' if d == INF else str(d) for d in dist) + '\n'

def main():
    if len(sys.argv) >= 3:
        with open(sys.argv[1], 'rb') as f:
            out = solve(f.read())
        with open(sys.argv[2], 'w') as f:
            f.write(out)
    elif len(sys.argv) == 2:
        with open(sys.argv[1], 'rb') as f:
            sys.stdout.write(solve(f.read()))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))

if __name__ == '__main__':
    main()
