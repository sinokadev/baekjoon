lis = []
res = 0

for i in range(int(input())):
    a = int(input())
    if a == 0:
        lis.pop(-1)
    else:
        lis.append(a)

print(sum(lis))