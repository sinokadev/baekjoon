from collections import deque
#import time

for i in range(int(input())):
    n, m = map(int, input().split())

    que = deque(map(int, input().split()))

    que2:deque = que.copy()

    m2 = m

    i = 1
    while len(que2) > 0:
        #print(m2, que2)
        if que2[0] < max(que2):
            que2.append(que2.popleft())
            if m2 == 0:
                m2 = len(que2)-1
            else:
                m2 -= 1
        
        else:
            if  m2 == 0:
                break
            else:
                que2.popleft()
                if m2 == 0:
                    m2 = len(que2)-1
                else:
                    m2 -= 1
                i += 1
        #time.sleep(0.1)

    print(i)