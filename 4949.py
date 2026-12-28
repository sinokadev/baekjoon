from collections import deque

while (inp := input()) != ".":
    ocount = 0
    ccount = 0
    res = None
    lastest = deque()
    for i in inp:
        if ocount < 0 or ccount < 0:
            res = "no"
            break
        if i == "[":
            ocount += 1
            lastest.append(i)
            #print(i, "[")
        elif i == "]":
            if not lastest:
                res = "no"
                break
            if lastest[-1] != "[":
                res = "no"
                break
            ocount -= 1
            lastest.pop()
            #print(i, "]")
        elif i == "(":
            ccount += 1
            lastest.append(i)
            #print(i, "(")
        elif i == ")":
            if not lastest:
                res = "no"
                break
            if lastest[-1] != "(":
                res = "no"
                break
            ccount -= 1
            lastest.pop()
            #print(i, ")")
        else:
            #print(i)
            pass

    #print(ocount, ccount)

    if not res:
        if ocount != 0 or ccount != 0:
            print("no")
        else:
            print("yes")
    else: print(res)