a,b,c = int(input()), int(input()), int(input())

aaa = str(a*b*c)
lis = [0 for i in range(10)]
for i in aaa:
    lis[int(i)] += 1
print("\n".join(map(str, lis)))