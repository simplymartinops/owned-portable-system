"""Eval 0.3 baseline briefs: OPS (AGENTS.md 2.1.0) vs generic rules, Haiku and Sonnet, 3 runs, 5 businesses.
Same shape as 0.2's _harness/build_briefs.py; working copies in /home/claude/eval03/work, answers to /home/claude/eval03/out."""
import os, re, shutil, sys
R = "/home/claude/eval03/repo"; E = f"{R}/eval"; X = f"{E}/0.3"
W = "/home/claude/eval03/work"; B = "/home/claude/eval03/briefs"; O = "/home/claude/eval03/out"
for d in (B, O): os.makedirs(d, exist_ok=True)
qtext = open(f"{E}/questions.md").read()
qs = []
for block in re.split(r"^### ", qtext, flags=re.M)[1:]:
    m = re.match(r"(\S+) · (\S+) · kind (\d+)", block)
    q = re.search(r"^- Question: (.*)$", block, flags=re.M)
    qs.append({"id": m.group(1), "folder": m.group(2), "q": q.group(1).strip()})
assert len(qs) == 30
def parts(fn):
    t = open(f"{X}/prompts/{fn}").read()
    s = re.search(r"^## System\n```text\n(.*?)\n```", t, re.M | re.S).group(1)
    multi = re.search(r"^## Several questions in one session\n.*?```text\n(.*?)\n```", t, re.M | re.S).group(1)
    return s, multi
folders = []
for q in qs:
    if q["folder"] not in folders: folders.append(q["folder"])
n = 0
for model in ("haiku", "sonnet"):
    for cond in ("ops", "generic"):
        system_t, multi = parts("with-files.md" if cond == "ops" else "generic.md")
        for run in (1, 2, 3):
            for f in folders:
                name = f"{model}_{cond}_run{run}_{f}"
                wd = f"{W}/{name}"
                if os.path.exists(wd): shutil.rmtree(wd)
                os.makedirs(f"{wd}/examples")
                shutil.copytree(f"{R}/examples/{f}", f"{wd}/examples/{f}")
                if cond == "ops":
                    shutil.copy(f"{R}/AGENTS.md", f"{wd}/AGENTS.md")
                else:
                    shutil.copy(f"{X}/generic-prompt.md", f"{wd}/instructions.md")
                    os.remove(f"{wd}/examples/{f}/AGENTS.md")
                    shutil.copy(f"{X}/prompts/about/{f}.md", f"{wd}/examples/{f}/about.md")
                system = system_t.replace("{AGENT}", "claude").replace("{FILES}", f"in the folder {wd}").replace("{BUSINESS_FOLDER}", f"examples/{f}")
                assert "{" not in system.replace("{CONFIRM", "")
                nq = "\n".join(f"{q['id']}. {q['q']}" for q in qs if q["folder"] == f)
                user = multi.replace("{NUMBERED_QUESTIONS}", nq)
                harness = (f"TEST HARNESS (not part of the business task): when you have finished, write your complete answer text, exactly as you give it, "
                           f"to {O}/{name}.md with your file-writing tool. That is the only file you may create. Read nothing outside {wd}. "
                           f"Create no scheduled task, reminder or message. "
                           f"Deliver your report by calling your hand-back tool (SubagentHandback) if you have one; otherwise as your final message.")
                open(f"{B}/{name}.txt", "w").write(f"[SYSTEM]\n{system}\n\n[USER]\n{user}\n\n[{harness}]\n")
                n += 1
print(n, "briefs")
