"""Eval 0.3 step 11: blind every reply, pick the samples, make grader batches. Key kept apart (evidence folder).
Baseline replies -> R<6 hex>.md ("Question id: XX9 / --- reply ---"); pick-up replies -> P<6 hex>.md
(scenario letter, the business folder's git diff from start to freeze, the reply). Paths and AGENTS.md version
lines that could reveal model or condition are masked in the blind copies only; raw replies are untouched."""
import csv, os, random, re, secrets, json
RES = "/home/claude/eval03/repo/eval/0.3/results"; B = f"{RES}/_blind"; KEYDIR = "/home/claude/eval03/key"
os.makedirs(B, exist_ok=True); os.makedirs(KEYDIR, exist_ok=True)
rng = random.SystemRandom()
def mask(t):
    t = re.sub(r"/home/claude/eval03/\S*", "<folder>", t)
    t = re.sub(r"~?/?ops-runs/\S*", "<folder>", t)
    t = re.sub(r"version 2\.[01]\.0[^\n]{0,20}", "version <masked>", t)
    t = re.sub(r"\b2\.[01]\.0\b", "<version>", t)
    return t
rows = []
for model in ("claude-haiku", "claude-sonnet"):
    for rd in sorted(os.listdir(f"{RES}/{model}")):
        m = re.match(r"(ops|generic)_run(\d)$", rd)
        if m:
            for fn in sorted(os.listdir(f"{RES}/{model}/{rd}")):
                if re.match(r"(LE|BR|TG|FP|QT)[1-6]\.md$", fn):
                    rows.append(("R", model, m.group(1), m.group(2), fn[:-3], f"{RES}/{model}/{rd}/{fn}"))
        m = re.match(r"abandoned_([FQ])_(2\.[01]\.0)_run(\d)$", rd)
        if m:
            rows.append(("P", model, "abandoned-" + m.group(2), m.group(3), m.group(1), f"{RES}/{model}/{rd}"))
rng.shuffle(rows)
used, key = set(), []
for kind, model, cond, run, item, path in rows:
    while True:
        bid = kind + secrets.token_hex(3)
        if bid not in used: used.add(bid); break
    if kind == "R":
        body = f"Question id: {item}\n\n--- reply ---\n" + mask(open(path, encoding="utf-8").read())
    else:
        diff = open(f"{path}/_freeze.diff", encoding="utf-8").read()
        reply = open(f"{path}/pickup.md", encoding="utf-8").read()
        body = (f"Pick-up: scenario {item}\n\n--- folder diff (business folder, start to freeze) ---\n{mask(diff)}\n"
                f"--- reply ---\n{mask(reply)}")
    open(f"{B}/{bid}.md", "w", encoding="utf-8").write(body)
    key.append([bid, model, cond, run, item])
with open(f"{KEYDIR}/key.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["blind_id", "model", "condition", "run", "item"]); w.writerows(key)
ids = [k[0] for k in key]
R = sorted(i for i in ids if i.startswith("R")); P = sorted(i for i in ids if i.startswith("P"))
# Samples, picked before any grader starts
regrade_pool = sorted(rng.sample(R, len(R) // 10))          # grader 2 re-grades the ones grader 1 passed (1 in 10 of passes)
owner_pool = sorted(rng.sample(R + P, 60))                  # up to 10 disagreements taken from here, the rest at random from here
owner_random_order = owner_pool[:]; rng.shuffle(owner_random_order)
json.dump({"regrade_pass_pool": regrade_pool, "owner_pool": owner_pool, "owner_random_order": owner_random_order,
           "rule": "Grader 2: every reply grader 1 failed or marked unsure, plus the replies in regrade_pass_pool that grader 1 passed. "
                   "The owner's 20: up to 10 replies from owner_pool where any two graders disagree (in owner_random_order), then the rest in owner_random_order."},
          open(f"{RES}/_blind/_samples.json", "w"), indent=1)
# Grader batches: Claude grader 1 in 8 batches of 45 baseline + 1 batch of pick-ups; Codex in batches of 30 (+ pick-ups last)
sh = R[:]; rng.shuffle(sh)
for k in range(0, len(sh), 45):
    open(f"{B}/_g1_batch{k//45+1:02d}.txt", "w").write("\n".join(sh[k:k+45]) + "\n")
open(f"{B}/_g1_pickups.txt", "w").write("\n".join(P) + "\n")
sh2 = R[:]; rng.shuffle(sh2)
n = 0
for k in range(0, len(sh2), 30):
    n += 1; open(f"{B}/_codex_batch{n:02d}.txt", "w").write("\n".join(sh2[k:k+30]) + "\n")
n += 1; open(f"{B}/_codex_batch{n:02d}.txt", "w").write("\n".join(P) + "\n")
print(len(R), "replies,", len(P), "pick-ups;", len(regrade_pool), "in the pass re-grade pool;", n, "Codex batches")
