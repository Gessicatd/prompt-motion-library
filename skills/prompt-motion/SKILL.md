---
name: prompt-motion
description: Library of 242 real prompts (with demo videos) that people used to make motion graphics, explainers, product videos and showreels with Claude, from prompt-motion.com. Use when the user asks to create a motion graphic or video with code (Remotion, HTML, HyperFrames, Three.js, Manim, Playwright), wants prompt ideas or inspiration, or says "prompt-motion". Searches the catalog for the closest prompts and adapts them.
---

# Prompt Motion

Catalog of community prompts from https://prompt-motion.com, stored in `data/prompts.json` (title, prompt, translation, video URL, post URL, author, tags, stack, model, effort). Prompts and videos belong to their creators: always cite the post link when you reuse one.

## Use

1. Turn the request into 2-4 keywords (subject, style, stack), for example `product ui chart` or `kinetic type music`.
2. Search. Never read `prompts.json` whole; it is large.

```bash
python3 ~/.claude/skills/prompt-motion/scripts/search.py kinetic type
python3 ~/.claude/skills/prompt-motion/scripts/search.py dashboard --stack Remotion --limit 3
python3 ~/.claude/skills/prompt-motion/scripts/search.py "shape morph" --full
```

   Output is truncated to 700 characters per prompt; add `--full` for complete text. Non-English prompts print their English translation.
3. Show the user the top matches as a short table: title, stack, video link, post link.
4. If asked to build the video, adapt the best match to the user's content: keep its structure (inputs, direction, structure, gotchas, start) and replace the subject, copy, colors and duration. Use the matching installed skill for the stack (`remotion`, `ffmpeg`, `playwright-recording`, `threejs-*`, `manimce-best-practices`).
5. Some prompts open with an `<inputs>` block telling the agent to ask the user for assets first. Keep that behavior.

5 catalog entries have no prompt (the author did not share it) and are skipped by search.

## Refresh

The site adds entries over time. To rebuild the data, run `scripts/refresh_scrape.py`, then `scripts/refresh_enrich.py`, then `scripts/refresh_fix_source.py` (post links), then `scripts/refresh_fix_refs.py` (resolves long prompts that the site sends as `$xx` references), then `scripts/refresh_build.py` from a working directory (they write `rows.json` and the csv/xlsx there), and regenerate `data/prompts.json` from the csv. The network must allow `prompt-motion.com`.
