n, m = map(int, input().split())
maze = []
for i in range(n):
    arst = input()
    maze.append(arst)

visited = []

def dfs(x, y):
    visited[(x, y)] = True
    for nxt in [(x, y+1), (x, y-1), (x+1, y), (x-1, y)]:
        if not visited[nxt]:
            dfs(nxt[0], nxt[1])

###### bfs 배워서 그걸로 다시