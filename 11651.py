lis = []

for i in range(int(input())):
    a, b = input().split()
    lis.append((int(a), int(b)))

lis = sorted(lis, key=lambda x: [x[1], x[0]])
for i in lis:
    print(f"{i[0]} {i[1]}")