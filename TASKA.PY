import sys
import heapq

def solve():
    input = sys.stdin.readline
    N, M, S, D = map(int, input().split())
    U = list(map(int, input().split()))
    V = list(map(int, input().split()))
    W = list(map(int, input().split()))
    adj = [[] for _ in range(N + 1)]
    for i in range(M): # untill edges exist 
        adj[U[i]].append((V[i], W[i]))

    INF = 10**18
    dist = [INF] * (N + 1)
    parent = [-1] * (N + 1)
    dist[S] = 0

    pq = [(0, S)]#Priority queue (heapq) initialized with (distance, node) for the source.  
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

    if dist[D] == INF:
        print(-1)
    else:
        print(dist[D])
        path = []
        cur = D
        while cur != -1:
            path.append(cur)
            cur = parent[cur]
        path.reverse()
        print(*path)
solve()
