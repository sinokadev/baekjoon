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

    return tokens

def parse(tokens:list[Token]):
    tks: tuple[Token] = tuple(tokens)
    ast = []
    i = 0
    now = tks[i]

    def next_tk():
        global i, now
        i += 1
        now = tks[i]

    while True:
        if now.name == tk.LITER:
            match now.value:
                case "set":
                    ast.append({"type": "setval", "name": "", "value": None})
                    next_tk()
                    ast[-1]["name"] = now.value
                    next_tk();next_tk()
                    ast[-1]["value"]=now.value
                case "print":
                    ast.append({"type": "print", "value": None})
                    next_tk()
                    ast[-1]["value"]=now.value
                case "while":
                    

        i += 1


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