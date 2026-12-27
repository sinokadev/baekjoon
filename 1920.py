n = int(input())
a = list(map(int, input().split()))
aa = {i: True for i in a}
m = int(input())
lis = list(map(int, input().split()))

for i in lis:
    if aa.get(i, -1) != -1:
        print(1)
    else:
        print(0)