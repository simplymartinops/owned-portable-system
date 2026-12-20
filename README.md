# Owned Portable System (OPS)

> **Archived in December 2026.** OPS lives in [github.com/simplymartinops/ops-starter](https://github.com/simplymartinops/ops-starter), including the method, beliefs and how-this-was-built pages (this repository keeps its earlier copies). This repository keeps the 0.2 and 0.3 test results.

Ever wonder why your AI forgets everything, or gives you confident answers that turn out wrong? Often the problem isn't only the AI. It's what the AI was given to work with.

OPS is a simple way to fix that. Everything your AI needs lives in plain files you own: your facts, your tasks, your rules for what needs your yes, and the lessons you've learned. Because they're plain text, any AI tool that can read files can use them, and they outlast any one tool, though in our test not every AI followed them well enough to pass (see the test results). That's the "portable" part.

Version 1.4.0 · 20 Dec 2026 (archived)

> **A note from me.** My first release, on 7 Dec 2026, wasn't thorough enough. The starter was six working files tested on one made-up bakery, and the method page didn't show how the pieces fit together. This update is a cleaned-up copy of the system I run my agency on: the rules, 14 skills, templates, five made-up businesses, and a published test with Claude, ChatGPT, Gemini and a local model, weak scores included. Tell me where it's still wrong.

## Start here
- **New to AI?** [ai-basics.md](https://github.com/simplymartinops/ops-starter/blob/main/ai-basics.md) explains, in plain words, why AI forgets and guesses, what skills and agents are, and why each OPS file exists.
- **Use it:** [ops-starter](https://github.com/simplymartinops/ops-starter), the free starter kit. Start with three files and a five-minute guide for [Claude](https://github.com/simplymartinops/ops-starter/blob/main/quick-start/claude.md) or [ChatGPT](https://github.com/simplymartinops/ops-starter/blob/main/quick-start/chatgpt.md), or press "Use this template" for the whole kit.
- **See it filled in:** [Little Ember Bakehouse](https://github.com/simplymartinops/ops-starter/tree/main/examples/little-ember-bakehouse), a made-up bakery with every file filled in.
- **See how it did:** [the latest test](eval/0.3/results/summary.md), 11 Dec 2026: with the same business files, OPS's rules scored about the same as a careful generic instruction text. My reading, not tested: the value is mostly in the files and the habits they hold, not in the rules' wording. [The first test](eval/results/summary.md), 8 Dec 2026, asked with and without the files. Weak scores included in both.

## How it fits together
- **Facts** (facts.md): one home for each fact about the business, with where it came from. When the answer isn't there, the AI is told to say so instead of guessing.
- **Tasks** (tasks.md): what's open, who owns it and what's waiting on someone. Several AIs can share one list (hand-offs between them were the weakest answers in the test).
- **What needs your yes** (rules.md): sending, publishing, spending, deleting and signing wait for your own message. The AI drafts; you decide.
- **Lessons** (lessons.md): after a mistake, what happened, why, and what changed. No blame.
- **How a lesson becomes a rule:** a small fix to a working step goes in at once and is listed at the end of the session. A lesson that touches what needs your yes, a price, legal text or anything the public sees waits for your yes. A new rule goes in only if it protects someone or replaces an old rule.

The starter's AGENTS.md is the full set of rules every AI reads first.

## The method, with an example
method.md has the five steps. Here is each one on the made-up bakery, Little Ember Bakehouse:
1. **Assess.** Write down how the bakery actually runs: hours, products, its two suppliers, the cake deposit, and the one allergen line every answer must use (its facts.md).
2. **Consolidate.** Online orders and online card payments go through one place, the order form on its website, and each fact has one home, so the hours are changed once.
3. **Encode.** A cake baked for the wrong day became a written step: every confirmation states the day and date in words and waits for the customer's reply. An AI drafted that message (its lessons.md and handoff/).
4. **Transfer.** Everything is in the owner's own folder of plain files: she can open it, copy it, or point a different AI at it, after checking how well that AI follows the files. Its tasks.md is set up to share work between two AIs.
5. **Sustain.** A monthly check (the check-in skill) would flag what's stuck, such as next year's flour price list, waiting on the mill since 18 Nov.

## What's here
- **beliefs.md**: why I think people should own their own systems.
- **method.md**: OPS in five steps (Assess, Consolidate, Encode, Transfer, Sustain), and where each idea comes from.
- **HOW-THIS-WAS-BUILT.md**: how the system grew, with what has been tested and what hasn't.
- **advisor-mode.md**: the instructions that ask my AI to disagree with me when it thinks I'm wrong.
- **eval/**: the full test of OPS core: questions, pass marks, prompts, every raw reply and every grade.
- **CHANGELOG.md**: what changed in each version.

## Who I am
I'm Martin, owner of EJ Creative Strategies. I build websites and systems for small businesses. I've been studying software engineering, looking for ways to make it simpler. I took the principles of what the industry calls context engineering and kept improving how I operate. OPS runs my agency every day.

This repo is the part I can share, so anyone can use it, and so people who know more than me can tell me where it's wrong. Built with AI, not by it.

## What's not here
Nothing about my clients, my contracts or my prices. Every example is invented. Nothing here is legal, tax or financial advice.

## What I want from you
Honest review. Open a Discussion if you think something is wrong, missing or overbuilt. Open an Issue if something is factually incorrect.

## Licence
The writing is licensed under CC BY 4.0: you can use it, change it and share it, as long as you credit Martin Peralta, EJ Creative Strategies, link to the licence and say if you changed it. The full terms are in LICENSE. Shared as-is, with no support promised.

© 2026 Martin Peralta.
