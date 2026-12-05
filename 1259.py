while (inp := input()) != "0":
    if inp == inp[::-1]:
        print("yes")
    else: print("no")