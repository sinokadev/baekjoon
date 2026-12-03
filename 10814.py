lis = []

for i in range(int(input())):
    a, b = input().split()
    lis.append((int(a), i, b))

lis = sorted(lis, key=lambda x: [x[0], x[1]])
for i in lis:
    print(f"{i[0]} {i[2]}")