# Prompt Motion Library

242 prompts reais de vídeo e motion graphics feitos com Claude, coletados de [prompt-motion.com](https://prompt-motion.com), com link para o vídeo de demonstração e para o post original de cada autor.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `data/` | Tabela completa em `.xlsx` e `.csv` (título, prompt, tradução, vídeo, post, autor, tags, data, modelo, esforço, stack, iterações). |
| `site/` | Galeria com busca, filtros, botão de copiar e painel Personalizar. Dê dois cliques em `site/galeria.html`: ela funciona sem servidor e sem internet. `site/index.html` é a versão que carrega `prompts.json` e precisa de um servidor local (`python3 -m http.server -d site`). |
| `skills/prompt-motion/` | Skill do Claude Code que busca os prompts mais parecidos com o seu pedido e os adapta. |

## Instalar a skill

```bash
cp -r skills/prompt-motion ~/.claude/skills/
python3 ~/.claude/skills/prompt-motion/scripts/search.py kinetic type
```

## Atualizar os dados

Com acesso de rede a `prompt-motion.com`, rode em ordem os scripts `refresh_*.py` de `skills/prompt-motion/scripts/` (veja `SKILL.md`). Depois copie o novo `prompts.json` para `site/` e para `skills/prompt-motion/data/`.

## Direitos

Os prompts e os vídeos pertencem aos criadores, e o site de origem os credita. Este repositório não define licença para esse conteúdo. Mantenha o repositório privado ou peça autorização aos autores antes de publicá-lo, e cite sempre o post original ao reutilizar um prompt.
