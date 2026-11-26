import re, json, sys, urllib.request, concurrent.futures as cf
B='https://prompt-motion.com'
def get(u):
    for _ in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
        except Exception as e: err=e
    raise err
def rsc(html):
    out=''
    for m in re.finditer(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)',html):
        out+=json.loads(m.group(1))
    return out
home=rsc(get(B+'/'))
cards={}
for m in re.finditer(r'\{"slug":"([^"]+)","title":"((?:[^"\\]|\\.)*)","date":"([^"]*)".*?"video":"([^"]*)"',home):
    cards[m.group(1)]=dict(slug=m.group(1),title=json.loads('"'+m.group(2)+'"'),date=m.group(3),video=m.group(4))
print('cards',len(cards),file=sys.stderr)
def detail(slug):
    h=get(f'{B}/{slug}'); r=rsc(h)
    prompts=[json.loads('"'+x+'"') for x in re.findall(r'"prompt":"((?:[^"\\]|\\.)*)"',r)]
    txt=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>','',h,flags=re.S)))
    g=lambda k:(re.search(k+r' ([^ ]+(?: [^ ]+)?) (?:Effort|Posted|Customize|Templates)',txt) or [None,''])[1]
    model=re.search(r'Model (.+?) Effort (.+?) Posted (.+?) Customize',txt)
    src=re.search(r'"href":"(https://(?:x|twitter)\.com/[^"]+)"',r)
    return slug,dict(prompts=prompts,model=model[1] if model else '',effort=model[2] if model else '',source=src[1] if src else '',posted=model[3] if model else '')
res={}
with cf.ThreadPoolExecutor(6) as ex:
    for s,d in ex.map(detail,list(cards)):
        res[s]=d
rows=[]
for s,c in cards.items():
    d=res[s]; rows.append({**c,**d,'url':f'{B}/{s}'})
json.dump(rows,open('rows.json','w'),ensure_ascii=False,indent=1)
print(sum(1 for r in rows if r['prompts']),'with prompt of',len(rows),file=sys.stderr)
