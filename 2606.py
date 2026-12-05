
n = int(input())
pair_n = int(input())

graph = [[] for _ in range(n+1)]
visited = [False] * (n+1)

for i in range(pair_n):
    a, b = input().split()

    graph[int(a)].append(int(b))
    graph[int(b)].append(int(a))

def dfs(v):
    visited[v] = True
    for nxt in graph[v]:
        if not visited[nxt]:
            dfs(nxt)

dfs(1)

print(visited.count(True)-1)