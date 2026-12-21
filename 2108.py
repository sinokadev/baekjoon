import sys
input = sys.stdin.readline
def print(a):
    sys.stdout.write(str(a)+"\n")

n = int(input())

def rounded(n):
    if n < 0:
        return -int((-n)+0.5)
    else:
        return int(n+0.5)

c = []

for i in range(n):
    c.append(int(input()))

c.sort()

mapmap = {}

for i in range(n):
    mapmap[c[i]] = mapmap.get(c[i], 0) + 1

#print(mapmap)

maxmap = max(mapmap.values())

mins = []

for key,vel in mapmap.items():
    if maxmap == vel:
        mins.append(key)

res = mins[0]

if len(mins) != 1:
    res = mins[1]

#print(sum(c)/n+0.5)

#print(c)
print(rounded(sum(c)/n))
print(c[(n-1)//2])
print(res)
print(c[-1]-c[0])