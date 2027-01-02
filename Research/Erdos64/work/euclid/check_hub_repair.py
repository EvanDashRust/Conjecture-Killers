"""Full three-state comparison on small physical controls and exact interval checks."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import networkx as nx

from hub_repair import Hub,power
from probe_hub import fixture,search
from saturated_repairs import check_arm,core,menu,model,power_in,realize

out=Counter()


def sets(items):
    items=sorted(items)
    for j in range(len(items)+1):
        for s in combinations(items,j):
            yield set(s)


def literal(h,f,s):
    # Reconstruct by actual deletions and contractions in the old graph,
    # independently of the degree formulas or core graph builder.
    g=h.old.copy()
    for v in f|s:
        g.remove_nodes_from(set(h.bodies[v])-{-1,v})
    for v in f:
        nx.contracted_nodes(g,-1,v,self_loops=False,copy=False)
    g.add_edges_from((-1,v) for v in s)
    if not all(g.degree(v)>=h.need[v] for v in g):
        return False
    out["degree_pass"]+=1
    assert not nx.number_of_selfloops(g)
    return not any(power(len(p)) for p in nx.simple_cycles(g))


def verify(h):
    k=0
    for f in sets(h.gates):
        rules=h.rules(f)
        winners=[]
        for s in sets(h.gates-f):
            good=literal(h,f,s)
            assert good==rules.permits(s),(f,s,rules)
            if good:
                winners.append(s)
            k+=1
        for seed in [set()]+[{v} for v in sorted(h.gates-f)]:
            ok=[s for s in winners if seed<=s]
            ans=rules.close(seed)
            assert ans["safe"]==bool(ok)
            if ok:
                assert set(ans["shortcuts"])==set.intersection(*ok)
            out["closures"]+=1
    assert k==3**len(h.gates)
    out["literal"]+=k
    out["fixtures"]+=1


for name in ["hub_blocked","hub_escape"]:
    hub=Hub(json.loads(Path(name+".json").read_text()),True)
    verify(hub)
    cert=list(hub.search())
    if name=="hub_blocked":
        assert not any(row["safe"] for row in cert)
        assert len(cert)==2**7-1+7
        saved=json.loads(Path("hub_blocked_proof.json").read_text())
        assert json.loads(json.dumps(cert))==saved
        assert search(9,6,18,3)==([7,14,12,5,1,12,18,3],3)
    else:
        assert cert[-1]["safe"] and cert[-1]["folded"]==[1,2,3]
        assert not any(q["safe"] for q in cert if not q["folded"])

# Inward degree two at one port and near-site identifications. Choose
# synthetic examples satisfying the old dyadic exclusions.
for i in range(1,5):
    f=fixture(5,[8]*4)
    arm=f["arms"][i-1]
    arm["edges"].extend([[0,9],[9,2]])
    arm["n"]+=1
    verify(Hub(f,True))

# Literal unit expansion with four rail positions, private triangle tips,
# and two distinct ways to attain 32. All old internal cycles must be safe.
records=[(16,18),(32,32),(32,32),(64,72)]
arm=realize(records)
assert max(dict(arm.degree()).values())==3
paths=list(nx.all_simple_paths(arm,0,1))
assert {len(p)-1 for p in paths}==set().union(*(set(range(a,b+1)) for a,b in records))
assert set().union(*map(set,paths))==set(arm)
for case in nx.simple_cycles(arm):
    assert not power(len(case))
    out["internal_cycles"]+=1
out["literal_arm_paths"]+=len(paths)


def test_model(t,cap,M):
    rows=model(t,cap,M,ratio=10**40)
    for i,r in rows.items():
        check_arm(r)
        assert r["final"][1]>10**40*min(a for a,b in menu(r))
        for d in range(-4,cap+1):
            assert any(power_in(d+a,d+b) for a,b in menu(r))
            out["unary"]+=1
    # Enumerate the intervals of effective core prices at which each
    # pair of actual price intervals can close, at all relevant powers.
    for i,j in combinations(rows,2):
        bad=set()
        for a,b in menu(rows[i]):
            for c,d in menu(rows[j]):
                out["interval_pairs"]+=1
                first=1<<((a+c-5).bit_length())
                while first<=b+d+cap:
                    lo=max(-4,first-b-d)
                    hi=min(cap,first-a-c)
                    bad.update(range(lo,hi+1))
                    first*=2
        assert bad==set(range(-4,cap+1))-M[i,j]
        out["exact_pairs"]+=1


for n in (5,6,7,9,12):
    test_model(n-1,n+4,core(n))

# Repeat with real noncycle cores, retaining all their simple lengths.
for g in nx.graph_atlas_g():
    if len(g)!=5 or not nx.is_connected(g) or any(power(len(p)) for p in nx.simple_cycles(g)):
        continue
    M={(i+1,j+1):{len(p)-1 for p in nx.all_simple_paths(g,i,j)}
       for i,j in combinations(sorted(g),2)}
    test_model(5,10,M)
print(dict(sorted(out.items())))
