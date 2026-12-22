text = input()

new = ""

for i in text:
    if i.isalpha():
        new+=" "
    else:
        new+=i

print(len(set(new.split())))