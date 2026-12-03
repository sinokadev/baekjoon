lis = []
res = 0
for i in range(10):
    lis.append(int(input())%42)
    if (not lis[i] in lis[:i]):
        res += 1

print(res)