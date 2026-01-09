def arm_codegen(ir):
    code = []
    for line in ir:
        l, expr = line.split("=")
        o1, op, o2 = expr.split()
        code.append(f"LDR R0, {o1}")
        code.append(f"{'ADD' if op=='+' else 'MUL'} R0, R0, {o2}")
        code.append(f"STR R0, {l}\n")
    return code
