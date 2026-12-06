cube = [
    [["w","w","w"],["w","w","w"],["w","w","w"]], # 위에서부터 1, 2, 3번째 가로 줄
    [["y","y","y"],["y","y","y"],["y","y","y"]],
    [["r","r","r"],["r","r","r"],["r","r","r"]],
    [["o","o","o"],["o","o","o"],["o","o","o"]],
    [["g","g","g"],["g","g","g"],["g","g","g"]],
    [["b","b","b"],["b","b","b"],["b","b","b"]]
] # U D F B L R

n = int(input())
rotates = input().split()

def up(c:list[list[str]]):
    c[0] = list(map(list, zip(*c[0][::-1])))
    c[2][2], c[3][2], c[4][2], c[5][2] = c[5][2], c[4][2], c[2][2], c[3][2]

def up_rev(c:list[list[str]]):
    c[0] = list(map(list, zip(*c[0])[::-1]))
    c[2][2], c[3][2], c[4][2], c[5][2] = c[4][2], c[5][2], c[3][2], c[2][2]


def down(c:list[list[str]]):
    c[1] = list(map(list, zip(*c[1][::-1])))
    c[2][0], c[3][0], c[4][0], c[5][0] = c[4][0], c[5][0], c[3][0], c[2][0]

def down_rev(c:list[list[str]]):
    c[1] = list(map(list, zip(*c[1])[::-1]))
    c[2][0], c[3][0], c[4][0], c[5][0] = c[5][0], c[4][0], c[2][0], c[3][0]

###### 