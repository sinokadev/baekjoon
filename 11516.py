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
        #print(pointer)

    tokens.append(Token(tk.EOF))

    return tokens

keyword = ("set", "if", "else", "end", "while", "print")

def runcode(code: str):
    tokens: list[Token] = tokenize(code)

    varmap = {}

    def parse_etc(_tokens: list[Token], pc) -> tuple[int, int]:
        if _tokens[pc].name == tk.MINUS:
            pc, var = parse_etc(_tokens, pc+1)
            return (pc, -var)
        elif _tokens[pc].name == tk.NOT:
            pc, var = parse_etc(_tokens, pc+1)
            return (pc, 1 if var == 0 else 0)
        else:
            return parse_primary(_tokens, pc)

    def parse_mul(_tokens: list[Token], pc) -> tuple[int, int]:
        pc, left = parse_etc(_tokens, pc)
        while True:
            if _tokens[pc].name == tk.MULTIPL:
                pc += 1
                pc, right = parse_etc(_tokens, pc)
                left = left * right
            elif _tokens[pc].name == tk.DIVIS:
                pc += 1
                pc, right = parse_etc(_tokens, pc)
                left = int(left / right)
            elif _tokens[pc].name == tk.MOD:
                pc += 1
                pc, right = parse_etc(_tokens, pc)
                left = left - int(left / right) * right
            else:
                break
        
        return (pc, left)

    def parse_plus(_tokens: list[Token], pc) -> tuple[int, int]:
        pc, left = parse_mul(_tokens, pc)
        while True:
            if _tokens[pc].name == tk.PLUS:
                pc += 1
                pc, right = parse_mul(_tokens, pc)
                left = left + right
            elif _tokens[pc].name == tk.MINUS:
                pc += 1
                pc, right = parse_mul(_tokens, pc)
                left = left - right
            else:
                break
        
        return (pc, left)

    def parse_than(_tokens: list[Token], pc) -> tuple[int, int]:
        pc, left = parse_plus(_tokens, pc)
        while True:
            if _tokens[pc].name == tk.THAN_BIG:
                pc += 1
                pc, right = parse_plus(_tokens, pc)
                left = 1 if left > right else 0

            elif _tokens[pc].name == tk.THAN_SML:
                pc += 1
                pc, right = parse_plus(_tokens, pc)
                left = 1 if left < right else 0

            elif _tokens[pc].name == tk.TN_BIG_SME:
                pc += 1
                pc, right = parse_plus(_tokens, pc)
                left = 1 if left >= right else 0

            elif _tokens[pc].name == tk.TN_SML_SME:
                pc += 1
                pc, right = parse_plus(_tokens, pc)
                left = 1 if left <= right else 0

            else:
                break
        
        return (pc, left)
    
    def parse_eq(_tokens: list[Token], pc) -> tuple[int, int]:
        pc, left = parse_than(_tokens, pc)
        while True:
            if _tokens[pc].name == tk.SMESME:
                pc += 1
                pc, right = parse_than(_tokens, pc)
                left = 1 if left == right else 0

            elif _tokens[pc].name == tk.NOT_SME:
                pc += 1
                pc, right = parse_than(_tokens, pc)
                left = 1 if left != right else 0

            else:
                break
        
        return (pc, left)

    def parse_and(_tokens: list[Token], pc) -> tuple[int, int]:
        pc, left = parse_eq(_tokens, pc)
        while True:
            if _tokens[pc].name == tk.AND:
                pc += 1
                pc, right = parse_eq(_tokens, pc)
                left = 1 if left != 0 and right != 0 else 0
            else:
                break
        return (pc, left)

    def parse_or(_tokens: list[Token], pc) -> tuple[int, int]:
        pc, left = parse_and(_tokens, pc)
        while True:
            if _tokens[pc].name == tk.PIPE:
                pc += 1
                pc, right = parse_and(_tokens, pc)
                left = 1 if left != 0 or right != 0 else 0
            else:
                break
        return (pc, left)

    def parse_primary(_tokens: list[Token], pc) -> tuple[int, int]:
        if _tokens[pc].value not in keyword:
            if _tokens[pc].name == tk.LITER:
                return (pc+1, varmap.get(_tokens[pc].value, 0))
            elif _tokens[pc].name == tk.OPEN:
                pc, res = parse_or(_tokens, pc+1)
                return (pc+1, res)
            else:
                return (pc+1, _tokens[pc].value)
            
        return (pc, None)

    def parse_exp(_tokens: list[Token], pc) -> tuple[int, int]: # new pc, result 재귀하강파싱쓰기
        return parse_or(_tokens, pc)

    def skip_block(_tokens, pc) -> int:
        depth = 0
        while True:
            if _tokens[pc].name == tk.LITER and (_tokens[pc].value == "if" or _tokens[pc].value == "while"):
                depth += 1
            if _tokens[pc].name == tk.LITER and (_tokens[pc].value == "end"):
                pc += 1
                if depth == 0:
                    return (pc+1)
                else:
                    depth -= 1
            if _tokens[pc].name == tk.LITER and (_tokens[pc].value == "else"):
                if depth == 0:
                    return pc
            pc += 1

    def execute_block(_tokens, pc) -> int: # new pc
        while pc < len(_tokens):
            if _tokens[pc].name == tk.EOF: break
            if _tokens[pc].name == tk.LITER and (_tokens[pc].value == "end"):
                pc += 2
                break
            if _tokens[pc].name == tk.LITER and (_tokens[pc].value == "else"):
                break
            if _tokens[pc].name == tk.LITER:
                if _tokens[pc].value == "set":
                    pc += 1
                    var_name = _tokens[pc].value
                    pc, res = parse_exp(_tokens, pc+2)
                    varmap[var_name] = res
                elif _tokens[pc].value == "if":
                    pc += 1

                    pc, res = parse_exp(_tokens, pc)

                    if res == 0:
                        pc = skip_block(_tokens, pc)
                    else:
                        pc = execute_block(_tokens, pc)
                    if pc < len(_tokens) and _tokens[pc].value == "else":
                        if res != 0:
                            pc = skip_block(_tokens, pc+1)
                        else:
                            pc = execute_block(_tokens, pc+1)
                elif _tokens[pc].value == "print":
                    pc += 1
                    pc, res = parse_exp(_tokens, pc)
                    print(res)
                elif _tokens[pc].value == "while":
                    exp_pc = pc + 1
                    pc += 1

                    while True:
                        body_pc, res = parse_exp(_tokens, exp_pc)
                        if res == 0:
                            pc = skip_block(_tokens, body_pc)
                            break
                        if res != 0:
                            _ = execute_block(_tokens, body_pc)
                    
        return pc


    return execute_block(tokens, 0)

while (inp := int(input())) != 0:
    inpcode = ""

    for i in range(inp):
        inpcode += input()+"\n"

    runcode(inpcode)