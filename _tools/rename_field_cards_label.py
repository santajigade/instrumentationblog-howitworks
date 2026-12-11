# One-off: rename the Downloads submenu link label from "Field Cards" to
# "Printable Field Cards" (URL unchanged) across every matching page.
import sys, glob

OLD = '<a href="https://www.instrumentationblog.in/downloads/field-cards/">Field Cards</a>'
NEW = '<a href="https://www.instrumentationblog.in/downloads/field-cards/">Printable Field Cards</a>'

root = sys.argv[1] if len(sys.argv) > 1 else 'site'
changed = []
for f in glob.glob(root + '/**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='surrogateescape').read()
    if OLD not in s:
        continue
    n = s.replace(OLD, NEW)
    if n != s:
        open(f, 'w', encoding='utf-8', errors='surrogateescape').write(n)
        changed.append(f)

open('changed.txt', 'w').write('\n'.join(changed) + ('\n' if changed else ''))
print('CHANGED', len(changed))
