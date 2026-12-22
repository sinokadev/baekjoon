aaa = {
"A+":4.5,
"A0":4.0,
"B+":3.5,
"B0":3.0,
"C+":2.5,
"C0":2.0,
"D+":1.5,
"D0":1.0,
"F":0.0
}

sum1 = 0.0
sum2 = 0.0

for i in range(20):
    name, hak, pyan = input().split()

    if pyan == "P":
        continue

    sum1 += aaa[pyan]*float(hak)
    sum2 += float(hak)

print(sum1/sum2)