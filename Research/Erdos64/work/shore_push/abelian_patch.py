"""Test translation counts against the seven nonphysical links outside the BB block."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
import json


TREE=[(0,3),(0,4),(1,3),(0,5),(2,3)]
CHORDS=[(1,5),(2,4),(2,5)]
BAD=[(2,5),(0,5),(2,3),(1,5),(2,4)]
LIMIT=(3,1,1,1,1)
ADJ=[[] for _ in range(6)]
for u,v in TREE+CHORDS:
    i=CHORDS.index((u,v)) if (u,v) in CHORDS else -1
    w=BAD.index((u,v)) if (u,v) in BAD else -1
    ADJ[u].append((v,i,1,w))
    ADJ[v].append((u,i,-1,w))


def projected(lengths):
    signatures=set()
    for size in lengths:
        for start in range(3):
            step=[0]*3
            use=[0]*5
            word=[start]
            hist=[(start,(0,0,0))]
            def visit():
                for v,i,sgn,w in ADJ[word[-1]]:
                    if v<start or (len(word)>1 and v==word[-2]):
                        continue
                    if len(word)==size and (v!=start or word[1]>=word[-1]):
                        continue
                    if i>=0:step[i]+=sgn
                    if w>=0:use[w]+=1
                    if len(word)==size:
                        simple=len(set(hist))==len(hist)
                        if simple:
                            differences={canonical(tuple(a-b for a,b in zip(x,y))) for (u,x),(v,y) in combinations(hist,2) if u==v}
                            signatures.add((tuple(use),canonical(tuple(step)),tuple(sorted(differences))))
                    else:
                        word.append(v)
                        hist.append((v,tuple(step)))
                        visit()
                        hist.pop()
                        word.pop()
                    if w>=0:use[w]-=1
                    if i>=0:step[i]-=sgn
            visit()
    return sorted(signatures,key=lambda s:sum(i*j for i,j in zip(s[0],LIMIT)))


def canonical(v):
    return tuple(-x for x in v) if next((x for x in v if x),0)<0 else v


def lattices(n):
    for a in range(1,n+1):
        if n%a:continue
        for d in range(1,n//a+1):
            if n%(a*d):continue
            f=n//(a*d)
            for b,c,e in product(range(d),range(f),range(f)):
                yield a,b,c,d,e,f


def amplitudes(lat,sigs):
    a,b,c,d,e,f=lat
    @cache
    def member(vec):
        x,y,z=vec
        if x%a:return False
        q=x//a
        y-=q*b
        return y%d==0 and (z-q*c-y//d*e)%f==0
    counts=[]
    for coeff,end,diffs in sigs:
        if not member(end) or any(member(h) for h in diffs):
            continue
        if not any(all(j<=k for j,k in zip(old,coeff)) for old in counts):
            counts.append(coeff)
    return counts


def main():
    sigs=projected((4,8,16))
    capfile=Path(__file__).with_name('abelian_mixed.json')
    pi=(1,0,2,4,3,5)
    pattern=[]
    for row in json.loads(capfile.read_text()):
        p=[pi[j] for j in row['word']]
        c=Counter(tuple(sorted(e)) for e in zip(p,p[1:]+p[:1]))
        pattern.append(tuple(c[e] for e in BAD))
    budgets=list(product(*(range(v+1) for v in LIMIT)))
    dot=lambda x,y:sum(j*k for j,k in zip(x,y))
    bounds={b:max(dot(c,b) for c in pattern) for b in budgets}
    maxorder={b:0 for b in budgets}
    survivors=[]
    for n in range(1,max(bounds.values())+1):
        valid=[b for b in budgets if n<=bounds[b]]
        for lat in lattices(n):
            coeff=amplitudes(lat,sigs)
            if any(dot(c,LIMIT)<n for c in coeff):
                continue
            actual=[b for b in valid if all(dot(c,b)>=n for c in coeff)]
            if actual:
                for b in actual:maxorder[b]=n
                survivors.append((n,lat,actual))
    # Each mixed component has disjoint bad edges. Its sheet size is charged once.
    dp={}
    for b in budgets:
        choices=[(maxorder[b],(b,))]
        for t in budgets[1:]:
            if t==b or any(i>j for i,j in zip(t,b)):continue
            r=tuple(j-i for i,j in zip(t,b))
            choices.append((dp[t][0]+dp[r][0],dp[t][1]+dp[r][1]))
        dp[b]=max(choices)
    out=dict(signatures=len(sigs),candidate_order=max(bounds.values()),surviving_lattices_by_order=sorted(Counter(s[0] for s in survivors).items()),component_max=maxorder[LIMIT],total_bound=dp[LIMIT],maxima=[[b,maxorder[b]] for b in budgets],
             survivors=survivors)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(out['signatures'],out['candidate_order'],out['surviving_lattices_by_order'])
    print('largest component',maxorder[LIMIT],'total',dp[LIMIT])


if __name__=='__main__':main()
