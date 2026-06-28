#!/usr/bin/env python3
from pathlib import Path
import re, sys
patterns=[
    re.compile(r'gh[pousr]_[A-Za-z0-9_]{10,}'),
    re.compile(r'sk-[A-Za-z0-9_-]{10,}'),
    re.compile(r'-----BEGIN [^-]+PRIVATE KEY-----'),
    re.compile(r'(?<!\d)(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}(?!\d)'),
]
fail=[]
for p in Path('.').rglob('*'):
    if '.git' in p.parts or not p.is_file(): continue
    txt=p.read_text(errors='ignore')
    for pat in patterns:
        if pat.search(txt): fail.append((str(p),pat.pattern))
if fail:
    print('POTENTIAL_FINDINGS')
    for f,pat in fail: print(f, pat)
    sys.exit(1)
print('snapshot scan clean')
