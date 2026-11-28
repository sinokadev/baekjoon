n, m = map(int, input().split())

w, b = 0, 0

white = True

lis = []

for i in range(n):
    lis.append(input())

listt = []

for y in range(n-7):
    for x in range(m-7):
        for i in range(y, y+8):
            for j in range(x, x+8):
                if i%2 == 0:
                    now_w = "W" if j%2 == 0 else "B"
                    now_b = "B" if j%2 == 0 else "W"
                    #print(i, j, now_w)
                    if lis[i][j] == now_w: w += 1
                    elif lis[i][j] == now_b: b+=1
                else:
                    now_b = "W" if j%2 == 0 else "B"
                    now_w = "B" if j%2 == 0 else "W"
                    #print(i, j, now_w)
                    if lis[i][j] == now_w: w += 1
                    elif lis[i][j] == now_b: b+=1
        listt += [w,b]
        w,b=0,0
        
print(min(listt))