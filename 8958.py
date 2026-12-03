for _ in range(int(input())):
    c = 1
    res = 0
    for i in input():
        if i == "O":
            res += c
            c += 1
        if i == "X":
            c = 1
    print(res)