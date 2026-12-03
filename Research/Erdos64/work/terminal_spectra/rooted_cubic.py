"""Construct a literal cubic graph with a rooted dyadic in two very different maximum cuts."""
from collections import Counter
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
D=64


def terminal_path(edges,mask,a,b,length):
    adj=[[] for _ in range(40)]
    for u,v in edges:
        if (mask>>u ^ mask>>v)&1:
            adj[u].append(v)
            adj[v].append(u)
    def visit(walk):
        if walk[-1]==b:
            return walk if len(walk)==length+1 else None
        if len(walk)>length:
            return None
        for v in sorted(adj[walk[-1]]):
            if v not in walk:
                found=visit(walk+[v])
                if found:
                    return found
    path=visit([a])
    assert path
    return path


def main():
    base=json.loads((HERE.parent/'physical_dichotomy'/'completion_results.json').read_text())[-1]['result']
    a,b=base['M'][0]
    cap=[tuple(e) for e in base['T']+base['M'] if e!=[a,b]]
    rows=json.loads((HERE/'hard_cap_menus.json').read_text())
    masks=[next(r['color'] for r in rows if not r['deleted'] and r['opposite']==s) for s in (0,1)]
    cols=[]
    for pattern in ([0,1,0,1,0],[0,1,0,0,1]):
        cols.append(list(pattern)+[1-x for x in pattern])
    cols.append(cols[0][:])
    cols[2][9]^=1
    switches={1,3,5}
    edges=[(5*j+i,5*j+(i+1)%5) for j in range(2) for i in range(5)]
    wires=[]
    for i in range(5):
        start=len(cols[0])
        W=[i]+list(range(start,start+D))+[i+5]
        wires.append(W)
        edges.extend(zip(W,W[1:]))
        for ix,col in enumerate(cols):
            for j in range(1,D+1):
                col.append(col[W[j-1]]^int(not(ix==2 and i==4 and j-1 in switches)))
            assert col[W[-2]]!=col[W[-1]]
    gadgets={}
    for i,W in enumerate(wires):
        for j in range(1,D+1,2):
            u,v=W[j:j+2]
            start=len(cols[0])
            gadgets[i,j]=start
            edges.extend((start+x,start+y) for x,y in cap)
            edges.extend(((u,start+a),(start+b,v)))
            for col,mask in zip(cols,(*masks,masks[0])):
                flip=1^col[u]^((mask>>a)&1)
                col.extend(((mask>>s)&1)^flip for s in range(40))
    paths={(c,length):terminal_path(cap,masks[c],a,b,length)
           for c,lengths in enumerate(((6,14,16,30,38),(29,31))) for length in lengths}
    cycles=[]
    for idx,lengths in ((0,[14]*6+[16]*2),(1,[29]*2+[31]*2),(0,[30]*4),(0,[38]*3+[6])):
        ring=[0,4]
        W=wires[4]
        for j in range(len(W)-1):
            if j%2 and j//2<len(lengths):
                ring.extend(gadgets[4,j]+s for s in paths[idx,lengths[j//2]])
            ring.append(W[j+1])
        ring.append(5)
        ring.extend(reversed(wires[0][1:-1]))
        assert len(ring)==len(set(ring))==4*D
        cycles.append(ring)
    physical={tuple(sorted(e)) for e in edges}
    assert len(edges)==len(physical) and set(Counter(x for e in edges for x in e).values())=={3}
    for c, C, expected in zip((0,1,0,2),cycles,(10,0,6,2)):
        col=cols[c]
        pairs=list(zip(C,C[1:]+C[:1]))
        assert all(tuple(sorted(e)) in physical for e in pairs)
        assert sum(col[u]==col[v] for u,v in edges)==1602
        assert sum(col[u]==col[v] for u,v in pairs)==expected
    result=dict(n=len(cols[0]),edges=sorted(physical),root=[0,4],spacing=D,
                wires=wires,cap_masks=masks,colors=cols[:2],dyadic_cycles=cycles[:2],minimum_rooted_cycle=cycles[2],
                alternate_hard_colors=cols[2],alternate_hard_cycle=cycles[3])
    (HERE/'rooted_cubic_6730.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    print('order',result['n'],'edges',len(physical),'optimal defects 1602, rooted C256 mate counts 10, 0, 6 and 2')


if __name__=='__main__':
    main()
