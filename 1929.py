import sys
x,y = map(int, sys.stdin.readline().split())
is_prime = [True]*(y+1)
is_prime[0]=False
is_prime[1]=False

for i in range(2, int(y**0.5)+1):
    if is_prime[i]:
        for j in range(i*i, y+1, i):
            is_prime[j] = False

for i in range(x,y+1):
    if is_prime[i]:
        print(i)