for i in range(int(input())):
    dp = [[1, 0], [0, 1]]

    # dp[i] = dp[i-1] + dp[i-2]
    n = int(input())

    for i in range(2, n+1):
        #print(dp)
        dp.append([dp[i-1][0] + dp[i-2][0], dp[i-1][1] + dp[i-2][1]])

    print(dp[n][0], dp[n][1])