# ---------- PARSER ----------
def parse_grammar(lines):
    grammar = {}
    for line in lines:
        left, right = line.split(":")
        grammar[left.strip()] = [p.strip() for p in right.split("|")]
    return grammar


# ---------- FIRST ----------
def compute_first(grammar):
    FIRST = {nt: set() for nt in grammar}

    def is_terminal(x):
        return not x.isupper() and x != 'ε'

    changed = True
    while changed:
        changed = False
        for A, prods in grammar.items():
            for prod in prods:
                symbols = prod.split()

                if prod == 'ε':
                    if 'ε' not in FIRST[A]:
                        FIRST[A].add('ε')
                        changed = True
                    continue

                add_epsilon = True
                for s in symbols:
                    if is_terminal(s):
                        if s not in FIRST[A]:
                            FIRST[A].add(s)
                            changed = True
                        add_epsilon = False
                        break
                    else:
                        before = len(FIRST[A])
                        FIRST[A] |= (FIRST[s] - {'ε'})
                        if len(FIRST[A]) != before:
                            changed = True
                        if 'ε' not in FIRST[s]:
                            add_epsilon = False
                            break

                if add_epsilon:
                    if 'ε' not in FIRST[A]:
                        FIRST[A].add('ε')
                        changed = True

    return FIRST


# ---------- FOLLOW ----------
def compute_follow(grammar, FIRST, start):
    FOLLOW = {nt: set() for nt in grammar}
    FOLLOW[start].add('$')

    def is_terminal(x):
        return not x.isupper() and x != 'ε'

    changed = True
    while changed:
        changed = False

        for A, prods in grammar.items():
            for prod in prods:
                symbols = prod.split()


                for i, B in enumerate(symbols):
                    if B not in grammar:
                        continue

                    # β = symbols بعد از B
                    beta = symbols[i+1:]

                    # --- قانون 1 ---
                    if beta:
                        epsilon_in_all = True
                        for sym in beta:
                            if is_terminal(sym):
                                if sym not in FOLLOW[B]:
                                    FOLLOW[B].add(sym)
                                    changed = True
                                epsilon_in_all = False
                                break
                            else:
                                before = len(FOLLOW[B])
                                FOLLOW[B] |= (FIRST[sym] - {'ε'})
                                if len(FOLLOW[B]) != before:
                                    changed = True
                                if 'ε' not in FIRST[sym]:
                                    epsilon_in_all = False
                                    break

                        # --- قانون 2 ---
                        if epsilon_in_all:
                            before = len(FOLLOW[B])
                            FOLLOW[B] |= FOLLOW[A]
                            if len(FOLLOW[B]) != before:
                                changed = True

                    else:
                        # B آخر تولید است
                        before = len(FOLLOW[B])
                        FOLLOW[B] |= FOLLOW[A]
                        if len(FOLLOW[B]) != before:
                            changed = True

    return FOLLOW



# ---------- MAIN ----------
print("گرامر را خط‌به‌خط وارد کن (خط خالی = پایان):")
lines = []
while True:
    line = input()
    if not line.strip():
        break
    lines.append(line)

grammar = parse_grammar(lines)
start_symbol = list(grammar.keys())[0]

FIRST = compute_first(grammar)
FOLLOW = compute_follow(grammar, FIRST, start_symbol)

print("\n===== FIRST =====")
for k, v in FIRST.items():
    print(f"FIRST({k}) = {v}")

print("\n===== FOLLOW =====")
for k, v in FOLLOW.items():
    print(f"FOLLOW({k}) = {v}")
