from collections import deque
n, m, start = map(int, input().split())


graph = [[] for _ in range(n+1)]
visited = [False] * (n+1)

for i in range(m):
    a, b = input().split()

    graph[int(a)].append(int(b))
    graph[int(b)].append(int(a))

for i in range(1, n+1):
    graph[i].sort()

dfsres = []

def dfs(v):
    visited[v] = True
    dfsres.append(v)
    for nxt in graph[v]:
        if not visited[nxt]:
            dfs(nxt)

dfs(start)

visited = [False] * (n+1)
visited[start] = True
que = deque([start])
bfsres = [start]

while que:
    now = que.popleft()

    for nxt in graph[now]:
        if not visited[nxt]:
            que.append(nxt)
            visited[nxt] = True
            bfsres.append(nxt)

print(*dfsres)
print(*bfsres)