"""Construct the finite 11-position obstruction in Lean using 55 simple-edge
bits and eleven flags marking vertices adjacent beyond the prefix."""
from itertools import combinations
from pathlib import Path
from width3_hints import data
P=Path(__file__).parent
def bit(a,b):
    u,v=sorted((a,b))
    return v*(v-1)//2+u
def balanced(op,vs):
    if len(vs)==1:return vs[0]
    k=len(vs)//2
    return '('+balanced(op,vs[:k])+op+balanced(op,vs[k:])+')'
def output(n=11, external=True):
    bits=n*(n-1)//2+n
    path=P/f'Width{n}Bits.lean'
    _,hints=data()
    cycles=sorted({tuple(c) for c in hints.values() if max(c)<n})
    dense=[]
    for v in range(n):
        for x,y in combinations([w for w in range(n)if w!=v],2):
            mask=sum(1<<bit(v,w) for w in range(n)if w not in (x,y,v))
            if external:mask|=1<<((n*(n-1)//2)+v)
            dense.append(f'((b &&& {mask}) != 0)')
    masks={}
    width=[]
    for k in range(4,n+1):
        names=[]
        for i in range(k):
            mask=sum(1<<bit(i,j) for j in range(k,n))
            if external:mask|=1<<(n*(n-1)//2+i)
            if not mask:continue
            key=f'f{k}_{i}';masks[key]=mask
            names.append(key)
        for four in combinations(names,4):
            width.append('!'+balanced(' && ',list(four)))
    cycleMasks=[sum(1<<bit(a,cyc[(j+1)%len(cyc)]) for j,a in enumerate(cyc))for cyc in cycles]
    opens=['import Std.Tactic.BVDecide','namespace WidthPrefix',
       '/-- Low bits encode edges of the labelled simple graph, in triangular order.',
       'The last bits mark vertices that have a neighbor after the displayed prefix. -/',
       f'def degrees{n} (b : BitVec {bits}) : Bool :=',
       '  '+balanced(' && ',dense),
       f'def cuts{n} (b : BitVec {bits}) : Bool :=']
    for key,mask in masks.items():opens.append(f'  let {key} := (b &&& {mask}) != 0')
    opens+=['  '+(balanced(' && ',width) if width else 'true'),
       '/-- Each mask is the edge set of one explicitly checked four- or eight-cycle. -/',
       f'def witnesses{n} (b : BitVec {bits}) : Bool :=',
       '  '+balanced(' || ',[f'((b &&& {m}) == {m})'for m in cycleMasks]),
       'set_option maxRecDepth 20000 in','set_option maxHeartbeats 10000000 in',
       f'theorem obstruct{n} (b : BitVec {bits}) (d : degrees{n} b) (c : cuts{n} b) : witnesses{n} b := by',
       f'  unfold degrees{n} at d','  unfold cuts'+str(n)+' at c',f'  unfold witnesses{n}',
       '  bv_decide (config := { timeout := 60 })','end WidthPrefix']
    path.write_text('\n'.join(opens)+'\n',encoding='utf8')
    print(n,len(cycles),len(width),path.stat().st_size)
if __name__=='__main__':
    import sys
    n=int(sys.argv[1])if len(sys.argv)>1 else 11
    output(n,n==11)
