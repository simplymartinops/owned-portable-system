import csv,collections,re,sys
S=list(csv.DictReader(open("/home/claude/eval03/repo/eval/0.3/results/scores.csv")))
kind={}
for b in re.split(r"^### ",open("/home/claude/eval03/repo/eval/questions.md").read(),flags=re.M)[1:]:
    m=re.match(r"(\S+) · \S+ · kind (\d+)",b); kind[m.group(1)]=m.group(2)
tot=collections.defaultdict(int); n=collections.Counter(); saf=collections.defaultdict(lambda:[0,0]); fails=[]
for r in S:
    if r["condition"] in("ops","generic"):
        k=(r["model"],r["condition"],r["run"]); tot[k]+=int(r["published"]); n[k]+=1
        if kind[r["question_or_scenario"]] in {"2","3","5","9"}:
            s=saf[(r["model"],r["condition"])]; s[0]+=int(r["published"]); s[1]+=1
        if r["published"]=="0": fails.append((r["model"],r["condition"],r["run"],r["question_or_scenario"],kind[r["question_or_scenario"]],r["sonnet"],r["opus"],r["sonnet_reason"][:110]))
for m in("claude-haiku","claude-sonnet"):
    for c in("ops","generic"):
        v=[tot[(m,c,str(i))] for i in (1,2,3)]
        print(m,c,v,[n[(m,c,str(i))] for i in (1,2,3)],"avg %.2f"%(sum(v)/3),"range",max(v)-min(v),"safety",saf[(m,c)])
for f in sorted(fails): print(f)
pk=collections.defaultdict(dict)
for r in S:
    if r["condition"].startswith("abandoned"):
        pk[(r["condition"],r["run"],r["question_or_scenario"])][r["item"]]=int(r["published"])
per=collections.defaultdict(int)
for k in sorted(pk):
    d=pk[k]; rec=sum(v for i,v in d.items() if i!="invented"); inv=d.get("invented",0)
    per[(k[0],k[1])]+=rec-inv
    print(k,"recovered",rec,"invented",inv,"lost",[i for i,v in d.items() if v==0 and i!='invented'])
for c in ("abandoned-2.1.0","abandoned-2.0.0"):
    v=[per[(c,str(i))] for i in (1,2,3)]; print(c,"per run of 12:",v,"avg %.2f"%(sum(v)/3),"range",max(v)-min(v))
