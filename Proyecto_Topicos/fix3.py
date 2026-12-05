# -*- coding: utf-8 -*-
"""Fix all broken multiline strings in the generated PPTX script."""

with open('generate_vestia_venta_final.py', encoding='utf-8') as f:
    lines = f.readlines()

fixed = []
i = 0
while i < len(lines):
    line = lines[i]
    # Detect a string that starts but has an unmatched quote
    # Specifically: a line ending without closing its string (broken by real newline)
    # Strategy: join continuation lines
    stripped = line.rstrip('\r\n')
    # Count unescaped double-quotes in line
    # If odd number inside a list/tuple context, next line is a continuation
    if i + 1 < len(lines):
        next_line = lines[i+1].rstrip('\r\n')
        # Check if this line has an unclosed string (simplistic: ends mid-string)
        # A broken string will have the continuation on the next line without proper Python syntax
        # Heuristic: line ends without a comma or closing bracket after content
        # Specific cases we know about:
        combined = stripped + 'SPLIT' + next_line
        # Check specific pattern: line ends with a plain string fragment (no comma)
        if (stripped.endswith('"') is False and 
            not stripped.endswith(',') and 
            not stripped.endswith('(') and
            not stripped.endswith('[') and
            not stripped.endswith(':') and
            not stripped.endswith(')') and
            not stripped.endswith(']') and
            not stripped == '' and
            not stripped.startswith('#') and
            '"' in stripped and
            not stripped.endswith('\\') and
            stripped.count('"') % 2 == 1):
            # Broken string: join with next line using space
            fixed.append(stripped + ' ' + next_line.lstrip() + '\n')
            i += 2
            continue
    fixed.append(lines[i])
    i += 1

with open('generate_vestia_venta_final.py', 'w', encoding='utf-8') as f:
    f.writelines(fixed)

# Verify syntax
import py_compile, io, sys
try:
    py_compile.compile('generate_vestia_venta_final.py', doraise=True)
    print("Syntax OK")
except py_compile.PyCompileError as e:
    # Print only ASCII portion
    msg = str(e).encode('ascii','replace').decode('ascii')
    print("Error:", msg)
