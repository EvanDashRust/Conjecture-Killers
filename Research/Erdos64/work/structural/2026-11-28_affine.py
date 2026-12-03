"""Analyze translations that can collapse a two-layer witness in a cyclic affine Haar action.

The graph on Z_n×{0,1} joins left x to right x, x+1, and kx+c. In each
translation of the starting point only the effective offset t=c+(k−1)x
changes; the other quantities are fixed.
"""
def templates():
    return [
      [0,1,0,1,2,0,1,2,1,0,1,0,2,1,0,2],
      [0,1,2,0,1,0,1,2,1,0,2,1,0,1,0,2],
      [0,1,0,1,2,0,1,2],
      [0,1,0,1,2,1,0,2],
    ]

def traj(word):
    p=q=j=0
    path=[]
    for i,op in enumerate(word):
        t=i%2;s=1-2*t
        path.append((p,q,j,t))
        if op==1:
            if j==0:p+=s
            else:q+=s
        if op==2:j+=s
    return path,(p,q,j)

def cross(path):
    return {(p-b,q,-a) for p,q,j,t in path for a,b,k,u in path if j==0 and k==1 and t==u}

def intra(path):
    from itertools import combinations
    return {(p-a,q-b) for (p,q,j,t),(a,b,k,u) in combinations(path,2) if j==k and t==u}

def finite(n,k,c):
    adj=[set() for _ in range(2*n)]
    for x in range(n):
        for v in [x,(x+1)%n,(k*x+c)%n]:
            adj[2*x].add(2*v+1);adj[2*v+1].add(2*x)
    assert all(len(a)==3 for a in adj)
    def has(q):
        def visit(path):
            if len(path)==q:return path[0] in adj[path[-1]]
            return any(visit(path+[v]) for v in adj[path[-1]] if v>path[0] and v not in path)
        return any(visit([x]) for x in range(2*n))
    return tuple(q for q in [4,8,16] if q<=2*n and has(q))

if __name__=='__main__':
    for w in templates():
        path,end=traj(w);bad=cross(path)
        print('word',w,'end',end,'same-layer',sorted(intra(path)),'possible vertical',len(bad))
        print('vertical offsets',sorted(bad))
        for d in range(3,11):
            print(d, {t:sum(sum(v)%d==t for v in bad) for t in range(2,d)})
    from math import gcd
    tested=0
    for n in range(3,19):
        for k in range(1,n):
            if gcd(k,n)!=1:continue
            d=gcd(k-1,n)
            for c in range(n):
                if c%d<2:continue
                assert finite(n,k,c);tested+=1
    print('small-parameter triples checked',tested)
    for n in range(13,90):
        for c in range(2,n):
            if finite(n,1,c)==(16,):
                print('sharp example',n,1,c);quit()
