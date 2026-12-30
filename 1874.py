inp = []
n = int(input())
for i in range(n):
    inp.append(int(input()))

lis = []
counter = 1
res = []
for i in inp:
    while True:
        #print(n, counter)
        if counter-1 > n:
            print("NO")
            exit(0)
        if not lis:
            res.append("+")
            lis.append(counter)
            counter += 1
        if i == lis[-1]:
            res.append("-")
            lis.pop(-1)
            break
        else:
            res.append("+")
            lis.append(counter)
            counter += 1

print("\n".join(res))