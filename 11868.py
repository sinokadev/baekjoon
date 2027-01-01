n = int(input())
p = list(map(int, input().split()))

res = 0

for i in p:
    res ^= i

if res != 0:
    print("koosaga")
else:
    print("cubelover")