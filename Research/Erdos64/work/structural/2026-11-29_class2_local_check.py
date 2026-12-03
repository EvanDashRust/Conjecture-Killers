"""Independent replay of theta certificates including every physical vertex and integral lattice witnesses."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd,prod
from pathlib import Path
import json

here=Path(__file__).resolve().parent
graphs={'A7':'FANTO','H15':'N???GgIcAOEAIA`OGS?'}

def edges(s):
    n=ord(s[0])-63
    data=''.join(format(ord(c)-63,'06b') for c in s[1:])
    return n,{(i,j) for z,(i,j) in enumerate((i,j) for j in range(n) for i in range(j)) if data[z]=='1'}

def edge(x,y):return tuple(sorted((x,y)))

def physical(arms,word):
    # Gauge all edges trivial except the final oriented edge of arms 1 and 2.
    # Use t^i u^j c^k, c=[t,u]. Append t^epsilon: k -> k-j*epsilon.
    i=j=k=0; states=[]
    for z,a in enumerate(word):
        assert 0<=a<3 and a!=word[z-1]
        A=arms[a]; direction=1 if z%2==0 else -1
        path=A if direction==1 else list(reversed(A))
        for u,v in zip(path,path[1:]):
            states.append((u,i,j,k))
            if edge(u,v)==edge(A[-2],A[-1]):
                if a==1:k-=j*direction;i+=direction
                if a==2:j+=direction
    return states,(i,j,k)

def span(rows,annihilator):
    n=len(rows[0]);m=len(rows)
    mat=[r+[int(i==j) for j in range(m)] for i,r in enumerate(rows)]
    piv=0
    for c in range(n):
        j=next((j for j in range(piv,m) if mat[j][c]),None)
        assert j is not None
        mat[piv],mat[j]=mat[j],mat[piv]
        for j in range(piv+1,m):
            while mat[j][c]:
                q=mat[piv][c]//mat[j][c]
                mat[piv]=[a-q*b for a,b in zip(mat[piv],mat[j])]
                mat[piv],mat[j]=mat[j],mat[piv]
        if mat[piv][c]<0:mat[piv]=[-v for v in mat[piv]]
        piv+=1
    index=prod(mat[i][i] for i in range(n))
    assert index==annihilator
    witnesses=[]
    for i in range(n):
        left=[annihilator*int(b==i) for b in range(n)]
        coefficients=[0]*m
        for c in range(n):
            q,r=divmod(left[c],mat[c][c]);assert r==0
            left=[v-q*t for v,t in zip(left,mat[c][:n])]
            coefficients=[v+q*t for v,t in zip(coefficients,mat[c][n:])]
        assert not any(left)
        terms=[(j,a) for j,a in enumerate(coefficients) if a]
        assert [sum(a*rows[j][c] for j,a in terms) for c in range(n)]==[
                annihilator*int(c==i) for c in range(n)]
        witnesses.append(terms)
    return index,witnesses

def check(name,s):
    n,E=edges(s)
    src=json.loads((here.parent/'parity'/('class2_'+name+'_theta.json')).read_text())
    chords=list(map(tuple,src['chords']));assert set(chords)<=E and len(set(chords))==len(chords)
    tree=E-set(chords)
    seen={0}
    while True:
        t=seen|{u for e in tree if any(v in seen for v in e) for u in e}
        if t==seen:break
        seen=t
    assert len(tree)==n-1 and len(seen)==n
    rows=[]; spans=Counter(); small=Counter(); same=Counter()
    for cert in src['certificates']:
        arms=cert['arms'];word=cert['word'];assert len(arms)==3 and len(word)%2==0
        assert len({p[0] for p in arms})==len({p[-1] for p in arms})==1 and arms[0][0]!=arms[0][-1]
        assert all(len(p)>=2 and len(p)==len(set(p)) for p in arms)
        assert all(set(a[1:-1]).isdisjoint(b[1:-1]) for a,b in combinations(arms,2))
        paths=[list(zip(p,p[1:])) for p in arms]
        assert all(edge(u,v) in E for P in paths for u,v in P)
        assert all({edge(*e) for e in P}.isdisjoint({edge(*e) for e in Q}) for P,Q in combinations(paths,2))
        C=[[P.count((u,v))-P.count((v,u)) for u,v in chords] for P in paths]
        a=[v-w for v,w in zip(C[1],C[0])];b=[v-w for v,w in zip(C[2],C[0])]
        row=[a[x]*b[y]-a[y]*b[x] for x,y in combinations(range(len(chords)),2)]
        assert row==cert['wedge'];rows.append(row)
        states,end=physical(arms,word)
        assert end==(0,0,0) and len(states)==cert['length'] and len(states)>=4
        assert len(states)&(len(states)-1)==0
        spans[len(states)]+=1
        for (v,x,y,z),(u,i,j,k) in combinations(states,2):
            if v!=u:continue
            if (x,y)==(i,j):
                same[abs(z-k)]+=1;assert abs(z-k) in (1,2)
            else:
                small[gcd(i-x,j-y)]+=1
                assert abs(x-i) in (1,2) or abs(y-j) in (1,2)
    index,w=span(rows,1 if name=='A7' else 2)
    print(name,'edges',len(E),'cotree',len(chords),'physical lengths',dict(spans),
          'horizontal gcd',dict(small),'central gaps',dict(same),'row index',index,
          'nonzero coefficients',sum(map(len,w)),flush=True)
    return {'coefficients_for_basis_multiple':w,'basis_multiple':index}

if __name__=='__main__':
    out={name:check(name,s) for name,s in graphs.items()}
    (here/'2026-11-29_class2_integer_witnesses.json').write_text(json.dumps(out,indent=1))
