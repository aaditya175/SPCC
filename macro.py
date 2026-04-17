# ============================================================
# SINGLE PASS MACRO PROCESSOR WITH EXPANSION (FINAL VERSION)
# ============================================================

MNT = []
MDT = []
ALA = {}

def single_pass_macro_processor(filename):
    output = []
    mdt_index = 0

    with open(filename, "r") as file:
        lines = file.readlines()

    i = 0

    while i < len(lines):
        line = lines[i].strip()

        # ---------------- MACRO DEFINITION ----------------
        if line == "MACRO":
            i += 1
            header = lines[i].strip()

            parts = header.split()
            macro_name = parts[0]
            params = parts[1:]

            # Store in MNT
            MNT.append((macro_name, mdt_index))

            # Build ALA (formal parameters)
            ALA.clear()
            for idx, param in enumerate(params):
                ALA[param] = f"#{idx}"

            # Store header in MDT
            MDT.append(header)
            mdt_index += 1
            i += 1

            # Store macro body
            while lines[i].strip() != "MEND":
                body_line = lines[i].strip()

                # Replace parameters with positional notation
                for param in ALA:
                    body_line = body_line.replace(param, ALA[param])

                MDT.append(body_line)
                mdt_index += 1
                i += 1

            MDT.append("MEND")
            mdt_index += 1
            i += 1

        # ---------------- MACRO CALL / NORMAL LINE ----------------
        else:
            words = line.split()

            if words and any(words[0] == m[0] for m in MNT):
                macro_name = words[0]
                args = words[1:]

                # Find MDT index
                mdt_ptr = next(m[1] for m in MNT if m[0] == macro_name)

                # Build actual argument table
                actual_ALA = {}
                for idx, arg in enumerate(args):
                    actual_ALA[f"#{idx}"] = arg.replace(",", "")

                j = mdt_ptr + 1  # skip header

                # Expand macro
                while MDT[j] != "MEND":
                    expanded_line = MDT[j]

                    for key in actual_ALA:
                        expanded_line = expanded_line.replace(key, actual_ALA[key])

                    output.append(expanded_line)
                    j += 1

            else:
                output.append(line)

            i += 1

    return output


# ---------------- MAIN ----------------

expanded_code = single_pass_macro_processor("input.txt")


# ---------------- DISPLAY OUTPUT ----------------

print("\n--- MACRO NAME TABLE (MNT) ---")
print("Index\tMacro Name\tMDT Index")
for index, (name, ptr) in enumerate(MNT):
    print(f"{index}\t{name}\t\t{ptr}")

print("\n--- MACRO DEFINITION TABLE (MDT) ---")
for index, line in enumerate(MDT):
    print(f"{index}\t{line}")

print("\n--- EXPANDED CODE ---")
for line in expanded_code:
    print(line)


# ============================================================
# HOW TO EXECUTE
# ============================================================

# Step 1: Open terminal
# Step 2: Create file → nano macro.py
# Step 3: Paste this code
# Step 4: Save (CTRL+O → Enter → CTRL+X)

# Step 5: Create input file → nano input.txt
# Step 6: Paste below:

# MACRO
# INCR &A
# LOAD &A
# ADD &A, ONE
# STORE &A
# MEND
# START 100
# INCR NUM
# END

# Step 7: Save file
# Step 8: Run → python3 macro.py
# Step 9: Output shows MNT, MDT, Expanded Code