import re, json, urllib.request, concurrent.futures as cf
rows=json.load(open('rows.json'))
LAB=['Model','Effort','Stack','Iterations','Posted']
def meta(r):
    h=urllib.request.urlopen(urllib.request.Request(r['url'],headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
    t=re.sub(r'<script.*?</script>','',h,flags=re.S)
    t=re.sub(r'<[^>]+>','|',t); t=re.sub(r'\s*\|\s*(\|\s*)*','|',t)
    m=re.search(r'\|\.\|(Model\|.*?)\|Customize a prompt',t,re.S)
    d={}
    if m:
        parts=m.group(1).split('|')
        for i,p in enumerate(parts[:-1]):
            if p in LAB: d[p]=parts[i+1]
    return r['slug'],d
with cf.ThreadPoolExecutor(6) as ex:
    md=dict(ex.map(meta,rows))
for r in rows:
    d=md[r['slug']]
    r.update(model=d.get('Model',''),effort=d.get('Effort',''),stack=d.get('Stack',''),iterations=d.get('Iterations',''),posted=d.get('Posted',''))
json.dump(rows,open('rows.json','w'),ensure_ascii=False,indent=1)
import collections
print(collections.Counter(r['model'] for r in rows).most_common(5),collections.Counter(r['stack'] for r in rows).most_common(6),sum(1 for r in rows if not r['posted']))
