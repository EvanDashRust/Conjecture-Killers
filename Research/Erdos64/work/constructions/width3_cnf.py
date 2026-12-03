"""Encode the 11-vertex width-three prefix obstruction as a small DIMACS formula."""
from itertools import combinations
from pathlib import Path
from subprocess import run
from width3_hints import data
HERE=Path(__file__).parent
N=11
def edge(x,y):
    a,b=sorted((x,y))
    assert a<b
    return 1+b*(b-1)//2+a
def flag(i):return 56+i
def active(k,i):return 67+k*(k-1)//2+i
def make():
    deg=[];width=[];cycles=[]
    for i in range(N):
        others=[v for v in range(N)if v!=i]
        for x,y in combinations(others,2):
            deg.append([flag(i)]+[edge(i,v)for v in others if v not in (x,y)])
    for k in range(4,N+1):
        for i in range(k):
            width.append([-flag(i),active(k,i)])
            for j in range(k,N):width.append([-edge(i,j),active(k,i)])
        for vs in combinations(range(k),4):width.append([-active(k,i)for i in vs])
    _,hints=data()
    for c in sorted(set(hints.values())):
        assert len(set(c))==len(c)and len(c)in(4,8)
        cycles.append([-edge(v,c[(j+1)%len(c)]) for j,v in enumerate(c)])
    allrows=deg+width+cycles
    file=HERE/'width11.cnf'
    file.write_text(f'p cnf {max(abs(x)for row in allrows for x in row)} {len(allrows)}\n'+
               ''.join(' '.join(map(str,row))+' 0\n'for row in allrows),encoding='ascii')
    program=Path.home()/'.elan/toolchains/leanprover--lean4---v4.33.1/bin/cadical.exe'
    out=run([str(program),'--quiet','--lrat','--no-binary',str(file),str(HERE/'width11.lrat')],capture_output=True,text=True)
    print('DIMACS',len(deg),len(width),len(cycles),'solver result',out.returncode,out.stdout.strip(),flush=True)
    assert out.returncode==20
    return deg,width,cycles
if __name__=='__main__':make()
