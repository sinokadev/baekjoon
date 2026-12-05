import sys
def input():
    return sys.stdin.readline().rstrip()
def print(a):
    sys.stdout.write(str(a)+"\n")

a, b = map(int, input().split())

dic = {}
for i in range(1,a+1):
    dic[i] = input()
revdic = {v: k for k, v in dic.items()}

#print(dic)

for i in range(b):
    aaa =input()
    if aaa.isnumeric():
        print(dic[int(aaa)])
    else:
        print(revdic[aaa])