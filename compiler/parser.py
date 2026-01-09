def parse(tokens):
    statements = []
    i = 0
    while i < len(tokens):
        if tokens[i] == "int":
            statements.append({
                "type": "declaration",
                "var": tokens[i+1],
                "op1": tokens[i+3],
                "op": tokens[i+4],
                "op2": tokens[i+5]
            })
            i += 6
    return statements
