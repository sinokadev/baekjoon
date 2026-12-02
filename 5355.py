for i in range(int(input())):
    a, *b = input().split()
    res = float(a)
    for j in b:
        if j == "@":
            res*=3
        elif j == "%":
            res+=5
        elif j == "#":
            res-=7
    print(f"{res:.2f}")