a = input().split()

lis = sorted(map(int, input().split()))

time = 0
count = 0

for i in lis:
    count += i
    time += count

print(time)