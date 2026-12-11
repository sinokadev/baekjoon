def getdif(x, y):
    dif = 0
    for l in range(4):
        if x[l] != y[l]:
            dif += 1
    return dif

for _ in range(int(input())):
    pepls = int(input())
    lis = input().split()

    if pepls >= 33:
        print(0)
    else:
        reslis = []
        
        for i in range(pepls):
            for j in range(pepls):
                for k in range(pepls):
                    if i == j or j == k or i == k:
                        continue
                    aaa = getdif(lis[i], lis[j])+getdif(lis[j], lis[k])+getdif(lis[i], lis[k])
                    reslis.append(aaa)
                    #print(aaa, lis[i], lis[j], lis[k],i,j,k)
                    
        #print(reslis)
        print(min(reslis))