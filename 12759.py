first = int(input())

sec = 0
if first == 2:
    sec = 1
else:
    sec = 2

lis = [[999,998,997],[996,995,994],[993,992,991]]

for i in range(9):
    x, y = map(int, input().split())

    if i%2 == 0:
        lis[x-1][y-1] = first
    else:
        lis[x-1][y-1] = sec

    if lis[0][0]==lis[0][1]==lis[0][2] or lis[1][0]==lis[1][1]==lis[1][2] or lis[2][0]==lis[2][1]==lis[2][2] or lis[0][0]==lis[1][1]==lis[2][2] or lis[0][2]==lis[1][1]==lis[2][0]:
        print(first if i%2 == 0 else sec)
        exit()
    if lis[0][0]==lis[1][0]==lis[2][0] or lis[0][1]==lis[1][1]==lis[2][1] or lis[0][2]==lis[1][2]==lis[2][2]:
        print(first if i%2 == 0 else sec)
        exit()

print(0)