"""Look for five-valent rotation systems obstructing a clean minimum-degree-three subgraph.

Each vertex chooses one of the twelve undirected cyclic orders on its five
neighbors. The builder tries to cover every nonempty minimum-degree-three
subgraph by a surviving turning cycle. The separator finds such a subgraph
with no currently turning cycle and gives it back as a new covering clause.
"""
from itertools import combinations,permutations
from collections import Counter
from pathlib import Path
import json,subprocess,sys
HERE=Path(__file__).parent
CADICAL=next((Path.home()/'.elan/toolchains').glob('leanprover--lean4---v4.33.1/bin/cadical.exe'))


def solve(clauses,size,name):
    file=HERE/(name+'.cnf')
    file.write_text(f'p cnf {size} {len(clauses)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in clauses),encoding='ascii')
    result=subprocess.run([str(CADICAL),'-q',str(file)],capture_output=True,text=True)
    if result.returncode==20:return None
    assert result.returncode==10,(result.returncode,result.stdout,result.stderr)
    return {int(x) for line in result.stdout.splitlines()if line.startswith('v ')for x in line[2:].split()if int(x)>0}


def list_cycles(g,dyadic):
    out=[]
    for r in range(len(g)):
        def visit(v,path):
            if len(path)>=3 and r in g[v] and path[1]<v and (not dyadic or len(path)&(len(path)-1)==0):
                out.append(tuple(path))
            if len(path)==len(g):return
            for w in g[v]:
                if w>r and w not in path:visit(w,path+(w,))
        visit(r,(r,))
    return out


def graphs(name):
    if name=='doubleK44':
        return [{(i//8)*8+j for j in range(8) if (i%8<4)!=(j<4)}|{i^8}for i in range(16)]
    if name=='doubleK5':
        return [((set(range(5))-{v})|{v+5} if v<5 else (set(range(5,10))-{v})|{v-5})
                for v in range(10)]
    if name.startswith('K')and ',' not in name:
        n=int(name[1:]);return [set(range(n))-{v}for v in range(n)]
    if name.startswith('K')and ',' in name:
        a,b=map(int,name[1:].split(','))
        return [set(range(a,a+b)if v<a else range(a))for v in range(a+b)]
    if name.startswith('c8'):
        n=8;missing={'c8':(8,),'c8_35':(3,5),'c8_44':(4,4)}[name];base=0
        g=[set(range(n))-{v}for v in range(n)]
        for k in missing:
            for i in range(k):
                x=base+i;y=base+(i+1)%k;g[x].discard(y);g[y].discard(x)
            base+=k
        return g
    return [set(row)for row in json.loads(Path(name).read_text())]


def main(g,dyadic,tag,iterations):
    n=len(g);edges=[(v,w)for v in range(n)for w in g[v]if v<w]
    eid={e:i+1 for i,e in enumerate(edges)}
    cs=list_cycles(g,dyadic)
    masks=[sum(1<<(eid[tuple(sorted((u,c[j-1])))]-1)for j,u in enumerate(c))for c in cs]
    orders=[]
    for row in g:
        a,*rest=sorted(row)
        orders.append([(a,)+p for p in permutations(rest)if p[0]<p[-1]])
    assert all(len(z)==12 for z in orders)
    def rv(v,i):return 1+12*v+i
    def cv(j):return 1+12*n+j
    pos=12*n+len(cs)
    formula=[]
    for v in range(n):
        o=[rv(v,i)for i in range(12)]
        formula.append(o);formula.extend([-a,-b] for a,b in combinations(o,2))
    for j,c in enumerate(cs):
        for i,v in enumerate(c):
            u,w=c[i-1],c[(i+1)%len(c)]
            allowed=[rv(v,t) for t,o in enumerate(orders[v]) if (o.index(u)-o.index(w))%5 in (1,4)]
            formula.append([-cv(j),*allowed])
    # Every K4 is an independently viable subgraph.
    for vs in combinations(range(n),4):
        if all(v in g[u] for u,v in combinations(vs,2)):
            formula.append([cv(i) for i,c in enumerate(cs)if set(c)<=set(vs)])
    eforms=[[i+1 for i in range(len(edges))]]
    for v,row in enumerate(g):
        incident=[eid[tuple(sorted((v,w)))]for w in row]
        for a in incident:
            others=[j for j in incident if j!=a]
            for ignored in others:
                eforms.append([-a]+[e for e in others if e!=ignored])
    for it in range(iterations):
        rot=solve(formula,pos,tag+'_rot')
        if rot is None:
            print('NO OBSTRUCTING ROTATION',tag,it,len(cs),flush=True);return
        order=[os[next(i for i in range(12)if rv(v,i)in rot)]for v,os in enumerate(orders)]
        turning=[i for i,c in enumerate(cs) if all((order[v].index(c[j-1])-order[v].index(c[(j+1)%len(c)]))%5 in (1,4)for j,v in enumerate(c))]
        blocks=[[-(j+1) for j in range(len(edges))if masks[i]>>j&1]for i in turning]
        valid=solve(eforms+blocks,len(edges),tag+'_sub')
        if valid is None:
            path=HERE/(tag+'_witness.json');path.write_text(json.dumps(order),encoding='ascii')
            print('OBSTRUCTION',tag,it,'turning',len(turning),'lengths',Counter(len(cs[i])for i in turning),'file',path.name,flush=True);return
        bits=sum(1<<(v-1)for v in valid)
        # Make the blocking graph inclusion-minimal by dropping selected
        # vertices/edges and peeling its degree-two remainder.
        def core(m):
            while True:
                d=[0]*n
                for j,(u,v)in enumerate(edges):
                    if m>>j&1:d[u]+=1;d[v]+=1
                after=sum(1<<j for j,(u,v)in enumerate(edges)if m>>j&1 and d[u]>=3 and d[v]>=3)
                if after==m:return m
                m=after
        for j in range(len(edges)):
            smaller=core(bits&~(1<<j))
            if smaller:bits=smaller
        clause=[cv(i) for i,m in enumerate(masks)if m&~bits==0]
        formula.append(clause)
        if it%25==0:print('round',it,'cycles',len(cs),'turning',len(turning),'new clause',len(clause),flush=True)
    print('BUDGET LIMITED',flush=True)


if __name__=='__main__':
    name,mode=sys.argv[1:3]
    main(graphs(name),mode=='dyadic','rot_'+Path(name).stem.replace(',','_')+'_'+mode,
         int(sys.argv[3]) if len(sys.argv)>3 else 1000)
