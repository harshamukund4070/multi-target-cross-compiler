def semantic_check(statements):
    vars = set()
    for s in statements:
        if s["var"] in vars:
            raise Exception("Semantic Error: Variable redeclared")
        vars.add(s["var"])
    return True
