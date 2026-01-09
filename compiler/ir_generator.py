def generate_ir(statements):
    ir = []
    for s in statements:
        ir.append(f"{s['var']} = {s['op1']} {s['op']} {s['op2']}")
    return ir
