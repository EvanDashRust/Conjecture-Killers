from pathlib import Path
from fractions import Fraction
from math import lcm,gcd
from functools import reduce
from itertools import combinations
import runpy,random,sys,json

core=runpy.run_path(str(Path(__file__).with_name('2026-11-28_biclique_color_cert.py')))
Solver=core['Solver'];orig=core['m0']

def compatible_witnesses(rows,chosen,rng):
    chosen=list(chosen);rng.shuffle(chosen)
    basis={};out=[]
    for i in chosen:
        a,k,_=rows[i];vec=[Fraction((a>>(2*j))&1) for j in range(12)]+[Fraction(k)]
        cert={i:Fraction(1)}
        for j in range(12):
            if not vec[j]:continue
            if j not in basis:
                value=vec[j];basis[j]=([x/value for x in vec],{h:w/value for h,w in cert.items()});break
            b,c=basis[j];perm=vec[j]
            vec=[x-perm*y for x,y in zip(vec,b)]
            for h,v in c.items(): cert[h]=cert.get(h,0)-perm*v
        else:
            if not vec[-1]:continue
            den=lcm(*(v.denominator for v in cert.values()))
            iv={h:int(v*den) for h,v in cert.items() if v}
            g=reduce(gcd,[abs(v) for v in iv.values()]);iv={h:v//g for h,v in iv.items()}
            const=abs(sum(v*rows[h][1] for h,v in iv.items()))
            if not const or const&(const-1):continue
            out.append(iv)
    return out

def find_core(rows,certs):
    # Minimize by orbit of the two symmetric color clauses.
    n=len(rows);initial=[];all_assume=[]
    for i,comb in enumerate(certs):
        vs=[j+1 for j in comb];sel=n+i+1;all_assume.append(sel)
        initial.extend([[-sel]+vs,[-sel]+[-v for v in vs]])
    with Solver(name='cadical195',bootstrap_with=initial) as s:
        assert not s.solve(assumptions=all_assume)
        ls=list(s.get_core())
        for x in ls[:min(24,len(ls))]:
            tmp=[y for y in ls if y!=x]
            if not s.solve(assumptions=tmp):ls=list(s.get_core())
    return [certs[x-n-1] for x in ls]

def solve_case(i,sig):
    rng=random.Random(i)
    rows,obs=core['identities'](sig); certs=[]
    for h,(a,b) in obs.items():
        certs.append({v:int(v in a)-int(v in b) for v in h})
    with Solver(name='cadical195') as s:
        def add(c):
            vs=[j+1 for j in c]
            s.add_clause(vs);s.add_clause([-j for j in vs])
        for c in certs:add(c)
        rounds=0
        while s.solve():
            vals={x-1 for x in s.get_model() if x>0}
            ws=[]
            for group in (vals,set(range(len(rows)))-vals):
                ws.extend(compatible_witnesses(rows,group,rng))
            if not ws:
                print('nonbinary const or consistent',i,rounds,flush=True);return
            ws.sort(key=len)
            for w in ws[:16]:add(w);certs.append(w)
            rounds+=1
            if rounds%100==0:print('rounds',i,rounds,flush=True)
    print('UNSAT',i,'rounds',rounds,'shrinking',flush=True)
    if not (i==12 or len(certs)>15000):
        certs=find_core(rows,certs)
    print('compact',i,len(certs),max(map(len,certs)),flush=True)
    dest=Path(__file__).with_name('biclique_colors');dest.mkdir(exist_ok=True)
    ids=sorted({j for cc in certs for j in cc})
    ex=dict(sig=sig,cycles=[[r*4+c for r,c in rows[j][2]] for j in ids],
            identities=[[[ids.index(j),v] for j,v in cc.items()] for cc in certs])
    (dest/f'{i:02}.json').write_text(json.dumps(ex,separators=(',',':')))

if __name__=='__main__':
    cases=orig['signatures'](4)
    for which in map(int,sys.argv[1:]):solve_case(which,cases[which])
