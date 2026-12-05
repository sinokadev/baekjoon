a, b = input().split()
b = int(b)

lis = sorted([int(input()) for _ in range(int(a))], reverse=True)

res = 0
aaa = b

for i in lis:
    #print(i, res, aaa)
    if i > aaa:
        continue
    res += aaa//i
    aaa = aaa%i

print(res)