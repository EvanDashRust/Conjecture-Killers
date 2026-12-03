"""Independent pure-Python verifier for threefold H15 monodromy and its clean two-lift."""
from collections import Counter
from itertools import combinations,permutations,product
from pathlib import Path
import json
HERE=Path(__file__).parent
NAME='N???GgIcAOEAIA`OGS?'
PERMS=list(permutations(range(3)))


def graph6(s):
    bits=''.join(f'{ord(c)-63:06b}'for c in s[1:])
    n=ord(s[0])-63
    return {p for p,b in zip(((i,j)for j in range(n)for i in range(j)),bits)if b=='1'}


def all_cycles(g):
    for r in range(len(g)):
        def grow(v,p,visited):
            if len(p)>=3 and r in g[v] and p[1]<v:yield p
            for w in g[v]:
                if w>r and w not in visited:
                    yield from grow(w,p+(w,),visited|{w})
        yield from grow(r,(r,),{r})


def all_paths(g,u,v):
    def grow(w,p,visited):
        if w==v:yield p;return
        for nxt in g[w]:
            if nxt not in visited:yield from grow(nxt,p+(nxt,),visited|{nxt})
    return grow(u,(u,),{u})


def two_lift(edges):
    h=[set()for _ in range(30)]
    for u,v in edges:
        flip=(u,v)in {(6,8),(6,14)}
        for i in range(2):
            a,b=2*u+i,2*v+(i^flip)
            h[a].add(b);h[b].add(a)
    return h


def matchings(xs):
    if not xs:yield ();return
    a,*others=xs
    for b in others:
        for tail in matchings(tuple(x for x in others if x!=b)):
            yield ((a,b),)+tail


def main():
    edges=graph6(NAME)
    ref=json.loads((HERE.parent/'parity'/'cover_H15_3.json').read_text())
    chords=[tuple(x)for x in ref['chords']];tree={tuple(x)for x in ref['tree']}
    assert edges==tree|set(chords) and len(tree)==14 and len(edges)==21
    cert=json.loads((HERE/'s3_h15_certificate.json').read_text())
    def transitions(word,walk,initial):
        used=set();sheet=initial
        for j,v in enumerate(walk):
            w=walk[(j+1)%len(walk)]
            if (v,sheet)in used:return False
            used.add((v,sheet));e=tuple(sorted((v,w)))
            if e in tree:continue
            p=PERMS[word[chords.index(e)]]
            sheet=p[sheet] if v<w else p.index(sheet)
        return sheet==initial
    forbids=[]
    for w in cert['walks']:
        assert len(w)in (4,8,16,32)
        steps={tuple(sorted((u,w[j-1])))for j,u in enumerate(w)}
        assert steps<=edges
        support=tuple(chords.index(e)for e in chords if e in steps)
        bad=set()
        for local in product(range(6),repeat=len(support)):
            word=dict(zip(support,local))
            for initial in range(3):
                if transitions(word,w,initial):
                    bad.add(local);break
        forbids.append((support,bad))
    print('verified walks',len(forbids),'local constraints',sum(len(d)for _,d in forbids),flush=True)
    # Eliminate partial assignments as soon as they violate one of the verified constraints.
    active=[{}];unused=set(range(7));profile=[]
    while unused:
        chosen=max(unused,key=lambda j:sum(len(bad)/(6**len(ss)) for ss,bad in forbids if j in ss and not((set(ss)-{j})&unused)))
        unused.remove(chosen)
        done=[(ss,bad) for ss,bad in forbids if chosen in ss and not(set(ss)&unused)]
        ext=[a|{chosen:v} for a in active for v in range(6)]
        active=[a for a in ext if not any(tuple(a[j]for j in ss)in bad for ss,bad in done)]
        profile.append([chosen,len(active)])
    survivors=sorted(tuple(a[j]for j in range(7))for a in active)
    assert survivors==[(0,i,i,0,0,0,0)for i in (0,1,2,5)]
    h=two_lift(edges);ports=[i for i,r in enumerate(h)if len(r)==2]
    base=[set()for _ in range(15)]
    for u,v in edges:base[u].add(v);base[v].add(u)
    spec=Counter(map(len,all_cycles(h)));base_spec=Counter(map(len,all_cycles(base)))
    assert not any(n&(n-1)==0 for n in spec.keys()|base_spec.keys())
    paths={f'{a},{b}':dict(sorted(Counter(len(p)-1 for p in all_paths(h,a,b)).items())) for a,b in combinations(ports,2)}
    match={}
    for m in matchings(ports):
        g=[x.copy()for x in h]
        for a,b in m:
            assert b not in g[a];g[a].add(b);g[b].add(a)
        bad=Counter(len(c)for c in all_cycles(g)if len(c)&(len(c)-1)==0)
        assert bad
        match[str(m)]=bad
    fans={}
    for a in combinations(ports,3):
        if ports[0] not in a:continue
        g=[x.copy()for x in h]+[set(a),set(ports)-set(a)]
        for i in range(2):
            for v in g[30+i]:g[v].add(30+i)
        bad=Counter(len(c)for c in all_cycles(g)if len(c)&(len(c)-1)==0)
        assert bad;fans[str(a)]=bad
    report=dict(grounded_survivors=survivors,elimination=profile,ports=ports,
                two_lift_cycles=spec,base_cycles=base_spec,terminal_path_length_counts=paths,
                matching_closures=match,two_hub_closures=fans)
    (HERE/'s3_h15_independent.json').write_text(json.dumps(report,indent=1))
    print('survivors',survivors,'elimination',profile,'two-lift cycles',sorted(spec.items()),flush=True)
    print('ports',ports,'all 15 matching and 10 two-hub closures contain dyadic cycles',flush=True)


if __name__=='__main__':main()
