import re,json,urllib.request
rows=json.load(open('rows.json'))
def rsc(h): return ''.join(json.loads(m.group(1)) for m in re.finditer(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)',h))
def resolve(s,ref):
    m=re.search(r'(?m)^'+re.escape(ref)+r':T([0-9a-f]+),',s)
    if not m: return None
    n=int(m.group(1),16); b=s[m.end():].encode()[:n]
    return b.decode('utf-8','ignore')
fixed=0
for r in rows:
    if any(re.fullmatch(r'\$[0-9a-f]+',p) for p in r['prompts']):
        h=urllib.request.urlopen(urllib.request.Request(r['url'],headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
        s=rsc(h); new=[]
        for p in r['prompts']:
            t=resolve(s,p[1:]) if re.fullmatch(r'\$[0-9a-f]+',p) else p
            new.append(t if t else p)
        r['prompts']=new; fixed+=1
json.dump(rows,open('rows.json','w'),ensure_ascii=False,indent=1)
print('fixed',fixed,'remaining',sum(1 for r in rows if any(re.fullmatch(r'\$[0-9a-f]+',p) for p in r['prompts'])))
