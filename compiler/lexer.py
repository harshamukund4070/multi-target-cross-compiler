def tokenize(code):
    tokens = []
    for line in code:
        tokens.extend(line.replace(";", "").split())
    return tokens
