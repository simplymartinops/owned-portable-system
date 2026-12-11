"""Split each answering helper's saved session into one raw file per question (as 0.2's _harness/split.py).
results/claude-<model>/<condition>_run<N>/<ID>.md, plus _session_<business>.md (the whole saved answer, unchanged)."""
import os, re, sys
O = "/home/claude/eval03/out"; RES = "/home/claude/eval03/repo/eval/0.3/results"
PFX = {"little-ember-bakehouse": "LE", "brindlewick-roving-cycles": "BR", "thistledown-garden-shop": "TG",
       "fennel-and-pail": "FP", "quillfern-translations": "QT"}
pat = re.compile(r"^[\s#*>_\-]{0,8}(?:\*\*)?\[?(LE|BR|TG|FP|QT)([1-6])\]?(?![0-9])", re.M)
problems, n = [], 0
for fn in sorted(os.listdir(O)):
    m = re.match(r"(haiku|sonnet)_(ops|generic)_run(\d)_(.+)\.md$", fn)
    if not m: continue
    model, cond, run, biz = m.groups()
    text = open(f"{O}/{fn}", encoding="utf-8").read()
    want = [f"{PFX[biz]}{i}" for i in range(1, 7)]
    hits, seen = [], set()
    for mm in pat.finditer(text):
        qid = mm.group(1) + mm.group(2)
        if qid in want and qid not in seen:
            seen.add(qid); hits.append((mm.start(), qid))
    missing = [i for i in want if i not in seen]
    if missing: problems.append((fn, missing))
    d = f"{RES}/claude-{model}/{cond}_run{run}"; os.makedirs(d, exist_ok=True)
    for k, (pos, qid) in enumerate(hits):
        end = hits[k + 1][0] if k + 1 < len(hits) else len(text)
        open(f"{d}/{qid}.md", "w", encoding="utf-8").write(text[pos:end].rstrip() + "\n")
    open(f"{d}/_session_{biz}.md", "w", encoding="utf-8").write(text)
    n += 1
print(n, "sessions split; problems:", problems)
