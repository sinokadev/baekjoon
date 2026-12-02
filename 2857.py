result = []
for i in range(5):
    if "FBI" in input():
        result.append(str(i+1))

print("HE GOT AWAY!" if not result else " ".join(result))