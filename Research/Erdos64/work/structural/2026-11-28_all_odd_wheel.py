"""Integer inconsistency certificates for real-spoke subdivisions.

For each possible parity pattern, add signed integer multiples of the equations
obtained from the even cycles.  A constant power of two obstructs every odd
prime divisor. All edge lengths are otherwise unrestricted.
"""
from fractions import Fraction
from itertools import product
from math import gcd, lcm
import json
from pathlib import Path

def circuits(edges):
    n=1+max(max(edge) for edge in edges)
    at=[[] for _ in range(n)]
    for e,(v,w) in enumerate(edges):
        at[v].append((w,e)); at[w].append((v,e))
    ans=[]
    for root in range(n):
        def visit(v,seen,es):
            for w,e in at[v]:
                if w == root and len(es)>=2 and es[0]<e: ans.append(es+[e])
                if w>root and w not in seen: visit(w,seen|{w},es+[e])
        visit(root,{root},[])
    return ans

def analyze(edges):
    cycles=circuits(edges)
    k=len(edges)-3
    answers=[]
    for bits in product(range(2),repeat=k):
        parity=[1,1,1]+list(bits)
        selected=[c for c in cycles if sum(parity[e] for e in c)%2==0]
        rows=[[Fraction(3+i in c) for i in range(k)]+[Fraction(sum(i<3 for i in c))]+
              [Fraction(i==j) for j in range(len(selected))] for i,c in enumerate(selected)]
        height=0
        for i in range(k):
            j=next((j for j in range(height,len(rows)) if rows[j][i]),None)
            if j is None: continue
            rows[j],rows[height]=rows[height],rows[j]
            pivot=rows[height]
            pivot[:]=[n/pivot[i] for n in pivot]
            for j,row in enumerate(rows):
                if j!=height and row[i]:
                    rows[j]=[a-row[i]*b for a,b in zip(row,pivot)]
            height+=1
        cs=[]
        for row in rows[height:]:
            if not row[k]: continue
            d=lcm(*(v.denominator for v in row))
            cs.append([int(v*d) for v in row[k:]])
        det=gcd(*(a[0] for a in cs))
        assert det and det&(det-1)==0,(bits,det)
        answers.append((bits,det,selected,cs))
    return cycles,answers

def bezout(a,b):
    if not b: return (abs(a),1 if a>0 else -1,0)
    d,x,y=bezout(b,a%b)
    return d,y,x-a//b*y

def small_witness(cycles,ps):
    ans=[]
    for parity,det,selected,rows in ps:
        comb=[0]*(len(selected)+1)
        for row in sorted(rows,key=lambda row:abs(row[0])):
            _,u,v=bezout(comb[0],row[0])
            comb=[u*x+v*y for x,y in zip(comb,row)]
            if comb[0] and comb[0]&(comb[0]-1)==0: break
        assert comb[0] and comb[0]&(comb[0]-1)==0
        cert=[(cycles.index(c),w) for c,w in zip(selected,comb[1:]) if w]
        ans.append(dict(mask=sum(n<<i for i,n in enumerate(parity)),constant=comb[0],combination=cert))
    return ans

graphs={'biclique':[(i,j) for i in range(3) for j in range(3,6)],
        'wheel':[(0,1),(0,2),(0,3),(0,4),(1,4),(4,2),(2,3),(3,1)]}
if __name__=='__main__':
    out={}
    for name,edges in graphs.items():
        cycles,rows=analyze(edges)
        w=small_witness(cycles,rows)
        print(name,len(w),sorted(set(z['constant'] for z in w)))
        out[name]=dict(edges=edges, cycles=cycles, certificates=w)
    path=Path(__file__).with_name('2026-11-28_all_odd_wheel_certificates.json')
    path.write_text(json.dumps(out,separators=(',',':')))
