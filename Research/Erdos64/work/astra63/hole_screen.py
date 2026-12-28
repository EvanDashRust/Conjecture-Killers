"""Exact arithmetic screen in hole_cutoff.md. It cannot verify a supplied B
or that an alphabet covers every eligible physical first output."""
from itertools import combinations_with_replacement
from dataclasses import dataclass
from fractions import Fraction
from math import ceil


def menu(*intervals):
    out=[]
    for a,b in sorted(intervals):
        assert isinstance(a,int) and isinstance(b,int) and a<=b
        if not out or a>out[-1][1]+1:
            out.append((a,b))
        else:
            out[-1]=(out[-1][0],max(b,out[-1][1]))
    return tuple(out)


def add(A,B):
    return menu(*((a+c,b+d) for a,b in A for c,d in B))


def shift(A,z):
    return tuple((a+z,b+z) for a,b in A)


def excess(A):
    return max(b-2*a for a,b in A)


def power_hit(A):
    for a,b in A:
        t=1<<(max(4,a)-1).bit_length()
        if t<=b:
            return t
    return None


@dataclass(frozen=True)
class Data:
    s:int
    B:int

    def __post_init__(self):
        assert self.s>=4 and self.B>=4

    @property
    def delta(self):
        return Fraction(1,self.s)
    @property
    def J(self):
        s,d=self.s,self.delta
        k=ceil((1+2*d)*(s+1)/d)
        return ceil(1+s*k+s/d)
    @property
    def H(self):
        return ceil(1+2*self.J*(1+1/self.delta)*self.B)

    def regular(self,X):
        m=X[-1][1]
        return m<=self.s or excess(shift(X,1))>=self.delta*(m+1)


def screen(data,alphabet):
    B,J=data.B,data.J
    rare=[]
    for X in alphabet:
        assert X==menu(*X) and X[0][0]>=2 and X[-1][1]<=data.H
        if not data.regular(X):
            rare.append(X)
    errors=[]
    slack={}
    tests=[]
    fields=((1,'one',2*B+J+2),(1,'two',2*B+2),
            (2,'pair',352*B+J+3),(3,'triple',2*B+J+5))
    for k,typ,threshold in fields:
        best=None
        for ids in combinations_with_replacement(range(len(rare)),k):
            S=((0,0),)
            for i in ids:
                S=add(S,rare[i])
            if k==1:
                z=1 if typ=='one' else 2
                S=add(S,menu((0,0),(z,z)))
            e=excess(S)
            tests.append(typ)
            if e<threshold:
                errors.append((typ,ids,e,threshold))
            best=e-threshold if best is None else min(best,e-threshold)
        slack[typ]=best
    return {'exceptional':len(rare),'tests':len(tests),'least_slack':slack,
            'arithmetic_acceptance':not errors,'first_error':errors[:1]}
