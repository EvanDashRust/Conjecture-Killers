"""Optional numerical probes beyond the certified calculations of check_grid.

Requires python-sat. A question mark is an unfinished search. Solutions
are necessary-condition examples only, not physical graphs.
"""
from itertools import combinations
from pysat.solvers import Solver


def power(n):
    return n>0 and n&(n-1)==0


class Test:
    def __init__(self,h,conflicts=True,noncrossing=True):
        assert h%4==0 and not power(h)
        self.h=h
        m=h//2
        self.m=m
        self.nv=h
        self.cnf=[]
        self.both={}
        self.dyadics=D={pow(2,i,h) for i in range(h,2*h)}
        self.powers=ps=sorted({1}|{pow(2,i,h) for i in range(2,2*h+1)})
        self.low=low=[1<<i for i in range((h&(-h)).bit_length()-2)]
        self.high={}
        self.cheap={}
        self.available={}
        for d in D:
            for a in range(h):
                b=(d-a)%h
                if a<=b:
                    self.cnf.append(sorted({-self.v(a),-self.v(b)}))
        for i in range(m//2+1):
            for e in [0,1]:
                u=self.fresh()
                self.high[i,e]=u
                for t in range(e,h,2):
                    self.cnf.append([-u]+list(dict.fromkeys(
                        self.joint(t+p+i,t+p-i) for p in ps)))
        for i in range(h):
            avail=self.fresh()
            self.available[i]=avail
            options=[self.high[self.role(i),e] for e in [0,1]]
            for p in low:
                u=self.fresh()
                self.cheap[i,p]=u
                self.cnf.append([-u,self.joint(p+i,p-i)])
                options.append(u)
            self.cnf.append([-avail]+options)
        self.noncrossing=noncrossing
        pairs={}
        if conflicts:
            for i in range(h):
                for gap in range(1,min(m-1,h-i)):
                    for p in low:
                        for q in low:
                            if not power(gap+p+q):
                                continue
                            j=i+gap
                            clause=[-self.cheap[i,p],-self.cheap[j,q]]
                            if min(p,q)==1 or power(gap):
                                self.cnf.append(clause)
                            elif noncrossing:
                                if (i,j) not in pairs:
                                    pairs[i,j]=self.fresh()
                                self.cnf.append(clause+[pairs[i,j]])
        if pairs:
            for (i,j),(a,b) in combinations(pairs,2):
                if b-i>=m-1 or j-a>=m-1:
                    continue
                if len({i,j,a,b})<4 or i<a<j<b:
                    self.cnf.append([-pairs[i,j],-pairs[a,b]])

    def role(self,i):
        j=i%self.m
        return min(j,self.m-j)

    def v(self,a):
        return 1+a%self.h

    def fresh(self):
        self.nv+=1
        return self.nv

    def joint(self,a,b):
        x,y=sorted([self.v(a),self.v(b)])
        if x==y:
            return x
        if (x,y) not in self.both:
            v=self.fresh()
            self.both[x,y]=v
            self.cnf.extend(([-v,x],[-v,y]))
        return self.both[x,y]

    def solve(self,name="cadical195",budget=50000):
        with Solver(name=name,bootstrap_with=self.cnf) as solver:
            cnt=0
            for s in range(self.m):
                if (2-s)%self.m<s:continue
                rows=range(s,s+self.m-1)
                solver.conf_budget(budget)
                b=solver.solve_limited(assumptions=[self.available[i] for i in rows])
                if b is None:
                    return s,'?'
                if b:
                    model=set(solver.get_model())
                    C=[i for i in range(self.h) if self.v(i) in model]
                    roles=[]
                    for i in rows:
                        choices=[('g',e) for e in [0,1] if self.high[self.role(i),e] in model]
                        choices+=[('p',p) for p in self.low if self.cheap[i,p] in model]
                        roles.append(choices[0])
                    self.validate(C,s,roles)
                    return s,(C,roles)
                cnt+=1
            return cnt,'unsat'

    def validate(self,C,s,roles):
        h=self.h
        check={pow(2,i,h) for i in range(2*h,3*h)}
        assert not { (x+y)%h for x in C for y in C}&check
        for i,(k,t) in enumerate(roles,s):
            can=lambda x:(x+i)%h in C and (x-i)%h in C
            if k=='p':assert power(t) and can(t)
            else:
                assert all(any(can(x+p) for p in self.powers) for x in range(t,h,2))
        pairs=[]
        for (i,(a,x)),(j,(b,y)) in combinations(enumerate(roles,s),2):
            if a==b=='p' and power(j-i+x+y):
                assert not power(j-i) and min(x,y)>1
                pairs.append((i,j))
        if self.noncrossing:
            for (i,j),(a,b) in combinations(pairs,2):
                assert len({i,j,a,b})==4 and not i<a<j<b


if __name__=="__main__":
    for h in [12,20,24,48,80,96,112,144,160,176,192,208,224,240,288,320,384]:
        test=Test(h)
        n,out=test.solve()
        print(h,n,'model' if isinstance(out,tuple) else out,flush=True)
        if isinstance(out,tuple):
            print(out,flush=True)
