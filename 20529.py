def getdif(x, y):
    dif = 0
    for l in range(4):
        if x[l] != y[l]:
            dif += 1
    return dif

mbtis = ["ISTJ", "ISFJ", "INFJ", "INTJ", "ISTP", "ISFP", "INFP", "INTP", "ESTP", "ESFP", "ENFP", "ENTP", "ESTJ", "ESFJ", "ENFJ", "ENTJ"]

for _ in range(int(input())):
    pepls = int(input())
    lis = input().split()

    allmbti = [i for i in mbtis if i in lis]
    lenof = len(allmbti)
    #print(allmbti)
    if lenof == 1:
        print(0)
    else:
        reslis = []
        for i in range(lenof):
            for j in range(lenof):
                for k in range(lenof):
                    if i == j or j == k or i == k:
                        continue
                    aaa = getdif(allmbti[i], allmbti[j])+getdif(allmbti[j], allmbti[k])+getdif(allmbti[i], allmbti[k])
                    reslis.append(aaa)
                    #print(aaa, allmbti[i], allmbti[j], allmbti[k],i,j,k)
        #print(reslis)
        print(min(reslis))