# One-off: add the "Field Cards" link to the Downloads submenu across every
# static page under site/ that carries the shared header nav (how-it-works,
# tools, glossary). Mirrors the pattern used by _ads/static_sidebar.py.
import sys, glob

MARKER = '<li><a href="https://www.instrumentationblog.in/downloads/engineering-reference-tables/">Reference Tables</a></li></ul>'
REPLACEMENT = '<li><a href="https://www.instrumentationblog.in/downloads/engineering-reference-tables/">Reference Tables</a></li><li><a href="https://www.instrumentationblog.in/downloads/field-cards/">Field Cards</a></li></ul>'

root = sys.argv[1] if len(sys.argv) > 1 else 'site'
changed = []
for f in glob.glob(root + '/**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='surrogateescape').read()
    if MARKER not in s or 'downloads/field-cards/' in s:
        continue
    n = s.replace(MARKER, REPLACEMENT)
    if n != s:
        open(f, 'w', encoding='utf-8', errors='surrogateescape').write(n)
        changed.append(f)

open('changed.txt', 'w').write('\n'.join(changed) + ('\n' if changed else ''))
print('CHANGED', len(changed))
