"""Necessary constraints on shared corrected residues. No solver import."""
from itertools import product


def power(n):
    return n>0 and n&(n-1)==0


# k, width of the station list, reach for the integer tests.
# Reach zero denotes the finite group of order 3*2**k.
CASES=[(2,1,4),(3,5,8),(4,19,8),(4,11,0),(5,39,18),(5,23,0)]


class Grid:
    def __init__(self,k,w,reach):
        self.mod=0 if reach else 3<<k
        self.M=M=1<<k
        self.w=w
        self.ids={}
        self.cnf=[]
        self.pairs={}
        # A true small power passing the double test is at most M/4.
        low=[1<<i for i in range(k-1)]
        small=[p for p in low if p!=2]
        for i in range(1,w+1):
            self.add([self.low(i,p) for p in low]+[self.high(i,e) for e in [0,1]])
            for p in low:
                self.add([-self.low(i,p),self.both(p,i)])
            if self.mod:
                offers=sorted({1}|{pow(2,j,self.mod) for j in range(2,2*self.mod+1)})
                for e in [0,1]:
                    for t in range(e,self.mod,2):
                        self.add([-self.high(i,e)]+[self.both(t+p,i) for p in offers])
            else:
                # At t=0 one has p twice, so p>=M/2 cannot work.
                self.add([-self.high(i,0)]+[self.both(p,i) for p in small])
                for e in [0,1]:
                    # At t=+/-i one corrected price is p itself.
                    if (e-i)%2==0:
                        for sign in (-1,1):
                            self.add([-self.high(i,e)]+
                                     [self.both(sign*i+p,i) for p in small])
                    # At t=-x+/-i the sum with x is p.
                    for x in range(-reach,reach+1):
                        if (x-i-e)%2:
                            continue
                        for sign in (-1,1):
                            self.add([-self.high(i,e),-self.site(x)]+
                                     [self.both(-x+sign*i+p,i) for p in small+[M//2]])
            for j in range(1,i):
                for p,q in product(low,repeat=2):
                    if (min(p,q)==1 or power(i-j)) and power(i-j+p+q):
                        self.add([-self.low(j,p),-self.low(i,q)])
        sites=sorted(key[1] for key in self.ids if key[0]=='site')
        if self.mod:
            D=sorted({pow(2,i,self.mod) for i in range(self.mod,2*self.mod)})
            for x in sites:
                for d in D:
                    y=(d-x)%self.mod
                    if x<=y:
                        self.add([-self.site(x),-self.site(y)])
        else:
            points=set(sites)
            for x in sites:
                d=M
                while d<=2*max(sites):
                    if x<=d-x and d-x in points:
                        self.add([-self.site(x),-self.site(d-x)])
                    d*=2

    def var(self,*key):
        return self.ids.setdefault(key,len(self.ids)+1)

    def add(self,ls):
        c=list(dict.fromkeys(ls))
        assert c and all(x and -x not in c for x in c)
        self.cnf.append(c)

    def site(self,x):
        return self.var("site",x%self.mod if self.mod else x)

    def low(self,i,p):
        return self.var("power",i,p)

    def high(self,i,e):
        return self.var("grid",i,e)

    def both(self,t,i):
        u,v=sorted((self.site(t-i),self.site(t+i)))
        if (u,v) not in self.pairs:
            q=self.var("both",u,v)
            self.pairs[u,v]=q
            self.add([-q,u])
            self.add([-q,v])
        return self.pairs[u,v]
