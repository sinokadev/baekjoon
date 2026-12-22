from collections import deque
import sys
input = sys.stdin.readline
def print(a):
    sys.stdout.write(str(a)+"\n")

for _ in range(int(input())):
    inp = input()
    n = int(input())
    inpp = input().strip()
    #print("asr"+inpp)
    if inpp == "[]":
        lis = deque()
    else:
        lis = deque(map(int, inpp.replace("[", "").replace("]", "").split(",")))
    
    is_error = False
    is_reverse = False

    for i in inp:
        if i == "R":
            is_reverse = not is_reverse
        elif i == "D":
            if lis:
                if is_reverse:
                    lis.pop()
                else:
                    lis.popleft()
            else:
                is_error = True
                break

    #print(lis)

    if is_error:
        print("error")
    else:
        if is_reverse:
            lis.reverse()
            print("["+",".join(map(str, lis))+"]")
        else:
            print("["+",".join(map(str, lis))+"]")