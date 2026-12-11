from os import listdir, _exit
from heapq import heappush, heappop

f = '/input/' + listdir('/input')[0]
a = list(map(int, open(f, 'rb').read().split()))
N, M, Q = a[0], a[1], a[2]
adj = [[] for _ in range(N)]
for u, v, w in zip(a[3:3 + 3 * M:3], a[4:3 + 3 * M:3], a[5:3 + 3 * M:3]):
    adj[u].append((v, w))
base = 3 + 3 * M
queries = {}
for idx, (s, t) in enumerate(zip(a[base:base + 2 * Q:2], a[base + 1:base + 2 * Q:2])):
    if s in queries:
        queries[s].append((t, idx))
    else:
        queries[s] = [(t, idx)]
ans = [-1] * Q
INF = 1 << 62
many = len(queries) > 24
for s, qs in queries.items():
    targets = {}
    for t, idx in qs:
        if t in targets:
            targets[t].append(idx)
        else:
            targets[t] = [idx]
    remaining = len(targets)
    if many:
        dist = {s: 0}
        get = dist.get
    else:
        dist = [INF] * N
        dist[s] = 0
        get = None
    heap = [s]
    push = heappush
    pop = heappop
    while heap:
        key = pop(heap)
        d = key >> 15
        u = key & 32767
        if many:
            if d != get(u):
                continue
        elif d != dist[u]:
            continue
        if u in targets:
            for idx in targets.pop(u):
                ans[idx] = d
            remaining -= 1
            if not remaining:
                break
        for v, w in adj[u]:
            nd = d + w
            if many:
                if nd < get(v, INF):
                    dist[v] = nd
                    push(heap, (nd << 15) | v)
            elif nd < dist[v]:
                dist[v] = nd
                push(heap, (nd << 15) | v)

g = open(f.replace('input', 'output').replace('.in', '.out'), 'w')
g.write('\n'.join(map(str, ans)))
g.close()
_exit(0)
