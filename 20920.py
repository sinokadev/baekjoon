import sys
def input():
    return sys.stdin.readline().rstrip()
def print(a):
    sys.stdout.write(str(a)+"\n")

n, m = map(int, input().split())
words = []
for i in range(n):
    a = input()
    if len(a) >= m:
        words.append(a)

mapmap = {}

for i in range(len(words)):
    mapmap[words[i]] = mapmap.get(words[i], 0) + 1

#print(mapmap)

words = list(set(words))

words.sort(key=lambda x: (-mapmap[x], -len(x), x))
#print("---")
print("\n".join(words))