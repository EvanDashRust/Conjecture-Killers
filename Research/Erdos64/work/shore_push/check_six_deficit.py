"""Projective-line restriction for 14+14 and 15+15 eight-deficit cores."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import os
import subprocess
import sys


def bits(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask^=bit


def domains(m):
    points=range(1,m+1)
    lines=[(1<<x)|(1<<y)|(1<<(x^y)) for x,y in combinations(points,2)
           if y<x^y<=m]
    return points,lines


def eight(four):
    a,*rest=four
    for b,c,d in permutations(rest):
        common=(a&b,b&c,c&d,d&a)
        if all(common) and len(set(common))==4:
            return True
    return False


def check(m):
    points,lines=domains(m)
    bad={}
    for four in combinations(range(len(lines)),4):
        if eight([lines[i] for i in four]):
            for j in four:
                key=tuple(x for x in four if x!=j)
                bad[key]=bad.get(key,0)|(1<<j)
    # Independently construct the bad four-line sets from four ordered points.
    join={tuple(sorted((u,v))):i for i,row in enumerate(lines)
          for u,v in combinations(bits(row),2)}
    ordered_points=set()
    for seq in permutations(points,4):
        cycle=tuple(join.get(tuple(sorted((u,v))),-1) for u,v in zip(seq,seq[1:]+seq[:1]))
        if -1 not in cycle and len(set(cycle))==4:
            ordered_points.add(tuple(sorted(cycle)))
    assert ordered_points=={tuple(sorted(key+(j,))) for key,mask in bad.items() for j in bits(mask)}
    passing=Counter(); levels=Counter()
    incidence=[0]*(m+1)
    through=[sum(1<<i for i,L in enumerate(lines) if L>>v&1) for v in range(m+1)]

    def search(chosen,allowed):
        levels[len(chosen)]+=1
        needed=m-4-len(chosen)
        if not needed:
            passing['lines']+=1
            return
        while allowed.bit_count()>=needed:
            bit=allowed&-allowed
            allowed^=bit; i=bit.bit_length()-1
            next_mask=allowed
            for p,q in combinations(chosen,2):
                next_mask &= ~bad.get((p,q,i),0)
            for v in bits(lines[i]):
                incidence[v]+=1
                if incidence[v]==3:next_mask &= ~through[v]
            search(chosen+(i,),next_mask)
            for v in bits(lines[i]):incidence[v]-=1

    for v in bits(lines[0]):incidence[v]=1
    search((0,),((1<<len(lines))-1)^1)
    print(m,len(lines),dict(sorted(levels.items())),dict(passing),flush=True)
    assert not passing['lines']


def six():
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'constructions'))
    from fused import code_graph, dyadic
    if os.name=='nt':
        home='/tmp/erdos64-reviewer/tool/usr'
        cli=['wsl.exe','-d','TheoremFactory-Checker','--','env',
             f'LD_LIBRARY_PATH={home}/lib/x86_64-linux-gnu:{home}/lib',home+'/bin/nauty-geng']
    else:
        cli=[os.environ.get('ERDOS_NAUTY_BIN','nauty-geng')]
    for m,expected in zip(range(3,8),(1,1,2,5,20)):
        edges=3*m-3
        cmd=cli+['-q','-cbf','-d2','-D3',str(2*m),f'{edges}:{edges}']
        graphs=subprocess.check_output(cmd).splitlines()
        clean=[raw.decode() for raw in graphs if dyadic(code_graph(raw.decode())) is None]
        assert len(graphs)==expected and len(clean)==(m<=4)
        print('class size, square-free candidates, survivors',m,len(graphs),clean)


if __name__=='__main__':
    if '--six' in sys.argv:six()
    for m in (14,15):check(m)
