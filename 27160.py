aaa = {
    "STRAWBERRY":0, "BANANA": 0, "LIME":0, "PLUM":0
}
res = "NO"
for i in range(int(input())):
    a, b = input().split()
    aaa[a] += int(b)

for i in aaa.keys():
    if aaa[i] == 5:
        res = "YES"
        break

print(res)