n, m = map(int, input().split())
res = []
for i in range(n):
    res.append(list(map(int, input().split())))
for i in range(n):
    aaa = list(map(int, input().split()))
    for j in range(m):
        res[i][j] += aaa[j]
    print(*res[i])