from collections import deque
import sys
def input():
    return sys.stdin.readline().rstrip()
def print(a):
    sys.stdout.write(str(a)+"\n")
que = deque()
for i in range(int(input())):
    command = input()

    if command.startswith("1"):
        que.appendleft(int(command.split()[1]))
    elif command.startswith("2"):
        que.append(int(command.split()[1]))
    elif command == "3":
        if que:
            print(que.popleft())
        else:
            print(-1)
    elif command == "4":
        if que:
            print(que.pop())
        else:
            print(-1)
    elif command == "5":
        print(len(que))
    elif command == "6":
        print(0 if que else 1)
    elif command == "7":
        if que:
            print(que[0])
        else:
            print(-1)
    elif command == "8":
        if que:
            print(que[-1])
        else:
            print(-1)