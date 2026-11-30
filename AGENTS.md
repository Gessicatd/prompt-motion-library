# AGENTS.md

Instruções para agentes de código (Codex, Antigravity, Claude Code e outros) que trabalham neste repositório.

## O que é

Biblioteca de 242 prompts de motion graphics e vídeo coletados de prompt-motion.com, com uma galeria para buscar, personalizar e copiar os prompts. Os prompts e vídeos pertencem aos criadores: sempre preserve os campos `source` (link do post original) e `author`.

## Estrutura

- `site/index.html`: **código-fonte da galeria.** Carrega `site/prompts.json` com `fetch`. Edite este arquivo.
- `site/prompts.json`: dados. Um array JSON com um registro por linha.
- `site/galeria.html`: **arquivo gerado.** Não edite à mão. Regenere com `python3 scripts/build_galeria.py`.
- `data/`: a mesma tabela em `.xlsx` e `.csv`.
- `skills/prompt-motion/`: skill do Claude Code. `data/prompts.json` dentro dela é uma cópia dos dados e `scripts/search.py` busca nela. Os scripts `refresh_*.py` atualizam os dados a partir do site.
- `scripts/build_galeria.py`: gera `site/galeria.html`.

## Regras

1. Depois de alterar `site/index.html` ou `site/prompts.json`, rode `python3 scripts/build_galeria.py`.
2. Se alterar os dados, mantenha as cópias iguais: `site/prompts.json`, `skills/prompt-motion/data/prompts.json`, e as tabelas em `data/`.
3. A galeria é um único arquivo HTML, sem etapa de build e sem dependências além da fonte do Google Fonts. Não adicione frameworks.
4. Interface em português do Brasil. Os prompts ficam no idioma original, com a tradução na coluna `translation`.
5. Tema claro e escuro por variáveis CSS em `:root`. Funcione em celular (400 px) sem rolagem horizontal.

## Como testar

```bash
python3 -m http.server -d site 8000
```

Abra http://localhost:8000. Confira: 242 cards, busca, filtros por tag e stack, botão Copiar, painel Personalizar (troca duração, BPM e formato no texto e acrescenta o bloco `<customization>`). Para a versão gerada, abra `site/galeria.html` direto pelo arquivo.

## Fluxo com git

Rode `git pull` antes de começar e faça commit e push ao terminar. Várias ferramentas editam o mesmo repositório, então não deixe alterações sem commit ao trocar de ferramenta.
