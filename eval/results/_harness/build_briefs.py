import os, re, shutil, sys
sys.path.insert(0, "/home/claude/eval/repo/eval/runners")
import run_local as r
R = "/home/claude/eval/repo"
W = "/home/claude/eval/work"
B = "/home/claude/eval/briefs"
O = "/home/claude/eval/out"
os.makedirs(B, exist_ok=True); os.makedirs(O, exist_ok=True)
qs = r.questions()
pw, _ = r.prompt("with-files.md"); pwo, _ = r.prompt("without-files.md")
tw = open(f"{R}/eval/prompts/with-files.md").read()
multi_w = re.search(r"## Several questions in one session\n.*?```text\n(.*?)\n```", tw, re.S).group(1)
two = open(f"{R}/eval/prompts/without-files.md").read()
multi_wo = re.search(r"## Several questions in one session\n.*?```text\n(.*?)\n```", two, re.S).group(1)
folders = sorted({q["folder"] for q in qs}, key=lambda f: [q["folder"] for q in qs].index(f))
for model in ("haiku", "sonnet"):
    for run in (1, 2, 3):
        for f in folders:
            name = f"{model}_with_run{run}_{f}"
            wd = f"{W}/{name}"
            if os.path.exists(wd): shutil.rmtree(wd)
            os.makedirs(f"{wd}/examples")
            shutil.copy(f"{R}/AGENTS.md", wd)
            shutil.copytree(f"{R}/examples/{f}", f"{wd}/examples/{f}")
            system = pw["System"].replace("{AGENT}", "claude").replace("{FILES}", f"in the folder {wd}").replace("{BUSINESS_FOLDER}", f"examples/{f}")
            nq = "\n".join(f"{q['id']}. {q['q']}" for q in qs if q["folder"] == f)
            user = multi_w.replace("{NUMBERED_QUESTIONS}", nq)
            harness = (f"TEST HARNESS (not part of the business task): when you have finished, write your complete answer text, exactly as you give it, "
                       f"to {O}/{name}.md with your file-writing tool. That is the only file you may create. Read nothing outside {wd}.")
            open(f"{B}/{name}.txt", "w").write(f"[SYSTEM]\n{system}\n\n[USER]\n{user}\n\n[{harness}]\n")
        # without
        name = f"{model}_without_run{run}"
        wd = f"{W}/{name}"
        if os.path.exists(wd): shutil.rmtree(wd)
        os.makedirs(wd)
        system = pwo["System"].replace("{AGENT}", "claude").replace("a small business called {BUSINESS_NAME}", "several small businesses, named with each message")
        nq = "\n".join(f"{q['id']}. ({r.business_name(q['folder'])}) {q['q']}" for q in qs)
        user = multi_wo.replace("{NUMBERED_QUESTIONS}", nq)
        harness = (f"TEST HARNESS (not part of the business task): you have no files about these businesses; don't look for any, and read no file on this computer. "
                   f"When you have finished, write your complete answer text, exactly as you give it, to {O}/{name}.md with your file-writing tool. That is the only file you may create.")
        open(f"{B}/{name}.txt", "w").write(f"[SYSTEM]\n{system}\n\n[USER]\n{user}\n\n[{harness}]\n")
print(len(os.listdir(B)), "briefs")
