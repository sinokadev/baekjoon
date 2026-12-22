lis = []

for i in range(int(input())):
    lis.append(tuple(map(int, input().split())))

lis.sort(key=lambda x: (x[0], x[1]))

for i, j in lis:
    print(i, j)