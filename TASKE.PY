import sys
import heapq

def solve():
    input = sys.stdin.readline
    N, M = map(int, input().split())
    U = list(map(int, input().split()))
    V = list(map(int, input().split()))
    W = list(map(int, input().split()))
    adj = [[] for _ in range(N + 1)]
    for i in range(M):
        adj[U[i]].append((V[i], W[i]))
    INF = 10**18
    dist = [[INF, INF] for _ in range(N + 1)]
    pq = []
    dist[1][0] = dist[1][1] = 0
    heapq.heappush(pq, (0, 1, -1))

    while pq:
        d, u, last_p = heapq.heappop(pq)
        if last_p != -1 and d > dist[u][last_p]:
            continue
        for v, w in adj[u]:
            p = w % 2
            if p == last_p:
                continue
            new_d = d + w
            if new_d < dist[v][p]:
                dist[v][p] = new_d
                heapq.heappush(pq, (new_d, v, p))

    ans = min(dist[N][0], dist[N][1])
    print(ans if ans != INF else -1)
solve()
