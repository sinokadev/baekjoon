inp = input()
res = 0

for ii in range(10):
    a,b,c,d,e,f,g,h,i,j,k,l = map(int, inp[:-1].replace("*", str(ii)))
    m = (10 - (a+3*b+c+3*d+e+3*f+g+3*h+i+3*j+k+3*l) % 10) % 10
    if m == int(inp[-1]):
        res = ii
        break

print(res)