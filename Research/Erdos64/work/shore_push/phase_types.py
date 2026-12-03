"""Exact integral slot constraints for a cyclic grading of the reciprocal four-arc projection."""
from collections import Counter,defaultdict
from itertools import product
from pathlib import Path
import argparse,json,random,sys
from mutual_realize import vertices,rank
from reciprocal_girth import LINE

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'structural'/'deps'))
import z3


def role(t):
    p,ns=t
    if p in (1,2):return 'a'
    if p!=3 and sum(q in (1,2) for q in ns)==1:return 'e'
    return 'z'


def allowed(a,i,b,j,p):
    r,s=role(a),role(b)
    if 'z' in (r,s):return True
    return i==(j+1)%p if (r,s)==('e','e') else i==j


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--period',type=int,default=2);ap.add_argument('--copies',type=int,default=2)
    ap.add_argument('--tries',type=int,default=300);ap.add_argument('--seed',type=int,default=64131)
    args=ap.parse_args();p=args.period
    orig=json.loads((HERE/'mutual_types.json').read_text())['tables']
    ext=[(q,t) for q in (1,2,4,5,6,7) for t in LINE]*args.copies
    verts=[vertices(orig[c])+ext for c in 'XY'];m=len(verts[0])
    model=z3.Solver();model.set('timeout',45000)
    quantities=[];types=[]
    for k,side in enumerate(verts):
        nums={};ty=sorted(set(side))
        for l,t in enumerate(ty):
            total=side.count(t)
            for h in range(p) if role(t)!='z' else [-1]:
                ns=z3.Int(f'n{k}_{l}_{h}')
                nums[t,h]=ns;model.add(ns>=0)
            model.add(z3.Sum([v for (u,h),v in nums.items() if u==t])==total)
        for h in range(p):
            model.add(z3.Sum([v for (t,f),v in nums.items() if role(t)=='a' and f==h])>=2)
        quantities.append(nums);types.append(ty)
    links=[];terms=defaultdict(list)
    for ia,((a,i),va) in enumerate(quantities[0].items()):
        for ib,((b,j),vb) in enumerate(quantities[1].items()):
            if b[0] not in a[1] or a[0] not in b[1] or not allowed(a,i,b,j,p):continue
            x=z3.Int(f'e{ia}_{ib}')
            model.add(x>=0)
            links.append(((a,i),(b,j),x))
            terms[0,a,i,b[0]].append(x);terms[1,b,j,a[0]].append(x)
    for k,nums in enumerate(quantities):
        for (t,h),v in nums.items():
            for q in t[1]:model.add(z3.Sum(terms[k,t,h,q])==v)
    status=model.check();print('phase',p,'m',m,'integral counts',status,flush=True)
    if status!=z3.sat:return
    sol=model.model()
    value=lambda x:sol.eval(x,model_completion=True).as_long()
    rng=random.Random(args.seed)
    phases=[]
    for k,side in enumerate(verts):
        ph=[None]*m
        for t in types[k]:
            runs=[h for (u,h),v in quantities[k].items() if u==t for _ in range(value(v))]
            for idx,h in zip([l for l,c in enumerate(side) if c==t],runs,strict=True):ph[idx]=h
        phases.append(ph)
    cn=[(a,b,value(e)) for a,b,e in links if value(e)]
    scores=Counter();best=None
    for attempt in range(args.tries):
        socks=defaultdict(list)
        for k,side in enumerate(verts):
            for l,t in enumerate(side):
                for q in t[1]:socks[k,t,phases[k][l],q].append(l)
        for v in socks.values():rng.shuffle(v)
        c=[0]*m
        for ((a,i),(b,j),s) in cn:
            for _ in range(s):
                u=socks[0,a,i,b[0]].pop();v=socks[1,b,j,a[0]].pop()
                c[u]|=1<<v
        r=rank(c);scores[r]+=1
        squares=sum(max(0,(v&w).bit_count()-1) for k,v in enumerate(c) for w in c[:k])
        score=(m-r,squares)
        if best is None or score<best[0]:best=score,c
        if score==(0,0):break
    score,c=best
    output=dict(period=p,order_per_class=m,rank=m-score[0],squares=score[1],seed=args.seed,
                xlabels=[t[0] for t in verts[0]],ylabels=[t[0] for t in verts[1]],phases=phases,
                cols=[[i for i in range(m) if v>>i&1] for v in c],rank_counts=dict(scores))
    (HERE/f'phase_type_{p}.json').write_text(json.dumps(output,separators=(',',':'))+'\n')
    print('best rank / size',m-score[0],m,'squares',score[1],'rank histogram',dict(scores))


if __name__=='__main__':main()
