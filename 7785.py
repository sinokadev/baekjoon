a = set()

for i in range(int(input())):
    name, el = input().split()
    if el == "enter":
        a.add(name)
    else:
        a.remove(name)

print("\n".join(sorted(list(a), reverse=True)))