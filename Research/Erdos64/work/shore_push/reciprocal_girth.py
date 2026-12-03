"""Try to separate the exceptional inverse minor from all local short cycles by type-preserving switches."""
from collections import Counter,defaultdict,deque
from itertools import combinations
from pathlib import Path
import argparse,json,random
from mutual_realize import rank,vertices

HERE=Path(__file__).resolve().parent
LINE=[(1,4,5),(1,6,7),(2,5,7),(2,4,6)]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--copies',type=int,default=7)
    ap.add_argument('--girth',type=int,default=10)
    ap.add_argument('--tries',type=int,default=25000)
    ap.add_argument('--seed',type=int,default=64031)
    args=ap.parse_args()
    table=json.loads((HERE/'mutual_types.json').read_text())['tables']
    ext=[(p,t) for p in [1,2,4,5,6,7] for t in LINE]*args.copies
    x,y=[vertices(table[c])+ext for c in 'XY']
    m=len(x);rng=random.Random(args.seed)
    ls,rs=defaultdict(list),defaultdict(list)
    for i,(p,t) in enumerate(x):
        for q in t:ls[p,q].append(i)
    for j,(q,t) in enumerate(y):
        for p in t:rs[p,q].append(m+j)
    adj=[set() for _ in range(2*m)]
    def put(i,j):adj[i].add(j);adj[j].add(i)
    def pop(i,j):adj[i].remove(j);adj[j].remove(i)
    classes={}
    for k in ls:
        rng.shuffle(rs[k])
        classes[k]=list(zip(ls[k],rs[k],strict=True))
        for a,b in classes[k]:put(a,b)
    put(0,1);put(m,m+1)
    def shortest(a,b):
        pred={a:None};queue=deque([(a,0)])
        while queue:
            v,d=queue.popleft()
            if d+1>=args.girth:continue
            for w in adj[v]:
                if w in pred:continue
                pred[w]=v
                if w==b:
                    path=[w]
                    while path[-1]!=a:path.append(pred[path[-1]])
                    return path
                queue.append((w,d+1))
        return None
    def bad_edges():
        bad=set()
        for k,pairs in classes.items():
            for i,(a,b) in enumerate(pairs):
                pop(a,b)
                path=shortest(a,b)
                put(a,b)
                if path is not None and len(path)<args.girth:bad.add((k,i))
        return bad
    def matrices():
        return [sorted(j-m for j in adj[i] if j>=m) for i in range(m)]
    def output(cols,tr,st):
        data=dict(order_per_class=m,seed=args.seed,switch_attempt=tr,forbidden_below=args.girth,
                  xlabels=[p for p,t in x],ylabels=[p for p,t in y],cols=cols)
        dest=HERE/('mutual_girth'+str(args.girth)+'.json')
        dest.write_text(json.dumps(data,separators=(',',':'))+'\n')
        print('physical girth >=',args.girth,'order',2*m,'tries',tr,'rank',m,'repairs',dict(st),flush=True)
    bad=bad_edges()
    st=Counter()
    for attempt in range(args.tries):
        if not bad:
            cols=matrices()
            r=rank([sum(1<<j for j in col) for col in cols])
            if r==m:output(cols,attempt,st);return
            st['rank '+str(m-r)]+=1
            k=rng.choice(sorted(classes))
            i=rng.randrange(len(classes[k]))
        else:k,i=rng.choice(sorted(bad))
        j=rng.randrange(len(classes[k]))
        if i==j:continue
        a,b=classes[k][i];c,d=classes[k][j]
        pop(a,b);pop(c,d)
        pa=shortest(a,d)
        ok=pa is None or len(pa)>=args.girth
        if ok:
            put(a,d)
            pb=shortest(c,b)
            ok=pb is None or len(pb)>=args.girth
            if not ok:pop(a,d)
        if ok:
            put(c,b)
            classes[k][i]=a,d;classes[k][j]=c,b
            if bad:
                bad=bad_edges()
                st['improving switches']+=1
        else:put(a,b);put(c,d)
    print('unresolved',len(bad),'bad edges',dict(st))


if __name__=='__main__':main()
