"""Finite slot-level coverage with an externally supplied regional B.

This is not a regional certificate. Only run trial with assertions enabled.
GRAPH results use literal physical constructions. All other results are
conditional on the bound or inconclusive. See slot_closure.md.
"""
from dataclasses import dataclass
from fractions import Fraction
from itertools import product, combinations_with_replacement

import realized_grammar as g


@dataclass(frozen=True)
class Inputs:
    B: int
    J: int
    delta: Fraction
    charged_limit: int

    def __post_init__(self):
        assert __debug__
        assert type(self.B) is int and self.B >= 4
        assert type(self.J) is int and self.J >= 1
        assert isinstance(self.delta, Fraction) and self.delta > 0
        assert type(self.charged_limit) is int and self.charged_limit >= 4

    @property
    def pair_threshold(self):
        return 352*self.B + self.J**2

    def passing(self, a):
        return g.passes(a, self.J, self.delta)

    def caps(self, alphabet):
        H = max([4]+[1+max(t.L) for t in alphabet])
        k0 = 1+(H*H+2*H+2*self.B)//2
        k1 = 1+(H*H+2*H+self.pair_threshold+2)//2
        return H, k0, k1


def admissible_prices(raw):
    return max(raw) >= 2*min(raw)+3 and any(x+1 in raw for x in raw)


def records(alphabet, price, max_terms):
    """Canonical representatives, including both flags and open order."""
    best = {(g.BARE.A,g.BARE.contacts):g.BARE}
    for s in g.words(alphabet, price, max_terms):
        key = s.A,s.contacts
        if key not in best or s.open_order<best[key].open_order:
            best[key]=s
    return list(best.values())


def reductions(options):
    # Increasing order and then increasing cardinality is topological for
    # strict dominance. Tied menu/contact cases were handled by records.
    out=[]
    for s in sorted(options,key=lambda x:(x.open_order,len(x.A))):
        if not any(t.contacts == s.contacts and g.covers(s,t) for t in out):
            out.append(s)
    return out


def exact_outputs(n,edges,regular,exceptional=(),require_one=False):
    paths,cycles = g.routes(n,edges)
    for j in range(len(edges)) if require_one else (-1,):
        pools=[]
        for i,(a,b) in enumerate(edges):
            slots = exceptional if i==j else regular
            pools.append([s for s in slots if (a>=2 or s.contacts[0]==1)
                          and (b>=2 or s.contacts[1]==1)])
        for choices in product(*pools):
            candidate=g.transition(n,edges,choices,paths,cycles)
            if candidate is not None:
                yield candidate


def build_alphabet(p, extended=False):
    """Find realizations. Does not assume the closed class is complete."""
    limit = p.charged_limit
    best={}
    while True:
        change=False
        options=records(list(best.values()),limit-1,limit-1)
        if not extended:
            options=[s for s in options if p.passing(s.A)]
        for n,edges in g.skeletons(2*p.B if extended else p.B):
            for body in exact_outputs(n,edges,options):
                if max(body.L)>=limit or not admissible_prices(body.L):
                    continue
                if body.L not in best or body.order<best[body.L].order:
                    best[body.L]=body
                    change=True
        if not change:
            return list(best.values())


def emax(values):
    top=-min(values)
    for x in sorted(values):
        if x-1 not in values:
            a=x
        top=max(top,x-2*a)
    return top


def pair_issue(p, exceptional):
    for i,j in combinations_with_replacement(range(len(exceptional)),2):
        joined=g.combine((exceptional[i].A,exceptional[j].A))
        gain=emax(joined)
        if gain<p.pair_threshold:
            return (i,j,gain,p.pair_threshold)
    return None


def replacement(body, alphabet):
    """A series chain with the same two free bivalent terminals."""
    if any(t.L <= body.L and t.order <= body.order for t in alphabet):
        return True
    for s in g.words(alphabet,max(body.L)+2,max(body.L)):
        if s.contacts!=(1,1) or s.open_order>body.order:
            continue
        if g.plus(s.A,-2) <= body.L:
            return True
    return False


def trial(p, extended=False):
    assert __debug__ and type(p) is Inputs
    state={"assumed_B":p.B,"J":p.J,"delta":str(p.delta),
           "initial_price_limit":p.charged_limit,"extended":extended}
    # Check the actual no-defect branch even on the boundary order. No
    # alphabet, strict-order detour, or price cap before restoring st.
    cubic=0
    for n,edges in g.skeletons(p.B):
        if n==2 or 2*(len(edges)+1)!=3*n:
            continue
        cubic+=1
        for t in exact_outputs(n,edges,[g.BARE]):
            if not any(g.power(a+1) for a in t.L):
                w=g.Physical.literal(t)
                w.edge(0,1)
                return 'GRAPH',g.witness(w)
    state["cubic_templates"]=cubic

    alphabet=build_alphabet(p,extended)
    H,k0,k1=p.caps(alphabet)
    state.update(menus=len(alphabet),H=H,k0=k0,k1=k1)
    for t in alphabet:
        assert admissible_prices(t.L)
        out=g.closing(t)
        if out:
            return 'GRAPH',out

    # One enumeration suffices for all words shorter than k1.
    # A k-letter physical slot has maximum at most k*H+1.
    options=records(alphabet,(k1-1)*H+1,k1-1)
    # Test more top words than strictly necessary. Any missed closing
    # has the same literal price set on its canonical representative.
    for s in options:
        if s.children and s.contacts==(1,1) and not any(map(g.power,s.A)):
            return 'GRAPH',g.witness(g.Physical.close_chain(s))

    kept=reductions(options)
    rare=[s for s in kept if not p.passing(s.A)]
    state.update(records=len(options),kept=len(kept),exceptional=len(rare))
    issue=pair_issue(p,rare)
    if issue is not None:
        state["failed_pair"]=issue
        return 'UNDECIDED_PAIR_TEST',state

    regular=[s for s in kept if p.passing(s.A) and len(s.children)<k0]
    rare=[s for s in rare if len(s.children)<k0]
    tested=0
    for n,edges in g.skeletons(2*p.B if rare else p.B):
        for one in (False,True):
            if (not one and n>p.B) or (one and not rare):
                continue
            for t in exact_outputs(n,edges,regular,rare,one):
                tested+=1
                out=g.closing(t)
                if out:
                    return 'GRAPH',out
                # This filter is justified only for an installed
                # ordinary parent below N. No price limit here.
                if not admissible_prices(t.L):
                    continue
                if not replacement(t,alphabet):
                    state.update(uncovered=sorted(t.L),order=t.order,
                                 skeleton=n,uses_exception=one)
                    return 'UNDECIDED_TRANSITION',state
    biggest=max([0]+[t.order for t in alphabet])
    state.update(surviving_outputs=tested,
                 conditional_one_defect_cap=max(p.B,1+(k0-1)*biggest))
    return 'COVERED_AT_ASSUMED_PARTIAL_BOUND_ONLY',state
