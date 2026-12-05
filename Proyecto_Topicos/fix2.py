# -*- coding: utf-8 -*-
"""Fix multiline strings in the generated script."""
import re

with open('generate_vestia_venta_final.py', encoding='utf-8') as f:
    content = f.read()

# The issue: \n inside string literals got converted to real newlines.
# We need to find lines that are clearly continuation of a string inside a list/tuple
# The simplest fix: just re-read the file as bytes and check

# Read and show problematic area
lines = content.split('\n')
for i, line in enumerate(lines[140:160], start=141):
    print(f"{i}: {repr(line)}")
