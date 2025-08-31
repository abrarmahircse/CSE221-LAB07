import sys
import heapq

def solve():
    input = sys.stdin.readline
    N, M, S, D = map(int, input().split())
    adj = [[] for _ in range(N + 1)]
    for _ in range(M):
        u, v, w = map(int, input().split())
        adj[u].append((v, w))
        adj[v].append((u, w))
    INF = 10**18
    dist1 = [INF] * (N + 1)
    dist2 = [INF] * (N + 1)
    dist1[S] = 0
    pq = [(0, S)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist2[u]:
            continue
        for v, w in adj[u]:
            new_d = d + w
            if new_d < dist1[v]:
                dist2[v] = dist1[v]
                dist1[v] = new_d
                heapq.heappush(pq, (new_d, v))
            elif dist1[v] < new_d < dist2[v]:
                dist2[v] = new_d
                heapq.heappush(pq, (new_d, v))
    print(dist2[D] if dist2[D] != INF else -1)
solve()
