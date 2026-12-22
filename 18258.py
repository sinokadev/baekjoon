from collections import deque
import sys
def input():
    return sys.stdin.readline().rstrip()
def print(a):
    sys.stdout.write(str(a)+"\n")
que = deque()
for i in range(int(input())):
    command = input()

    if command.startswith("push"):
        que.append(int(command.split()[1]))
    elif command == "pop":
        if que:
            print(que.popleft())
        else:
            print(-1)
    elif command == "size":
        print(len(que))
    elif command == "empty":
        print(0 if que else 1)
    elif command == "front":
        if que:
            print(que[0])
        else:
            print(-1)
    elif command == "back":
        if que:
            print(que[-1])
        else:
            print(-1)