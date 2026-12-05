import sys

a, b = sys.stdin.readline().rstrip().split()

dbo = set()
dbbo = set()

for _ in range(int(a)+int(b)):
    aaa = sys.stdin.readline().rstrip()
    if aaa in dbo:
        dbbo.add(aaa)
    dbo.add(aaa)

nr = "\n"
sys.stdout.write(f"{len(dbbo)}\n{nr.join(sorted(list(dbbo)))}\n")