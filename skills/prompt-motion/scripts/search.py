#!/usr/bin/env python3
import json, re, sys, os
data = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'data', 'prompts.json'), encoding='utf-8'))
args = sys.argv[1:]
limit = 5
full = '--full' in args
if '--limit' in args:
    limit = int(args[args.index('--limit') + 1])
stack = args[args.index('--stack') + 1].lower() if '--stack' in args else ''
terms = [t.lower() for t in re.findall(r'[\w-]+', ' '.join(a for a in args if not a.startswith('--') and not a.isdigit() and a.lower() != stack))]
def score(r):
    if stack and stack not in r['stack'].lower():
        return 0
    hay = {'title': r['title'], 'tags': r['tags'], 'stack': r['stack'], 'prompt': r['prompt'], 'translation': r['translation']}
    s = 0
    for t in terms:
        s += 5 * (t in hay['title'].lower()) + 4 * (t in hay['tags'].lower()) + 3 * (t in hay['stack'].lower())
        s += min(hay['prompt'].lower().count(t) + hay['translation'].lower().count(t), 3)
    return s
hits = sorted((r for r in data if r['prompt'][0] != '(' and score(r) > 0), key=score, reverse=True)[:limit]
if not hits:
    print('no match'); sys.exit(0)
for r in hits:
    print('=' * 70)
    print(f"{r['title']}  [{r['stack'] or 'stack n/a'} | {r['tags']} | {r['model']} {r['effort']}]")
    print(f"video: {r['video']}\npost:  {r['source']}")
    p = r['translation'] or r['prompt']
    print('prompt:', p if full else p[:700] + ('...' if len(p) > 700 else ''))
