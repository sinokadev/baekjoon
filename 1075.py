n = input()
f = int(input())

for i in range(100):
    if i < 10:
        if int(n[:-2]+"0"+str(i))%f == 0:
            print("0"+str(i))
            break
    else:
        if int(n[:-2]+str(i))%f == 0:
            print(i)
            break
