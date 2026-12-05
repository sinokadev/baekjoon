n = input()
nn = int(n)
res = 0

for i in range(1, 1000001):
    nmk = i
    for j in str(i):
        nmk += int(j)
    if nmk == nn:
        res = i
        break

print(res)