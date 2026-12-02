white = True
res = 0

for i in range(8):
    white = i%2 == 0
    for char in input():
        if white and char == "F":
            res += 1
        white = not white

print(res)