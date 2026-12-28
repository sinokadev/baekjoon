for i in range(int(input())):
    n,m,l = map(int, input().split())
    s = set(map(int, input().split()))

    s.discard(-1)
    if not s:
        if l == 1:
            print("The scoreboard has been frozen with 1 minute remaining.")
        else:
            print(f"The scoreboard has been frozen with {l} minutes remaining.")
    else:
        mins = min(s)
        aaa = m-mins
        res = max(aaa, l)
        if res == 1:
            print("The scoreboard has been frozen with 1 minute remaining.")
        else:
            print(f"The scoreboard has been frozen with {res} minutes remaining.")