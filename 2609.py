a, b = map(int, sorted(input().split()))

def gcd(a,b):
    aa =max(a,b)
    bb=min(a,b)

    cc=aa%bb

    if cc == 0:
        return bb

    if bb%cc == 0:
        return cc
    else:
        return gcd(bb, cc)

res = gcd(a,b)
print(res)
print((a*b)//res)