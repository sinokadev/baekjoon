n = int(input())

for i in range(1,n)[::-1]:
    starcount = n - (i + 1)+1
    print(" "*(i)+"*"*starcount)
for i in range(n):
    starcount = n - (i + 1)+1
    print(" "*(i)+"*"*starcount)
