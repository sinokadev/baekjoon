dp = [0, 1, 1]

n = int(input())

for i in range(4, n+1):
    res = []
    #print(i)
    if i % 2 == 0:
        #print(i,"OO")
        res.append(dp[i//2-1]+1)
    if i % 3 == 0:
        #print(i,"OOO")
        res.append(dp[i//3-1]+1)
    res.append(dp[i-1-1]+1)
    #print(res)
    dp.append(min(res))
#print(dp)
print(dp[n-1])