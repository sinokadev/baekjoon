n = int(input())
a = list(map(lambda x: ord(x)-96,input()))
res = 0
for i in range(n):
    res += a[i]*pow(31, i, 1234567891)
print(res%1234567891)