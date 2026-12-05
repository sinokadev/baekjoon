import sys
def pprint(a):
    sys.stdout.write(str(a)+"\n")

s = set()
for i in range(int(sys.stdin.readline().strip())):
    aa = sys.stdin.readline().strip().split()
    match aa[0]:
        case "add":
            s.add(int(aa[1]))
        case "remove":
            if int(aa[1]) in s:
                s.remove(int(aa[1]))
        case "check":
            if int(aa[1]) in s: pprint(1)
            else: pprint(0)
        case "toggle":
            if int(aa[1]) in s:
                s.remove(int(aa[1]))
            else: s.add(int(aa[1]))
        case "all":
            s = set(range(1,21))
        case "empty":
            s = set()
    #print(s)