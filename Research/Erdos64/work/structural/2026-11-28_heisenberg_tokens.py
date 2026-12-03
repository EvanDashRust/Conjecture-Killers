"""Extract generator labels for the uniform and four finite 16-cycles."""
from pathlib import Path
import ast
import runpy

base=Path(__file__).resolve().parent
module=runpy.run_path(str(base/'2026-11-28_heisenberg_small.py'))

def tokens(path,m):
    return [module['neighbors'](v,m).index(path[(i+1)%16]) for i,v in enumerate(path)]

def small(p,q):
    def canon(v):
        x,y,k,t=v
        u,x=divmod(x,2);w,y=divmod(y,2)
        return x,y,(k-p*u-q*w)%2,t
    root=(0,0,0,0)
    def go(path,word):
        for g,v in enumerate(module['neighbors'](path[-1],2)):
            nxt=canon(v)
            if len(path)==16:
                if nxt==root:return word+[g]
            elif nxt not in path:
                found=go(path+[nxt],word+[g])
                if found:return found
    return go([root],[])

if __name__=='__main__':
    for l in (base/'2026-11-28_heisenberg.log').read_text().splitlines():
        if l.startswith('16 3 '):
            path=ast.literal_eval(l[5:]); free=runpy.run_path(str(base/'2026-11-28_heisenberg.py'))
            print('large', [free['moves'](v).index(path[(i+1)%16]) for i,v in enumerate(path)])
    for l in (base/'2026-11-28_heisenberg_small.log').read_text().splitlines():
        if ' template ' in l:
            m=int(l[0]); path=ast.literal_eval(l.split(' template ')[1]);print(m,tokens(path,m))
    for p in range(2):
        for q in range(2):print(p,q,small(p,q))
