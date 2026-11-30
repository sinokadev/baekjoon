import datetime

y, m, d = map(int, input().split())
ey, em, ed = map(int, input().split())

today = datetime.datetime(y,m,d)
end = datetime.datetime(ey,em,ed)
res = today-end
 
if (ey, em, ed) >= (y+1000, m, d):
    print("gg")
else:
    print(f"D-{abs(res.days)}")