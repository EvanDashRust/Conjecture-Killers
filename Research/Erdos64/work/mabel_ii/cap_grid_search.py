"""Optional modular search with a cheap cap or two continuations."""
from itertools import combinations
from probe_residues import Test,power


class CapGrid(Test):
    def __init__(self,h,noncrossing=False):
        super().__init__(h,noncrossing=noncrossing)
        self.any_cache={}
        self.all_cache={}
        self.extra={}
        for i in range(1,h//4+1):
            self.cap_rules(i)

    def some(self,l):
        items=tuple(sorted(set(l)))
        if not items:
            return self.none()
        if len(items)==1:
            return items[0]
        if items not in self.any_cache:
            t=self.fresh()
            self.cnf.append([-t,*items])
            self.any_cache[items]=t
        return self.any_cache[items]

    def none(self):
        if 'never' not in self.extra:
            x=self.fresh()
            self.extra['never']=x
            self.cnf.append([-x])
        return self.extra['never']

    def allof(self,l):
        items=tuple(sorted(set(l)))
        if len(items)==1:
            return items[0]
        if items not in self.all_cache:
            t=self.fresh()
            self.cnf.extend([[-t,u] for u in items])
            self.all_cache[items]=t
        return self.all_cache[items]

    def cap_rules(self,i):
        h=self.h
        M=h&-h
        P=[pow(2,j,h) for j in range(2,2*h+1)]
        rec=self.dyadics
        Z=lambda u:self.joint(u+i,u-i)
        cap={}
        for t in range(h):
            caps=[self.some(Z(t+p) for p in set(P)),
                  self.some(Z(t+1+p) for p in set(P+[2])),
                  self.some(Z(t+2+p) for p in set(P+[1,2]))]
            cap[t]=self.allof(caps)
        for t in range(h):
            lifts=[]
            for b in range(3,M.bit_length()-1):
                p=1<<b
                lifts.append(self.allof([Z(t+p),
                    self.some(cap[(t+x)%h] for x in range(2,p-2,2))]))
            self.cnf.append([-self.high[i,t%2],Z(t+1),cap[t],
                             *[Z(t+p) for p in rec],
                             *[self.allof([a,b]) for a,b in combinations(lifts,2)]])


if __name__=="__main__":
    from time import monotonic
    for h in [192,320]:
        start=monotonic()
        T=CapGrid(h)
        print("system",h,T.nv,len(T.cnf),monotonic()-start,flush=True)
        print(T.solve(budget=30000),monotonic()-start,flush=True)
