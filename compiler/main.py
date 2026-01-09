print("MAIN FILE STARTED")

from lexer import tokenize
from parser import parse
from semantic import semantic_check
from ir_generator import generate_ir
from linux_codegen import linux_codegen
from arm_codegen import arm_codegen
from windows_codegen import windows_codegen

print("Modules imported")

# Read input source code
with open("..\\src\\input.src", "r") as f:
    code = f.readlines()

print("Input file loaded")

# Lexical analysis
tokens = tokenize(code)
print("Tokens:", tokens)

# Syntax analysis
statements = parse(tokens)
print("Statements:", statements)

# Semantic analysis
semantic_check(statements)
print("Semantic check passed")

# Intermediate code generation
ir = generate_ir(statements)
print("IR generated:", ir)

# Linux output
with open("..\\outputs\\linux\\linux.asm", "w") as f:
    f.write("\n".join(linux_codegen(ir)))

# ARM output
with open("..\\outputs\\arm\\arm.asm", "w") as f:
    f.write("\n".join(arm_codegen(ir)))

# Windows output  ✅ THIS IS WHERE YOUR CODE GOES
with open("..\\outputs\\windows\\windows.asm", "w") as f:
    f.write("\n".join(windows_codegen(ir)))

print("Multi-target compilation successful")
