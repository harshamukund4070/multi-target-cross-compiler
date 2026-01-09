def windows_codegen(ir):
    code = []
    for line in ir:
        l, expr = line.split("=")
        o1, op, o2 = expr.split()
        code.append(f"MOV EAX, {o1}")
        if op == "+":
            code.append(f"ADD EAX, {o2}")
        elif op == "*":
            code.append(f"IMUL EAX, {o2}")
        code.append(f"MOV {l}, EAX\n")
    return code
