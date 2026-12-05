def yaksu(n):
    yaksus = []
    for i in range(1, int(n**0.5)+1):
        if n%i == 0:
            yaksus.append(i)
            yaksus.append(n//i)

    return sorted(list(set(yaksus)))

input()
a = 0
for i in input().split():
    if i == "1":
        continue
    if len(yaksu(int(i))) is 2:
        a += 1
print(a)