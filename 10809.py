a = input()
lis = [0 for i in range(26)]

for i in range(26):
    lis[i] = a.find(chr(i+97))
print(*lis)