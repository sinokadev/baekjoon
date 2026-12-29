import sys
def input():
    return sys.stdin.readline().rstrip()
def print(a):
    sys.stdout.write(str(a)+"\n")

from bisect import bisect_left, bisect_right

n = int(input())
a = list(map(int, input().split()))
m = int(input())
lis = list(map(int, input().split()))

a.sort()

res = []

for x in lis:
    res.append(str(bisect_right(a, x) - bisect_left(a,x)))

print(" ".join(res))