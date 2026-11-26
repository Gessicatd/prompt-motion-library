import re,json,urllib.request,csv
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment,PatternFill
rows=json.load(open('rows.json'))
h=urllib.request.urlopen(urllib.request.Request('https://prompt-motion.com/',headers={'User-Agent':'Mozilla/5.0'})).read().decode()
home=''.join(json.loads(m.group(1)) for m in re.finditer(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)',h))
meta={}
for m in re.finditer(r'\{"slug":"([^"]+)","title":"(?:[^"\\]|\\.)*","date":"[^"]*","tags":\[[^\]]*\],"contentTags":\[([^\]]*)\],"promptShared":(\w+),"handle":"([^"]*)"',home):
    meta[m.group(1)]=(m.group(2).replace('"','').replace(',',', '),m.group(4))
H=['#','Título','Prompt','Tradução do prompt','Vídeo (mp4)','Página','Post original','Autor','Tags','Data','Modelo','Esforço','Stack','Iterações']
wb=Workbook();ws=wb.active;ws.title='Prompts'
ws.append(H)
for i,r in enumerate(rows,1):
    tags,handle=meta.get(r['slug'],('',''))
    p=r['prompts']
    prompt=p[0] if p else '(prompt não compartilhado pelo autor)'
    tr=p[1] if len(p)>1 else ''
    ws.append([i,r['title'],prompt,tr,r['video'],r['url'],r['source'],'@'+handle if handle else '',tags,r['date'],r['model'],r['effort'],r['stack'],r['iterations']])
    for c in (5,6,7):
        cell=ws.cell(row=i+1,column=c)
        if cell.value: cell.hyperlink=cell.value; cell.font=Font(color='0563C1',underline='single')
for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='222222')
for col,w in zip('ABCDEFGHIJKLMN',[5,34,90,60,40,40,40,18,26,12,12,10,16,16]): ws.column_dimensions[col].width=w
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
ws.freeze_panes='C2'; ws.auto_filter.ref=ws.dimensions
wb.save('prompt-motion-prompts.xlsx')
with open('prompt-motion-prompts.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f)
    for row in ws.iter_rows(values_only=True): w.writerow(row)
print(len(rows),sum(1 for v in meta.values()))
