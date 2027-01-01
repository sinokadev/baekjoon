lis = []
for i in range(666, 2666799+1):
    if "666" in str(i):
        lis.append(i)

print(lis[int(input())-1])