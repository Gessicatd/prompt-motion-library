import re,json,urllib.request,concurrent.futures as cf
rows=json.load(open('rows.json'))
def f(r):
    h=urllib.request.urlopen(urllib.request.Request(r['url'],headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
    m=re.search(r'href="(https?://(?:x|twitter)\.com/[^"/]+/status/\d+[^"]*)"',h)
    return r['slug'],m[1] if m else ''
with cf.ThreadPoolExecutor(6) as ex: d=dict(ex.map(f,rows))
for r in rows: r['source']=d[r['slug']]
json.dump(rows,open('rows.json','w'),ensure_ascii=False,indent=1)
print('sem post:',sum(1 for r in rows if not r['source']))
