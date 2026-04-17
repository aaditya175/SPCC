productions = {}
first = {}
follow = {}

def add_to_set(s, val):
    if val not in s:
        s.add(val)

def find_first(symbol):
    if symbol not in productions:
        return {symbol}

    result = set()

    for prod in productions[symbol]:
        if prod == "#":
            result.add("#")
        else:
            for char in prod:
                temp = find_first(char)
                result.update(temp - {"#"})
                if "#" not in temp:
                    break
            else:
                result.add("#")

    return result

def find_follow(symbol):
    result = set()

    if symbol == start_symbol:
        result.add("$")

    for lhs in productions:
        for prod in productions[lhs]:
            for i in range(len(prod)):
                if prod[i] == symbol:
                    if i + 1 < len(prod):
                        next_symbol = prod[i+1]
                        first_next = find_first(next_symbol)
                        result.update(first_next - {"#"})

                        if "#" in first_next:
                            result.update(find_follow(lhs))
                    else:
                        if lhs != symbol:
                            result.update(find_follow(lhs))

    return result


# -------- INPUT --------
n = int(input("Enter number of productions: "))

print("Enter productions (Example: S=AB):")
for _ in range(n):
    p = input()
    lhs, rhs = p.split("=")

    if lhs not in productions:
        productions[lhs] = []

    productions[lhs].append(rhs)

start_symbol = list(productions.keys())[0]

# -------- FIRST --------
for non_terminal in productions:
    first[non_terminal] = find_first(non_terminal)

# -------- FOLLOW --------
for non_terminal in productions:
    follow[non_terminal] = find_follow(non_terminal)

# -------- OUTPUT --------
print("\nFIRST Sets:")
for nt in first:
    print(f"FIRST({nt}) = {first[nt]}")

print("\nFOLLOW Sets:")
for nt in follow:
    print(f"FOLLOW({nt}) = {follow[nt]}")


# ================= EXECUTION STEPS =================
# Step 1: Open any editor (VS Code / Notepad++)
# Step 2: Save file as first_follow.py
# Step 3: Open terminal
# Step 4: Run command → python first_follow.py
# Step 5: Enter number of productions
# Step 6: Enter productions like:
#         S=AB
#         A=a
#         B=b
# Step 7: FIRST and FOLLOW sets will be displayed
# ============================================================
# NOTES:
# ============================================================

# '#' represents epsilon (empty string)
# It means the production can derive nothing (i.e., it can be skipped)

# '$' represents end of input marker
# It is used in FOLLOW set to indicate the end of the string

# Only uppercase letters (A–Z) are treated as non-terminals
# Lowercase letters (a–z) and symbols are treated as terminals

# This program works best for simple grammar (lab exam level)

# ============================================================