import sys
input = sys.stdin.readline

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

setset = set()

for i in range(n):
    if mapmap[c[i]] == maxmap:
        setset.add(c[i])

setset = sorted(setset)

res = setset[0]

if len(setset) != 1:
    res = setset[1]

#print(sum(c)/n+0.5)

#print(c)
print(rounded(sum(c)/n))
print(c[(n-1)//2])
print(res)
print(max(c)-min(c))