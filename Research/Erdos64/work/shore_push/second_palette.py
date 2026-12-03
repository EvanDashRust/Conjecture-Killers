"""Try to realize both reciprocal pair projections with irreducible intrinsic boundary palettes."""
import argparse, json, math, random
from collections import Counter,defaultdict
from pathlib import Path
from mutual_realize import rank,vertices
from reciprocal_girth import LINE

HERE=Path(__file__).resolve().parent


def ns(vals,dim):
    basis={}
    for v in vals:
        while v:
            j=v.bit_length()-1
            if j not in basis:
                basis[j]=v;break
            v^=basis[j]
    free=sorted(set(range(dim))-basis.keys())
    lab=[0]*dim
    for h,i in enumerate(free):
        w=1<<i
        for j,a in sorted(basis.items()):
            if (a&w).bit_count()%2:w|=1<<j
        for j in range(dim):
            if w>>j&1:lab[j]|=1<<h
    return lab,len(free)


def local(inc,U,V):
    a,b=len(U),len(V)
    left=[0]*a;right=[0]*b
    dup=0
    for col in inc:
        u=next((U[j] for j in col if j in U),None);v=next((V[j] for j in col if j in V),None)
        if u is None or v is None:continue
        if left[u]>>v&1:dup+=1
        left[u]|=1<<v;right[v]|=1<<u
    stats=[]
    for mat,opp in [(left,right),(right,left)]:
        regs=[h for h in mat if h.bit_count()==3]
        holes=[j for j,h in enumerate(opp) if h.bit_count()!=3]
        labs,d=ns(regs,len(opp));cnt=Counter(labs)
        squares=sum(max(0,(h&k).bit_count()-1) for i,h in enumerate(mat) for k in mat[:i])
        flat=sum(len({labs[j] for j in range(len(opp)) if h>>j&1})==1
                 for h in mat if h.bit_count()==2)
        stats.append(dict(corank=d,zero=cnt[0],flat=flat,missing=max(0,7-len(set(labs)-{0})),
                     singleton=sum(cnt[labs[j]]==1 for j in holes),
                     bad_degree=sum(h.bit_count() not in (2,3) for h in opp),
                     holes=len(holes),squares=squares))
    def score(s):
        return 4*abs(s['corank']-3)+s['zero']+s['flat']+s['missing']+s['singleton']+4*s['bad_degree']+s['squares']
    return sum(map(score,stats))+8*dup,stats


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--copies',type=int,default=2);ap.add_argument('--seed',type=int,default=64461)
    ap.add_argument('--tries',type=int,default=50000)
    args=ap.parse_args();rng=random.Random(args.seed)
    orig=json.loads((HERE/'mutual_types.json').read_text())['tables']
    ext=[(p,t) for p in [1,2,4,5,6,7] for t in LINE]*args.copies
    x,y=[vertices(orig[c])+ext for c in 'XY'];m=len(x)
    left,right=defaultdict(list),defaultdict(list)
    for i,(p,t) in enumerate(x):
        for q in t:left[p,q].append(i)
    for j,(q,t) in enumerate(y):
        for p in t:right[p,q].append(j)
    cols=[set() for _ in x];rows=[set() for _ in y]
    classes={}
    for k in sorted(left):
        v=right[k][:]
        rng.shuffle(v)
        classes[k]=list(zip(left[k],v,strict=True))
        for i,j in classes[k]:cols[i].add(j);rows[j].add(i)
    groups=[]
    for side in (y,x):
        groups.append([{j:i for i,j in enumerate(k for k,(p,_) in enumerate(side) if p in group)}
                       for group in ((1,2),(4,7))])
    def value():
        cm=[sum(1<<j for j in c) for c in cols]
        sq=sum(max(0,(h&k).bit_count()-1) for i,h in enumerate(cm) for k in cm[:i])
        defect=m-rank(cm)
        ly,s=local(cols,*groups[0]);lx,t=local(rows,*groups[1])
        return 5*defect+3*sq+ly+lx,dict(rank_defect=defect,squares=sq,palettes=s+t)
    keys=[k for k,v in classes.items() if len(v)>=2]
    def swap(k,i,j):
        a,b=classes[k][i];c,d=classes[k][j]
        cols[a].remove(b);cols[c].remove(d);rows[b].remove(a);rows[d].remove(c)
        cols[a].add(d);cols[c].add(b);rows[b].add(c);rows[d].add(a)
        classes[k][i]=a,d;classes[k][j]=c,b
    cost,details=value();best=10**9
    for attempt in range(args.tries):
        if cost<best:
            best=cost
            out=dict(order_per_class=m,seed=args.seed,switch_attempt=attempt,score=cost,
                     xlabels=[p for p,t in x],ylabels=[p for p,t in y],cols=list(map(sorted,cols)),stats=details)
            if best<=4:
                (HERE/f'second_palette_{args.seed}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
            if best==0:break
        k=rng.choice(keys);i,j=rng.sample(range(len(classes[k])),2)
        swap(k,i,j);new,fresh=value()
        temperature=0.45+1.25*(1-(attempt%4000)/4000)
        if new<=cost or rng.random()<math.exp((cost-new)/temperature):
            cost,details=new,fresh
        else:swap(k,i,j)
    print('seed',args.seed,'attempt',attempt,'best',best,'best details',out['stats'],flush=True)


if __name__=='__main__':main()
