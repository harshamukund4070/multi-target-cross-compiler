def linux_codegen(ir):
    code = []
    for line in ir:
        l, expr = line.split("=")
        o1, op, o2 = expr.split()
        code.append(f"MOV R1, {o1}")
        code.append(f"{'ADD' if op=='+' else 'MUL'} R1, {o2}")
        code.append(f"MOV {l}, R1\n")
    return code
