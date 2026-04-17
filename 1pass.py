import re

optab = {
    "LOAD": 2,
    "MOV": 1,
    "ADD": 2,
    "JMP": 2,
    "HALT": 1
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
    opcode = parts[0] if len(parts) > 0 else None
    operand = parts[1] if len(parts) > 1 else None

    return label, opcode, operand


def pass_1(assembly_code):
    symtab = {}
    lc = 0
    address_table = []
    instructions = []

    for line in assembly_code:
        label, opcode, operand = parse_line(line)

        if label:
            if label in symtab:
                print("Duplicate label:", label)
                return None, None, None
            symtab[label] = lc

        if opcode == "START":
            lc = int(operand)
            continue

        elif opcode == "END":
            break

        elif opcode == "DS":
            address_table.append(lc)
            lc += int(operand)

        elif opcode == "DC":
            address_table.append(lc)
            lc += 1

        elif opcode in optab:
            address_table.append(lc)
            instructions.append((opcode, operand))
            lc += optab[opcode]

        else:
            print("Invalid opcode:", opcode)

    return symtab, address_table, instructions


assembly_code = [
    "START 100",
    "LOOP: LOAD 100",
    "MOV R1, R2",
    "ADD R1, 50",
    "NUM: DS 2",
    "ONE: DC 1",
    "HALT",
    "END"
]

symtab, addr, inst = pass_1(assembly_code)

print("SYMBOL TABLE:", symtab)
print("ADDRESS TABLE:", addr)
print("INSTRUCTIONS:", inst)