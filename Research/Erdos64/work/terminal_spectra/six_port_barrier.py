"""Explicit subcubic two-connected crossing shore with unsynchronized exact path lengths."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def main():
    names=['X1','X2','X0','Y1','Y2','Y0']
    stem=[6,2,2,1,1,1]
    edges=[]
    def add(u,v,length,mate=False):
        assert u!=v and length>0
        edges.append(dict(ends=[u,v],length=length,mate=mate))
    def tree(i,h):
        return names[i]+'_'+str(h)
    routes={}
    for i in range(6):
        used={j for k in range(8,13) for j in (k,k//2,k//4,k//8)}
        for h in sorted(used-{1}):
            add(tree(i,h),tree(i,h//2),6)
        add(names[i],tree(i,1),stem[i])
    for i,j in combinations(range(6),2):
        opposite=(i<3)!=(j<3)
        low=36+stem[i]+stem[j]
        k=2
        while (1<<k)-int(opposite)<=low or ((1<<k)-int(opposite)-low)%6:
            k+=1
        length=(1<<k)-int(opposite)
        left=8+[z for z in range(6) if z!=i].index(j)
        right=8+[z for z in range(6) if z!=j].index(i)
        add(tree(i,left),tree(j,right),length-low)
        routes[i,j]=length
    add(names[0],names[1],1,True)
    add(names[3],names[4],1,True)
    def order():
        return len({v for e in edges for v in e['ends']})+sum(e['length']-1 for e in edges)
    assert routes[1,5]==63
    first=order()
    pivot=1<<(first+64).bit_length()+1
    assert pivot//2>first+64
    add(names[2],names[0],pivot-64)
    bounds=[]
    for i,other in ((1,0),(3,1),(4,2),(5,3)):
        n=order()
        p=1<<n.bit_length()
        length=p+int(i>=3)
        assert p>n and length+n-1<2*p
        target=tree(other,8)
        add(names[i],target,length)
        bounds.append(dict(prior_order=n,ear=length))
    deg=Counter(v for e in edges for v in e['ends'])
    assert max(deg.values())==3
    assert all(sum(s in e['ends'] and not e['mate'] for e in edges)==2 for s in names)
    out=dict(ports=names,edges=edges,ordinary_paths={names[i]+'-'+names[j]:v for (i,j),v in routes.items()},
        initial_physical_order=first,physical_order=order(),exact_one_mate_length=pivot,
        long_ear_steps=bounds,expansion='Each listed edge is a path of the stated length, with private internal vertices.')
    (HERE/'six_port_barrier.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print('physical order',order(),'compressed edges',len(edges),'one-mate path',pivot)


if __name__=='__main__':
    main()
