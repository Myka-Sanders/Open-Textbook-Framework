#!/usr/bin/env python3
"""Check the index after a build.

    python3 tools/index_check.py [build folder] [pdf]      (default: build-check compiled/main.pdf)

1. Every "see" entry points to an entry that exists.
2. Every \\indexat page contains the word that it is indexed under (or a word in ALSO). Uses Ghostscript.
3. Every label used in backmatter/index-topics.tex exists.
"""
import glob, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
B = sys.argv[1] if len(sys.argv) > 1 else 'build-check'; pdf = sys.argv[2] if len(sys.argv) > 2 else 'compiled/main.pdf'
# entries whose page uses another form of the word
ALSO = {}
for l in open('tools/index_also.txt'):
    if '=' in l and l[0] != '#': a, b = l.strip().split('=', 1); ALSO[a.strip()] = b.strip()
pages = {}
for f in glob.glob(B + '/**/*.aux', recursive=True):
    for l in open(f, errors='replace'):
        m = re.match(r'\\newlabel\{([^{}]*)\}\{\{.*?\}\{(\d+)\}', l)
        if m and not m[1].endswith('@cref'): pages[m[1]] = int(m[2])
entries = {m[1].split('!')[0].split('@')[-1] for m in re.finditer(r'\\indexentry\{([^|]*)\|hyperpage\}', open(B + '/main.idx').read())}
src = re.sub(r'(?m)^%.*', '', open('backmatter/index-topics.tex').read()); bad = 0
for a, b in re.findall(r'\\indexsee\{(.*?)\}\{(.*?)\}\n', src):
    for t in b.split('; '):
        if t not in entries: bad += 1; print('see: no entry called "%s" (from %s)' % (t, a))
    if a.split('@')[-1] in entries: bad += 1; print('see: "%s" also has pages of its own' % a)
use = [(e, l.strip()) for e, ls in re.findall(r'\\indexat\{(.*?)\}\{(.*?)\}\n', src) for l in ls.split(',')]
for e, l in use:
    if l not in pages: bad += 1; print('no label %s (%s)' % (l, e))
use = [(e, l) for e, l in use if l in pages]
if use:   # nothing to read if no topic is placed by label
    n = int(subprocess.run(['gs', '-q', '-dNODISPLAY', '-dNOSAFER', '-c', '(%s) (r) file runpdfbegin pdfpagecount = quit' % pdf], capture_output=True, text=True).stdout)
    with tempfile.TemporaryDirectory() as d:
        step = n // 12 + 1
        def go(a): subprocess.run(['gs', '-q', '-sDEVICE=txtwrite', '-dFirstPage=%d' % a, '-dLastPage=%d' % min(n, a + step - 1), '-o', '%s/%04d-%%04d.txt' % (d, a), pdf], check=True)
        with ThreadPoolExecutor(12) as ex: list(ex.map(go, range(1, n + 1, step)))
        text = [re.sub(r'\s+', '', open(f, errors='replace').read()).replace('’', "'") for f in sorted(glob.glob(d + '/*.txt'))]
# (the text has lost some of its spaces, so all of them are removed) the second page of chapter 1 is found by its running head
if use:
    c1 = open(glob.glob('chapters/ch01-*/ch01.tex')[0]).read(); p1 = pages[re.search(r'\\label\{(ch:[^}]*)\}', c1)[1]]
    head = '%d1%s' % (p1 + 1, re.sub(r'\s+', '', re.search(r'\\chapter\{([^}]*)\}', c1)[1]))
    off = next(i for i, t in enumerate(text) if t.startswith(head)) - p1
for e, l in use:
    p = pages[l]; t = text[p + off - 1].lower(); main = e.split('!')[0].split('@')[-1]
    w = ALSO.get(e) or ALSO.get(main) or re.escape(re.sub(r's$', '', main.replace('--', '–').lower()))
    if not re.search(w.replace('\\ ', '').replace(' ', ''), t, re.I): bad += 1; print('page %d (%s) does not mention "%s"' % (p, l, e))
print('index: %d entries, %d cross-references, %d placed by label, %d to look at' % (len(entries), src.count('\\indexsee'), len(use), bad))
