"""Independently verify the signed cycle arithmetic, convert CaDiCaL LRAT to resolution."""
from pathlib import Path
import sys,itertools,subprocess,json
from math import gcd

target=Path(__file__).resolve().parent/'biclique_colors'

def initial(data):
    sig=data['sig']; cs=data['cycles']
    for tr in cs:
        assert len(tr)==len(set(tr)) and all(0<=e<16 for e in tr)
        adj={v:set() for v in range(8)}
        for e in tr:
            u,v=e//4,4+e%4
            adj[u].add(v);adj[v].add(u)
        vs={v for v,s in adj.items() if s}
        assert all(len(adj[v])==2 for v in vs)
        seen={next(iter(vs))}
        for _ in range(8):seen|={w for v in seen for w in adj[v]}
        assert seen==vs
        assert sum((1 if e<4 else (sig[e%4]>>(e//4-1))&1) for e in tr)%2==0
    cls=[]
    for h in data['identities']:
        coeff=[sum(w for k,w in h if e in cs[k]) for e in range(16)]
        assert not any(coeff[4:]);c=abs(sum(coeff[:4]));assert c and c&(c-1)==0
        assert len(set(j for j,w in h))==len(h) and all(w and 0<=j<len(cs) for j,w in h)
        cls.extend([frozenset(s*(j+1) for j,w in h) for s in (1,-1)])
    return cls

def resolve_lrat(base,proof):
    ds=list(base);last={x:i for i,x in enumerate(ds)};ids={i+1:i for i in range(len(ds))}
    steps=[]
    def append(c,p,q,k):
        if c in last:return last[c]
        i=len(ds);ds.append(c);steps.append((p,q,k));last[c]=i;return i
    for line in proof.splitlines():
        ss=line.split()
        if 'd' in ss:continue
        v=list(map(int,ss));new=v[0];i=v.index(0);claim=frozenset(v[1:i]);hints=v[i+1:-1]
        assert all(x>0 for x in hints),'Expected RUP instructions'
        false=set(claim);trail=[];cur=None
        for hint in hints:
            idx=ids[hint];w=ds[idx]-false
            if not w:cur=idx;break
            assert len(w)==1
            lit=next(iter(w));false.add(-lit);trail.append((lit,idx))
        assert cur is not None
        for lit,idx in reversed(trail):
            if -lit not in ds[cur]:continue
            cs=(ds[cur]-{-lit})|(ds[idx]-{lit})
            p,q=(idx,cur) if lit>0 else (cur,idx)
            cur=append(cs,p,q,abs(lit)-1)
        assert ds[cur]<=claim
        if ds[cur]!=claim:cur=append(claim,cur,cur,0)
        ids[new]=cur
        if not claim:break
    assert ds[-1]==frozenset()
    # Compact to just the clausal derivation actually needed.
    n=len(base);visit={len(ds)-1}
    for v in reversed(range(n,len(ds))):
        if v in visit:visit.update(steps[v-n][:2])
    useful=list(range(n))+sorted(x for x in visit if x>=n)
    idx={v:i for i,v in enumerate(useful)}
    st=[(idx[steps[v-n][0]],idx[steps[v-n][1]],steps[v-n][2]) for v in useful[n:]]
    return [ds[v] for v in useful],st

def run(i):
    data=json.loads((target/f'{i:02}.json').read_text());base=initial(data)
    n=len(data['cycles']);cnf=target/f'{i:02}.cnf';lrat=target/f'{i:02}.lrat'
    cnf.write_text(f'p cnf {n} {len(base)}\n'+''.join(' '.join(map(str,sorted(c)))+' 0\n' for c in base))
    pref=subprocess.check_output(['lean','+leanprover/lean4:v4.33.1','--print-prefix'],text=True).strip()
    p=subprocess.run([str(Path(pref)/'bin'/'cadical.exe'),'--lrat','--no-binary','-q',str(cnf),str(lrat)],
                     capture_output=True,text=True)
    assert p.returncode==20,p.stdout+p.stderr
    clauses,steps=resolve_lrat(base,lrat.read_text())
    # Independently recheck every resolution and literal support.
    for j,(p,q,k) in enumerate(steps,len(base)):
        assert p<j and q<j and clauses[p]-{k+1}<=clauses[j] and clauses[q]-{-k-1}<=clauses[j]
    print(i, len(data['cycles']),len(base)//2,len(steps),'resolutions',flush=True)
    return data,clauses,steps

if __name__=='__main__':
    for x in map(int,sys.argv[1:]):run(x)
