a = int(input())
res = 0
for i in range(int(input())):
    c,d = input().split()
    res += int(c)*int(d)

print("Yes" if res == a else "No")