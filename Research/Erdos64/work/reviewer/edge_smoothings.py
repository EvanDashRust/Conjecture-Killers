"""Test an edge-smoothing induction using subdivided 4-terminal trees."""
from itertools import product
from rotations import dyadic

MATCHES=(((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))

def coefficients(extra):
    g=[[] for _ in range(8)]
    fixed=[(0,4),(1,4),(2,5),(3,5),(4,5)]
    for i,(a,b) in enumerate(fixed+extra):
        g[a].append((b,i))
        g[b].append((a,i))
    forms=[]
    def dfs(root,path,weights):
        u=path[-1]
        for v,i in g[u]:
            if v==root and len(path)>2 and path[1]<path[-1]:
                edges=weights+[i]
                forms.append(([i for i in edges if i<5],sum(i>=5 for i in edges)))
            elif v>root and v not in path:
                dfs(root,path+[v],weights+[i])
    for v in range(8): dfs(v,[v],[])
    return forms

def values(forms,weights):
    return sorted({a+sum(weights[i] for i in indices) for indices,a in forms})

def main():
    smooth=[coefficients(list(p)) for p in MATCHES]
    for pairs in MATCHES[:2]:
        extra=[(6,v) for v in pairs[0]]+[(7,v) for v in pairs[1]]+[(6,7)]
        central=coefficients(extra)
        for weights in product(range(1,10), repeat=5):
            if any(map(dyadic,values(central,weights))): continue
            vs=[values(f,weights) for f in smooth]
            if all(any(map(dyadic,lens)) for lens in vs):
                print("W split 01|23, central split", pairs, "lengths",weights,
                      "original",values(central,weights),"three smoothings",vs)
                break
        else:
            print("no example")

if __name__=="__main__":
    main()
