"""Whole-patch flip bound versus maximum compatible matching on punctured Fano patches."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
LINES = [frozenset((p, (p+1)%7, (p+3)%7)) for p in range(7)]

def symmetries(vertices, edges):
    actions = []
    vset = set(vertices)
    for perm in permutations(range(7)):
        image = [frozenset(perm[v] for v in line) for line in LINES]
        if any(line not in LINES for line in image):
            continue
        auto = list(perm) + [7 + LINES.index(line) for line in image]
        if {auto[v] for v in vertices} != vset:
            continue
        p = [vertices.index(auto[v]) for v in vertices]
        q = [edges.index([p[a],p[b]]) for a,b in edges]
        actions.append((p,q))
    return actions

def orbits(patch):
    vertices, edges = patch['vertices'], patch['edges']
    actions = symmetries(vertices, edges)
    pool = {tuple(x) for x in patch['sample']}
    def apply(mask,perm):
        return sum(1<<perm[k] for k in range(len(perm)) if mask>>k&1)
    while pool:
        c,h = min(pool)
        orbit = set()
        for p,q in actions:
            new = apply(c,p)
            if new&1:
                new ^= (1<<len(p))-1
            orbit.add((new, apply(h,q)))
        assert orbit <= pool
        pool -= orbit
        yield c,h,len(orbit)

def physical(patch, col, heavy):
    colors = [col>>v&1 for v in range(len(patch['vertices']))]
    graph = [set() for _ in colors]
    marks = []
    for i,(a,b) in enumerate(patch['edges']):
        length = 2-(colors[a]^colors[b])+2*(heavy>>i&1)
        for _ in range(length-1):
            x = len(graph)
            graph[a].add(x)
            graph.append({a})
            colors.append(1-colors[a])
            marks.append(x)
            a=x
        assert colors[a]!=colors[b]
        graph[a].add(b)
        graph[b].add(a)
    return graph, colors, marks

def feasible(patch, col, heavy, exact=None, fringes=()):
    g, colors, marks = physical(patch,col,heavy)
    for branch,k in fringes:
        assert branch<len(patch['vertices']) and len(g[branch])<3
        v=branch
        for _ in range(k):
            u=len(g)
            g[v].add(u)
            g.append({v})
            colors.append(1-colors[v])
            marks.append(u)
            v=u
    boundary=sum((3 if v<len(patch['vertices']) else 2)-len(g[v]) for v in range(len(g)))
    target=max(0,(len(marks)-boundary+1)//2)
    mates=[(a,b) for a,b in combinations(marks,2) if colors[a]==colors[b] and not g[a]&g[b]]
    @cache
    def paths(src,dst):
        by_size = {}
        def visit(u, mask):
            if u==dst:
                by_size.setdefault(mask.bit_count(),set()).add(mask)
                return
            for v in g[u]:
                if not mask>>v&1:
                    visit(v,mask|(1<<v))
        visit(src,1<<src)
        return by_size
    def dyadic(a,b,c,d):
        X,Y=paths(*sorted((a,b))),paths(*sorted((c,d)))
        for n,xx in X.items():
            for m,yy in Y.items():
                if not ((n+m)&(n+m-1)) and any(not p&q for p in xx for q in yy):
                    return True
        return False
    compat=[0]*len(mates)
    for i,((a,b)) in enumerate(mates):
        for j in range(i):
            c,d=mates[j]
            if len({a,b,c,d})==4 and not(dyadic(a,c,b,d) or dyadic(a,d,b,c)):
                compat[i]|=1<<j
                compat[j]|=1<<i
    def find(pool,need):
        if need<=0:return []
        while pool.bit_count()>=need:
            bit=pool&-pool
            pool^=bit
            i=bit.bit_length()-1
            rest=find(pool&compat[i],need-1)
            if rest is not None:return [mates[i],*rest]
        return None
    pool=(1<<len(mates))-1
    witness=find(pool,target)
    if exact is not None:
        if witness is None:return None
        def extend(available,selection):
            if len(selection)>=target:
                example=exact(g,marks,len(patch['vertices']),selection)
                if example is not None:return example
            while len(selection)+available.bit_count()>=target and available:
                bit=available&-available
                available^=bit
                i=bit.bit_length()-1
                answer=extend(available&compat[i],[*selection,mates[i]])
                if answer is not None:return answer
            return None
        return extend(pool,[])
    result=dict(marks=len(marks),cut=boundary,need=target,admissible=len(mates),
                compatible_pairs=sum(p.bit_count() for p in compat)//2,passing=witness is not None)
    if witness is not None: result['witness']=witness
    return result

def main():
    patches=json.loads((HERE/'heawood_patch.json').read_text())
    for name in sys.argv[1:] or ['[0]','[0, 7]','[0, 1]']:
        patch=patches[name]
        result=[]
        counts=Counter()
        for c,h,weight in orbits(patch):
            row=feasible(patch,c,h)
            counts[row['passing']]+=weight
            result.append(dict(color=c,heavy=h,multiplicity=weight,**row))
        print(name, len(result),'representatives',dict(counts),flush=True)
        stem='heawood_mates_'+'_'.join(map(str,json.loads(name)))
        (HERE/(stem+'.json')).write_text(json.dumps(result,indent=1)+'\n')

if __name__=='__main__':main()
