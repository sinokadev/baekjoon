lis = []
n = int(input())

def rounded(n):
    return int(n+0.5)

if n == 0:
    print(0)
else:
    for _ in range(n):
        lis.append(int(input()))

    lis.sort()

    a = rounded(n/100*15)
    #print(a)
    asdf = lis[a:n-a]
    #print(asdf)
    print(rounded(sum(asdf)/(n-a*2)))