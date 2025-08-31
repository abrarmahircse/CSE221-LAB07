import sys
import heapq

def dijkstra(start, adj, N):
    INF = 10**18
    dist = [INF] * (N + 1)
    dist[start] = 0
    pq = [(0, start)]
    
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    return dist

def solve():
    input = sys.stdin.readline
    N, M, S, T = map(int, input().split())

    adj = [[] for _ in range(N + 1)]
    for _ in range(M):
        u, v, w = map(int, input().split())
        adj[u].append((v, w))

    distS = dijkstra(S, adj, N)
    distT = dijkstra(T, adj, N)
    best_time = 10**18
    best_node = -1

    for i in range(1, N + 1):
        if distS[i] < 10**18 and distT[i] < 10**18:
            meet_time = max(distS[i], distT[i])
            if meet_time < best_time or (meet_time == best_time and i < best_node):
                best_time = meet_time
                best_node = i
    if best_node == -1:
        print(-1)
    else:
        print(best_time, best_node)
solve()
