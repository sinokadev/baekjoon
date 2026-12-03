import sys

for i in range(int(sys.stdin.readline().rstrip())):
    a, b = map(int, sys.stdin.readline().rstrip().split())
    sys.stdout.write(f"{a+b}\n")