"""Necessary endpoint projections on a global shortest or longest terminal path."""
from itertools import product
from fork_chart_ears import clean_menus


def options(menu,d,b,delta,from_long):
    edge=b if from_long else d
    shifts={(edge-v if from_long else v-edge) for v in menu}
    results=set()
    for cost,l,L,size in [(0,1,2,3),(2,2,6,7),(2,3,6,7),(4,2,6,7),
                          (12,3,14,15),(12,5,14,15),(16,3,14,15)]:
        add=frozenset(range(L-l+1))
        if add<=shifts and cost<=2*delta+2:
            results.add((cost,l,L,add,size))
    for l in range(1,(b if from_long else d)+1):
        for L in range(max(l+1,15),b+1):
            g=L-l
            if g not in shifts:
                continue
            if not from_long and l>d-2 or from_long and L>b-3:
                continue
            # Minimize the exact charge over the unknown other end distance.
            charges=[L+max(15, lp+2*l-2)-2*(l+lp)
                     for lp in range(1,d+delta+5) if 2*lp-2<=g]
            if not charges:
                continue
            cost=max(7,min(charges))
            if cost>2*delta+2:
                continue
            for i in range(g+1):
                for step in (1,2):
                    if i+step>g:
                        continue
                    add=frozenset((0,i,i+step,g))
                    if add<=shifts:
                        results.add((cost,l,L,add,27))
    return sorted(results,key=lambda x:(x[0],x[1],x[2]))


def end_pairs(menu,d,b,delta,long=False):
    opts=options(menu,d,b,delta,long)
    answer=set()
    for i,(e,l,L,x,n) in enumerate(opts):
        for f,t,T,y,m in opts[i:]:
            if e+f>2*delta+2 or (l+t>=d if not long else L+T>=b):
                continue
            if max(0,n+m-5)**4>(b-3)**5:
                continue
            sums={b-a-c if long else d+a+c for a,c in product(x,y)}
            if sums<=menu:
                answer.add((min(n,m),max(n,m)))
    return answer


def preliminary(d,delta):
    b=2*d+delta
    if d>272 or delta<3 or 3*delta>=d+18 or 41*delta<15*d-117 or b<17:
        return []
    x=max(0,(22*d-126-46*delta+30)//31)
    # The lower bound on U applies to the serial case being tested.
    compulsory=set(range(d,d+3*x+1,3)) | set(range(b-x,b+1))
    shifts={h for i in range((delta+1)//2) for h in range(6*i+5,8*i+7)}
    if any(y>=4 and y&(y-1)==0 for a in compulsory|{d,b} for c in compulsory|{d,b}
           for h in shifts if (y:=a+c+h)):
        return []
    return [m for m in clean_menus(d,delta) if compulsory<=m]


if __name__=="__main__":
    for d in range(2,273):
        for delta in range(3,(d+20)//3):
            survivors=[]
            for menu in preliminary(d,delta):
                pairs=end_pairs(menu,d,2*d+delta,delta) & end_pairs(menu,d,2*d+delta,delta,True)
                if pairs:
                    survivors.append((sorted(menu),sorted(pairs)))
            if survivors:
                print(d,delta,survivors,flush=True)
