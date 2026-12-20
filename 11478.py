aaa = input()

lenaa = len(aaa)


sset = set()

for i in range(lenaa):
    for j in range(1, lenaa+1):
        if i == j:
            continue
        sset.add(aaa[i:j])
        #print(aaa[i:j])
sset.remove("")
print(len(sset))