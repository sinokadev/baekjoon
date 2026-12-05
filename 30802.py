n = int(input())
lis = map(int, input().split())
t, p = map(int, input().split())

muk = 0

for i in lis:
    ii = i
    coun = 0
    while ii > 0:
        ii -= t
        coun += 1
    muk += coun

print(muk)
print(n//p, n%p)