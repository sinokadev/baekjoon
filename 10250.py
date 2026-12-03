for i in range(int(input())):
    h,w,n = map(int, input().split())
    aaa = n//h
    bbb = n%h
    if bbb != 0:
        aaa += 1
    else:
        bbb = h
    aaa = str(aaa)
    bbb = str(bbb)
    if len(aaa) == 1:
        print(bbb+"0"+aaa)
    else:
        print(bbb+aaa)