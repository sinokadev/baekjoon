a,b = map(int, input().split())
aaa = list(range(1,a+1))

counter = b-1

lis = []

for i in range(a-1):
    lis.append(aaa.pop(counter))
    counter=(((b-1)+counter)%(len(aaa)))

lis.append(aaa[0])

print("<"+", ".join(map(str,lis))+">")