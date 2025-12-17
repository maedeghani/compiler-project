

def lexer_line(line):
    tokens = []
    i = 0
    length = len(line)

    while i < length:
        ch = line[i]


        if ch in [' ', '\t']:
            i += 1
            continue


        if ch == '/' and i + 1 < length and line[i + 1] == '/':
            comment_text = line[i:].strip()
            tokens.append(f"comment({comment_text})")
            break

        elif ch.isdigit():
            num = ch
            i += 1
            dot_seen = False
            exp_seen = False
            while i < length:
                c = line[i]
                if c.isdigit():
                    num += c
                elif c == '.' and not dot_seen and not exp_seen:
                    dot_seen = True
                    num += c
                elif c in ['e', 'E'] and not exp_seen:
                    exp_seen = True
                    num += c
                    if i + 1 < length and line[i + 1] in ['+', '-']:
                        num += line[i + 1]
                        i += 1
                else:
                    break
                i += 1
            tokens.append(f"num({num})")
            continue


        elif ch in ['<', '>', '!', '=']:
            if i + 1 < length and line[i + 1] == '=':
                tokens.append(f"relop({ch + '='})")
                i += 2
            else:
                tokens.append(f"relop({ch})")
                i += 1
            continue


        elif ch in ['+', '-', '*', '/', '=']:
            tokens.append(f"op({ch})")
            i += 1
            continue


        elif ch == ':':
            tokens.append("colon(:)")
            i += 1
            continue

        elif ch == '(' :
            tokens.append('parentheses (')
            i += 1
            continue
        elif ch == ')':
            tokens.append('parentheses )')
            i += 1
            continue
        elif ch.isalpha() or ch == '_':
            ident = ch
            i += 1
            while i < length and (line[i].isalnum() or line[i] == '_'):
                ident += line[i]
                i += 1
            if ident in ['if', 'while', 'for' , 'elif', 'else']:
                tokens.append(f"keyword({ident})")
            else:
                tokens.append(f"id({ident})")
            continue


        else:
            tokens.append(f"error({ch})")
            i += 1

    return tokens




print("کد رو خط‌به‌خط وارد کن (برای پایان، یه خط خالی بفرست):")

lines = []
while True:
    line = input()
    if line.strip() == "":
        break
    lines.append(line)

code = "\n".join(lines)



for line in code.split('\n'):
    tokens = lexer_line(line)
    for t in tokens:
        print(t)
