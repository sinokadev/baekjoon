a, b = map(int, input().split())
c = int(input())

aaa = a*60 + b

aaa += c

nmin = aaa%60
aaa -= nmin

aaa //= 60
aaa %= 24

print(aaa, nmin)
