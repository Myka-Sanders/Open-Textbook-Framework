"""List every figure with its caption, label and the text in its drawing, as JSON.

    python3 tools/figlist.py          writes build-logs/figs.json
"""
import re,glob,json,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.makedirs('build-logs',exist_ok=True)
macros={}
for f in glob.glob('chapters/**/*.tex',recursive=True)+glob.glob('backmatter/*.tex'):
    s=open(f).read()
    for m in re.finditer(r'\\newcommand\{\\(fig[A-Za-z]+)\}\{',s):
        i=m.end(); d=1; j=i
        while d and j<len(s):
            if s[j]=='{': d+=1
            elif s[j]=='}': d-=1
            j+=1
        macros[m.group(1)]=s[i:j-1]
def labels(code):
    for k,v in macros.items():
        if '\\'+k in code: code+=v
    t=re.findall(r'node[^{;]*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}',code)
    t=[re.sub(r'\s+',' ',x).strip() for x in t if x.strip()]
    return list(dict.fromkeys(t))[:25]
out=[]
for f in sorted(glob.glob('chapters/**/*.tex',recursive=True)+glob.glob('backmatter/*.tex')):
    s=open(f).read()
    for m in re.finditer(r'\\begin\{(figure\*?)\}(.*?)\\end\{\1\}',s,re.S):
        body=m.group(2)
        cap=re.search(r'\\caption\{(.*)',body,re.S)
        c=cap.group(1) if cap else ''
        lab=re.search(r'\\label\{([^}]*)\}',body)
        out.append(dict(file=f,pos=m.start(),kind='figure',label=lab.group(1) if lab else None,
          caption=re.sub(r'\s+',' ',c)[:260],labels=labels(body)))
json.dump(out,open('build-logs/figs.json','w'),indent=0)
print(len(out))
