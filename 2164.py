from collections import deque

a = int(input())

que = deque(range(1,a+1))

while True:
    if len(que) == 1:
        print(que[0])
        break

    que.popleft()
    que.append(que.popleft())
