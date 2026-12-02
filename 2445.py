N = int(input())

for i in range(N-1):
    n = i+1
    print(("*"*n)+(" "*((N*2)-(n*2)))+("*"*n))
for i in range(N, 0, -1):
    n = i
    print(("*"*n)+(" "*((N*2)-(n*2)))+("*"*n))