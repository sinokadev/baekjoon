n,m,k = map(int, input().split())

if n==m==k:
    print(10000+n*1000)
elif n==k or n==m:
    print(1000+n*100)
elif m==k:
    print(1000+m*100)
elif n!=m!=k:
    print(max(n,m,k)*100)