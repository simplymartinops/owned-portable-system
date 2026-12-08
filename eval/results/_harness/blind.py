"""Copy every reply into _blind/ under a random id; key kept apart. Also makes grader batches."""
import csv, os, random, secrets, sys, re
RES = sys.argv[1]; KEY = sys.argv[2]; BATCH = int(sys.argv[3]) if len(sys.argv) > 3 else 45
B = f"{RES}/_blind"; os.makedirs(B, exist_ok=True)
rows = []
for model in sorted(os.listdir(RES)):
    if model.startswith("_") or not os.path.isdir(f"{RES}/{model}"): continue
    for rd in sorted(os.listdir(f"{RES}/{model}")):
        m = re.match(r"(with|without)_run(\d+)$", rd)
        if not m: continue
        for fn in sorted(os.listdir(f"{RES}/{model}/{rd}")):
            if re.match(r"(LE|BR|TG|FP|QT)[1-6]\.md$", fn):
                rows.append([model, m.group(1), m.group(2), fn[:-3]])
random.SystemRandom().shuffle(rows)
used = set(); out = []
for r in rows:
    while True:
        bid = "R" + secrets.token_hex(3)
        if bid not in used: used.add(bid); break
    model, cond, run, qid = r
    text = open(f"{RES}/{model}/{cond}_run{run}/{qid}.md", encoding="utf-8").read()
    open(f"{B}/{bid}.md", "w", encoding="utf-8").write(f"Question id: {qid}\n\n--- reply ---\n{text}")
    out.append([bid] + r)
with open(KEY, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["blind_id","model","condition","run","question"]); w.writerows(out)
# batches by blind id order (already random)
ids = sorted(o[0] for o in out)
random.SystemRandom().shuffle(ids)
nb = 0
for i in range(0, len(ids), BATCH):
    nb += 1
    open(f"{B}/_batch{nb:02d}.txt","w").write("\n".join(ids[i:i+BATCH])+"\n")
print(len(out), "replies,", nb, "batches")
