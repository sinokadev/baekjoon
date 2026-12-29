#n = int(input())
#a = list(map(int, input().split()))
#aa = {i: True for i in a}
#m = int(input())
#lis = list(map(int, input().split()))
#
#for i in lis:
#    if aa.get(i, -1) != -1:
#        print(1)
#    else:
#        print(0)

def twomin_search(a: list, x): # 입력전 리스트 sort
    left = 0
    right = len(a)-1
    while True:
        mid = (left+right)//2
        if x == a[mid]:
            return True
        elif a[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
        if left > right:
            return False

n = int(input())
a = list(map(int, input().split()))
m = int(input())
lis = list(map(int, input().split()))

a.sort()

for x in lis:
    print(1 if twomin_search(a, x) else 0)
