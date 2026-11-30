#!/usr/bin/env python3
"""Gera site/galeria.html (arquivo único que abre sem servidor) a partir de site/index.html e site/prompts.json."""
import re
from pathlib import Path

site = Path(__file__).resolve().parent.parent / 'site'
source = (site / 'index.html').read_text(encoding='utf-8')
data = (site / 'prompts.json').read_text(encoding='utf-8').strip().replace('</', '<\\/')

head, body = source.split('</style>', 1)
load = re.search(r"fetch\('prompts\.json'\).*?\n", source)
if not load:
    raise SystemExit('linha fetch("prompts.json") não encontrada em site/index.html')
body = body.replace(load.group(0), 'const DATA=' + data + ';\n', 1)
end = body.rfind('</script>')
body = body[:end] + 'all=DATA;init();render();\n' + body[end:]

page = (
    '<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    + head + 'body{margin:0}\n</style></head><body>' + body + '</body></html>\n'
)
(site / 'galeria.html').write_text(page, encoding='utf-8')
print(f'site/galeria.html gerado ({len(page)} bytes)')
