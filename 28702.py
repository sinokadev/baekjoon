a = input()
b = input()
c = input()


i = 0
if a.isdigit():
    i = int(a)+3
elif b.isdigit():
    i = int(b)+2
elif c.isdigit():
    i = int(c)+1

if i%3 == 0 and i%5 == 0:
    print("FizzBuzz")
elif i%3 == 0:
    print("Fizz")
elif i%5 == 0:
    print("Buzz")
else:
    print(i)