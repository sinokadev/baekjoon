b = [0]*10001
c = []
for i in range(int(input())):
    inp = int(input())
    b[inp] += 1

for i in range(10001):
    for _ in range(b[i]):
        print(i)
