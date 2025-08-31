import sys
import heapq

def solve():
    input = sys.stdin.readline
    N, M, S, D = map(int, input().split())
    weights = [0] + list(map(int, input().split())) 
    adj = [[] for _ in range(N + 1)]
    for _ in range(M):
        u, v = map(int, input().split())
        adj[u].append(v)
    INF = 10**18
    cost = [INF] * (N + 1)
    cost[S] = weights[S]
    pq = [(weights[S], S)]  
    while pq:
        c, u = heapq.heappop(pq)
        if c > cost[u]:
            continue
        for v in adj[u]:
            new_c = c + weights[v]
            if new_c < cost[v]:
                cost[v] = new_c
                heapq.heappush(pq, (new_c, v))
    if cost[D] == INF:
        print(-1)
    else:
        print(cost[D])
solve()
