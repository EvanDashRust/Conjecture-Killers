"""Stop at the first internally eligible-free cap for a triangle-expanded index."""
from pathlib import Path
from collections import Counter
import argparse,json
from triangle_orientation import solve,graph6,HERE

def short_impossible(n,E):
    # Any surviving square must reverse four times; a six-cycle cannot reverse.
    # A triangle is always bad. A square requires its two edges both in or both
    # out at every site, so distinct squares may not use different turns there.
    adj=[set() for _ in range(n)]
    for a,b in E:adj[a].add(b);adj[b].add(a)
    if any(adj[a]&adj[b] for a,b in E):return True
    for v in range(n):
        used=[]
        nbr=list(adj[v])
        for i,a in enumerate(nbr):
            for b in nbr[:i]:
                if (adj[a]&adj[b])-{v}:used.append((a,b))
        if len(used)>1:return True
    return False
def run():
    cli=argparse.ArgumentParser();cli.add_argument('mode',choices=['leaf','pair','vertex'])
    cli.add_argument('orders',type=int,nargs='+');args=cli.parse_args()
    report={}
    for n in args.orders:
        hist=Counter();ex=None
        for idx,d in enumerate((HERE.parent/'reviewer'/f'cub{n:02d}.g6').read_text().splitlines()):
            _,E=graph6(d)
            if args.mode=='vertex':
                cases=[(v,n-1,[(a-(a>v),b-(b>v)) for a,b in E if v not in (a,b)]) for v in range(n)]
            else:
                cases=[(i,n+(args.mode=='leaf'), E[:i]+E[i+1:]+([(a,n),(b,n)] if args.mode=='leaf' else []))
                       for i,(a,b) in enumerate(E)]
            for i,N,es in cases:
                if short_impossible(N,es):
                    hist['short']+=1;continue
                res,Y=solve(N,es);hist[res]+=1
                if Y is not None:
                    ex=dict(n=N,graph6=d,baseindex=idx,edit=i,edges=es,orientation=Y)
                    break
            if ex:break
        report[n]=dict(counts=dict(hist),example=ex)
        print(n,dict(hist),None if not ex else (idx,i,d),flush=True)
        if ex:break
    (HERE/('oriented_cap_'+args.mode+'_'+str(args.orders[-1])+'.json')).write_text(json.dumps(report,indent=1)+'\n')
if __name__=='__main__':run()
