import re

OPTAB = {
    "LOAD": ("01", 2),
    "MOV": ("02", 1),
    "ADD": ("03", 2),
    "SUB": ("04", 2),
    "MUL": ("05", 2),
    "DIV": ("06", 2),
    "JMP": ("07", 2),
    "HALT": ("FF", 1)
}

def parse_line(line):
    line = line.split(';')[0].strip()
    if not line:
        return None, None, None

    label = None
    if ':' in line:
        parts = line.split(':')
        label = parts[0].strip()
        line = parts[1].strip()

    parts = line.split(maxsplit=1)
    opcode = parts[0] if parts else None
    operand = parts[1] if len(parts) > 1 else None

    return label, opcode, operand


def pass1(assembly_code):
    symtab = {}
    lc = 0
    intermediate = []

    for line in assembly_code:
        label, opcode, operand = parse_line(line)

        if opcode == "START":
            lc = int(operand)
            continue

        if label:
            if label in symtab:
                print("Error: Duplicate label", label)
                return None, None
            symtab[label] = lc

        if opcode == "END":
            break

        elif opcode == "DS":
            intermediate.append((lc, opcode, operand))
            lc += int(operand)

        elif opcode == "DC":
            intermediate.append((lc, opcode, operand))
            lc += 1

        elif opcode in OPTAB:
            intermediate.append((lc, opcode, operand))
            lc += OPTAB[opcode][1]

        else:
            print("Error: Invalid opcode", opcode)
            return None, None

    return symtab, intermediate


def pass2(symtab, intermediate):
    machine_code = []

    for lc, opcode, operand in intermediate:

        if opcode == "DS":
            machine_code.append(f"{lc} : ---")
            continue

        elif opcode == "DC":
            machine_code.append(f"{lc} : {operand}")
            continue

        opcode_bin = OPTAB[opcode][0]

        if operand:
            operand = operand.replace(",", "").strip()

            if operand in symtab:
                operand_val = symtab[operand]
            else:
                operand_val = operand
        else:
            operand_val = "00"

        machine_code.append(f"{lc} : {opcode_bin} {operand_val}")

    return machine_code


assembly_code = [
    "START 100",
    "LOOP: LOAD NUM",
    "ADD ONE",
    "MOV R1, R2",
    "NUM: DC 5",
    "ONE: DC 1",
    "HALT",
    "END"
]

symtab, intermediate = pass1(assembly_code)

if symtab:
    print("SYMBOL TABLE:")
    for k, v in symtab.items():
        print(k, ":", v)

    print("\nINTERMEDIATE CODE:")
    for i in intermediate:
        print(i)

    machine_code = pass2(symtab, intermediate)

    print("\nFINAL MACHINE CODE:")
    for line in machine_code:
        print(line)