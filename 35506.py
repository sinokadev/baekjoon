n = int(input())*2

for i in range(1, n//2+1):
    print(" "*(n-i)  +  "*"  + " "*(n//2)  +  "*" + " "*(i*2-1) + "*" + " "*(n//2-i))

n = n//2

for i in range(1, n+1):
    print(" "*(n-i)  +  "*"  +  " "*(i-1) + " "*(n+i) + "*" + " "*(n*2-i*2+1) + "*" + " "*(i-1))