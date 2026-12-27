import sys
def input():
    return sys.stdin.readline().rstrip()
def print(a):
    sys.stdout.write(a+"\n")

def run(code: str, inp: str, arraysize: int):
    array = bytearray(arraysize)
    pointer = 0
    pc = 0

    loopmap = {-1: -1}

    depth = []

    # 전처리 (괄호 짝 찾고, 짝 안맞으면 컴파일에러 띄우고, 어디에 있는 "["를 만났을때 pc를 뭐로 설정해야하는지 등 미리 정해놓는)
    for i, char in enumerate(code):
        if char == "[":
            depth.append(i)
        elif char == "]":
            loopmap[depth[-1]] = i
            del depth[-1]

    # 뒤집힌 loopmap 생성
    reverse_loopmap = {v: k for k, v in loopmap.items()}

    i = 1

    last_close = -1

    flag = False

    # 실행
    while pc < len(code):
        if i > 50000000:
            if flag:
                break
            flag = True
            i = 1
        match code[pc]:
            case ">":
                if pointer == arraysize-1:
                    pointer = 0
                else:
                    pointer += 1
            case "<":
                if pointer == 0:
                    pointer = arraysize-1
                else:
                    pointer -= 1
            case "+":
                if array[pointer] == 255:
                    array[pointer] = 0
                else:
                    array[pointer] += 1
            case "-":
                if array[pointer] == 0:
                    array[pointer] = 255
                else:
                    array[pointer] -= 1
            case ".":
                pass
            case ",":
                if inp:
                    array[pointer] = ord(inp[0])
                    inp = inp[1:]
                else:
                    array[pointer] = 255
            case "[":
                if array[pointer] == 0:
                #    ind = code[pc:-1].find("]")
                #    if ind != -1:
                #        pc = ind
                    pc = loopmap[pc]
            case "]":
                if array[pointer] != 0:
                    if flag:
                        last_close = max(last_close, pc)
                #    ind = code[0:pc].rfind("[")
                #    if ind != -1:
                #        pc = ind
                    pc = reverse_loopmap[pc]
        pc+=1
        i += 1

    return (flag, last_close, reverse_loopmap[last_close])

for i in range(int(input())):
    siz, _,_ = input().split()
    a,b,c = run(input(),input(),int(siz))
    if a:
        print(f"Loops {c} {b}")
    else:
        print("Terminates")