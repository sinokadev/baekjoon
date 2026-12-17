res = 0
lis = set()

for i in range(int(input())):
    inp = input()
    #print(inp, isent, lis, res)
    if inp == "ENTER":
        lis = set()
    elif inp in lis:
        pass
    else:
        lis.add(inp)
        res += 1
    #print(inp, isent, lis, res)

print(res)