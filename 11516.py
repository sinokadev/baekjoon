from enum import Enum, auto

class tk(Enum):
    NOT = auto()
    THAN_BIG = auto()
    THAN_SML = auto()
    TN_BIG_SME = auto()
    TN_SML_SME = auto()
    NOT_SME = auto()
    SAME = auto()
    SMESME = auto()
    AND = auto()
    PIPE = auto()
    OPEN = auto()
    CLOSE = auto()
    MINUS = auto()
    MULTIPL = auto()
    DIVIS = auto()
    MOD = auto()
    PLUS = auto()
    LITER = auto()
    NUMBER = auto()
    EOF = auto()

class Token:
    def __init__(self, name="", value=""):
        self.name = name
        self.value = value
    def __repr__(self):
        return f"[{self.name}, {self.value}]"

def tokenize(code: str):
    pointer = 0
    tokens = []
    code += "EEEEEEEEEEEE"
    while True:
        char = code[pointer]
        nxt = code[pointer+1]
        token = Token()

        if char.isspace():
            pointer += 1
            continue

        if char == "E":
            break

        match char:
            case "!":
                if nxt == "=":
                    token.name = tk.NOT_SME
                    pointer += 1
                else: token.name = tk.NOT
            case ">":
                if nxt == "=":
                    token.name = tk.TN_BIG_SME
                    pointer += 1
                else: token.name = tk.THAN_BIG
            case "<":
                if nxt == "=":
                    token.name = tk.TN_SML_SME
                    pointer += 1
                else: token.name = tk.THAN_SML
            case "&":
                if nxt == char:
                    pointer += 1
                    token.name = tk.AND
            case "|":
                if nxt == char:
                    pointer += 1
                    token.name = tk.PIPE
            case "=":
                if nxt == "=":
                    token.name = tk.SMESME
                    pointer += 1
                else: token.name = tk.SAME
            case "(":
                token.name = tk.OPEN
            case ")":
                token.name = tk.CLOSE
            case "-":
                token.name = tk.MINUS
            case "+":
                token.name = tk.PLUS
            case "*":
                token.name = tk.MULTIPL
            case "/":
                token.name = tk.DIVIS
            case "%":
                token.name = tk.MOD
            case _:
                if char.isdecimal():
                    token.name = tk.NUMBER
                    while code[pointer].isdecimal() and code[pointer] != "E" and code[pointer] != " ":
                        token.value+=code[pointer]
                        pointer+=1
                    token.value = int(token.value)
                elif char.isalpha():
                    token.name = tk.LITER
                    while code[pointer].isalpha() and code[pointer] != "E" and code[pointer] != " ":
                        token.value+=code[pointer]
                        pointer+=1
                pointer -= 1

        tokens.append(token)
        pointer += 1
        print(pointer)

    tokens.append(Token(tk.EOF))

    return tokens

def parse_exp(tokens, pc) -> list[int, int]: # new pc, result 재귀하강파싱쓰기
    pass

def runcode(code: str):
    tokens: list[Token] = tokenize(code)

    varmap = {}

    pc = 0
    while True:
        if tokens[pc].name == tk.LITER:
            if tokens[pc].value == "set":
                pc += 1
                varmap[tokens[pc].value] = tokens[pc+2].value
                pc += 2

            elif tokens[pc].value == "if":
                pc, expres = parse_exp()
        


print(tokenize("""set n = 22
set s = 1
while n > 1
    if n % 2 == 0
        set n = n / 2
    else
        set n = 3 * n + 1
    end if
    set s = s + 1
end while
print s"""))

######