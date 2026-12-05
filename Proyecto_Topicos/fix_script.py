# -*- coding: utf-8 -*-
import re

with open('generate_vestia_venta_final.py', encoding='utf-8') as f:
    text = f.read()

# Fix: unescaped nested double-quotes in string on line ~117
# Replace the problematic call with a clean version
old_line = (
    '    tx(s, Inches(1.1), Inches(1.52), Inches(11.1), Inches(0.72),\n'
    '       ""Tienen en talla M?"  "Cuánto cuesta?"  "Aceptan QR?"  "Cuánto tarda el envío?"",\n'
    '       size=16, bold=True, color=WHITE)'
)
new_line = (
    '    tx(s, Inches(1.1), Inches(1.52), Inches(11.1), Inches(0.72),\n'
    '       "Tienen en talla M?  Cuanto cuesta?  Aceptan QR?  Cuanto tarda el envio?",\n'
    '       size=16, bold=True, color=WHITE)'
)
text = text.replace(old_line, new_line)

# Also fix slide3 which has a dead assignment "grad = slide.shapes... if False else None"
bad_grad = '    # Fondo degradado simulado con rectángulos\n    grad = slide.shapes.add_shape if False else None  # skip\n'
text = text.replace(bad_grad, '')

with open('generate_vestia_venta_final.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed. Now running syntax check...")
import py_compile
try:
    py_compile.compile('generate_vestia_venta_final.py', doraise=True)
    print("Syntax OK")
except py_compile.PyCompileError as e:
    print("Syntax error:", e)
