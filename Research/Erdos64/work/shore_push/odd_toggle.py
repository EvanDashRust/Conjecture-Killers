"""Test simultaneous odd length changes by the symmetric difference of edges."""
from itertools import combinations
from collections import Counter
from pathlib import Path
import subprocess
import sys

here=Path(__file__).resolve().parent
from tangled_patches import nauty,code_graph


def circuits(adj):
    edges=[(x,y) for x,row in enumerate(adj) for y in sorted(row) if x<y]
    edge_bits={e:1<<i for i,e in enumerate(edges)}
    arcs=[[(w,edge_bits[tuple(sorted((v,w)))]) for w in sorted(row)] for v,row in enumerate(adj)]
    cycles={}
    for root in range(len(adj)):
        def visit(v,sites,mask,first):
            for w,bit in arcs[v]:
                if w==root and v>first:
                    cycles[mask|bit]=sites
                if w>root and not sites>>w&1:
                    visit(w,sites|1<<w,mask|bit,first if v!=root else w)
        visit(root,1<<root,0,len(adj))
    return edges,cycles


def toggle_test(adj,only_edge=None,lines=False):
    edges,cycles=circuits(adj)
    odds=[(k,v) for k,v in cycles.items() if k.bit_count()%2]
    pairs=[(a,b,sa|sb) for (a,sa),(b,sb) in combinations(odds,2) if sa&sb==0]
    counts=Counter(); sample={}
    for i,(u,v) in enumerate(edges):
        if only_edge and (u,v)!=only_edge:continue
        allowed=[(a,b) for a,b,sites in pairs if not sites&(1<<u|1<<v)]
        if not allowed:continue
        marked=[m for m in cycles if m>>i&1]
        available={}
        successes=0
        for a,b in allowed:
            if a not in available:
                available[a]=[m for m in marked if m^a in cycles]
            f=next((m for m in available[a] if m^b in cycles and m^a^b in cycles),0)
            if f:
                successes+=1
                if lines and 'yes' not in sample:
                    sample['yes']=(u,v,a,b,f,[(f^x).bit_count()-1 for x in (0,a,b,a^b)])
            elif lines and 'no' not in sample:
                sample['no']=(u,v,a,b)
        counts['edges']+=1
        counts['pairs']+=len(allowed)
        counts['pair_fail']+=len(allowed)-successes
        counts['every_pair_fails']+=not successes
        if not successes:
            sample['all_fail']=(u,v,len(allowed))
            break
    return counts,sample


def connected_after_two(adj):
    for a,b in combinations(range(len(adj)),2):
        left=set(range(len(adj)))-{a,b}
        stack=[left.pop()]
        while stack:
            for w in adj[stack.pop()]&left:
                left.remove(w);stack.append(w)
        if left:return False
    return True


def scan(n,squarefree):
    counts=Counter();first={}
    for raw in subprocess.check_output(nauty()+['-q','-C'+('f' if squarefree else ''),
                                               '-d3','-D3',str(n)]).splitlines():
        adj=code_graph(raw.decode())
        if not connected_after_two(adj):continue
        result,sample=toggle_test(adj,lines=True)
        counts.update(result);counts['graphs']+=1
        for k,x in sample.items():first.setdefault(k,(raw.decode(),x))
        if 'all_fail' in sample:break
    print(n,'squarefree',squarefree,dict(counts),first,flush=True)


if __name__=='__main__':
    if '--nested' in sys.argv:
        from nested_odd_rails import adj,s,t
        print(toggle_test(adj,(s,t),True))
    else:
        for value in sys.argv[1:]:
            if value.isdigit():scan(int(value),'--sq' in sys.argv)
