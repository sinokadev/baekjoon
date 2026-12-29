n =int(input())
if n == 1:
    print(input())
else:
    first = int(input())
    sec = int(input())
    dp = [[first, 0], [sec, first+sec]]
    for i in range(2, n):
        inp = int(input())
        dp.append([max(dp[i-2])+inp,dp[i-1][0]+inp])
    #print(dp)
    print(max(dp[-1]))