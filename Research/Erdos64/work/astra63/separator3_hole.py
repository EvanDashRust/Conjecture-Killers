"""One uncontrolled three-terminal component travelling through ordinary width-three bags."""
from itertools import permutations,combinations,product
from collections import Counter
import separator3_language as g
import separator3_physical as f

def moves(s,regular):
    B=(0,1,2)
    for p in g.orient(s):
        for q in regular:
            x=g.derive((B,B),(p,q),(),False)
            if x: yield x,("parallel",q)
    slots=tuple(tuple(v for v in range(4) if v!=k) for k in range(3))
    # By symmetry take the distinguished child at slot 0; the other two may be permuted.
    for n in range(3):
        ps=slots[:1+n]
        for mask in range(8):
            E=tuple((v,3) for v in range(3) if mask>>v&1)
            opts=[[p for p in (g.orient(s) if i==0 else regular) if not any(f.bad_edge(p,S,*edge) for edge in E)] for i,S in enumerate(ps)]
            for ss in product(*opts):
                if any(f.pair_fails(ss[i],ps[i],ss[j],ps[j]) for i,j in combinations(range(len(ps)),2)):continue
                x=g.derive(ps,ss,E)
                if x:yield x,(tuple(ss),E)
def explore(depth):
    g.D=16
    reg=f.read_states()
    opts=sorted({p for s in reg for p in g.orient(s)})
    current={((3,3,3),(0,)*6)}
    history={}
    for i in range(depth):
        nxt=set()
        total=0
        for s in sorted(current):
            for x,move in moves(s,opts):
                total+=1
                if any(g.dominates(p,x) for p in opts):continue
                history.setdefault(x,(s,move))
                if any(g.dominates(p,x) for q in nxt for p in g.orient(q)):continue
                nxt.difference_update([q for q in nxt if any(g.dominates(p,q) for p in g.orient(x))])
                nxt.add(x)
        print("hole depth",i+1,"parents",len(current),"moves",total,"outside catalogue",len(nxt),flush=True)
        if not nxt or current==nxt:break
        current=nxt
    print("surviving examples",sorted(nxt)[:2])
    return nxt
if __name__=="__main__":
    import sys
    explore(int(sys.argv[1]) if len(sys.argv)>1 else 10)
