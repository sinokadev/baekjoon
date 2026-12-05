n,m = map(int, input().split())
lis = list(map(int, input().split()))

aaa = 1000000000000000000000000000000000000000

for i in lis:
    for j in lis:
        if i == j:
            continue
        for k in lis:
            if i == j or j == k or i == k:
                continue
            #print(i, j, k, aaa)
            aaaa = m-(i+j+k)
            if abs(aaa) > abs(aaaa) and aaaa >= 0:
                aaa = aaaa

print(m-aaa)