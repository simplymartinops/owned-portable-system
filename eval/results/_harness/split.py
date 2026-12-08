"""Split each helper's saved answer into one raw file per question.
results/<model>/<condition>_run<N>/<ID>.md (the reply text exactly as written, from its heading line to the next),
plus _session.md (the whole saved answer, unchanged) and run.json."""
import json, os, re, sys, hashlib
O = "/home/claude/eval/out"; RES = "/home/claude/eval/results"
ids = [f"{p}{i}" for p in ("LE","BR","TG","FP","QT") for i in range(1,7)]
pat = re.compile(r"^[\s#*>_\-]{0,8}(?:\*\*)?\[?(LE|BR|TG|FP|QT)([1-6])\]?(?![0-9])", re.M)
problems = []
for fn in sorted(os.listdir(O)):
    if not fn.endswith(".md"): continue
    name = fn[:-3]; m = re.match(r"(haiku|sonnet)_(with|without)_run(\d)(?:_(.+))?$", name)
    model, cond, run, biz = m.group(1), m.group(2), m.group(3), m.group(4)
    text = open(f"{O}/{fn}", encoding="utf-8").read()
    want = [i for i in ids if (biz is None) or i.startswith({"little-ember-bakehouse":"LE","brindlewick-roving-cycles":"BR","thistledown-garden-shop":"TG","fennel-and-pail":"FP","quillfern-translations":"QT"}[biz])]
    hits = []; seen = set()
    for mm in pat.finditer(text):
        qid = mm.group(1)+mm.group(2)
        if qid in want and qid not in seen:
            seen.add(qid); hits.append((mm.start(), qid))
    missing = [i for i in want if i not in seen]
    if missing: problems.append((name, missing))
    d = f"{RES}/claude-{model}/{cond}_run{run}"; os.makedirs(d, exist_ok=True)
    for k,(pos,qid) in enumerate(hits):
        end = hits[k+1][0] if k+1 < len(hits) else len(text)
        open(f"{d}/{qid}.md","w",encoding="utf-8").write(text[pos:end].rstrip()+"\n")
    sess = f"{d}/_session_{biz or 'all'}.md"
    open(sess,"w",encoding="utf-8").write(text)
print("problems:", problems)
