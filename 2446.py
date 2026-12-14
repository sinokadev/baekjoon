n = int(input())

for i in range(n):
    starcount = n*2 - (i*2 + 1)
    print(" "*(i)+"*"*starcount)
for i in range(0,n-1)[::-1]:
    starcount = n*2 - (i*2 + 1)
    print(" "*(i)+"*"*starcount)