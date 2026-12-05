"""Least physical type closure at carving width six, using the native enumerator."""
from collections import Counter, defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys
from width_five_exact_parts import isomorphic
from width_five_physical_banks import representatives
from exceptional_open_transition import read

def invariant(g):
    n,edges,ports=g
    nb=[[] for _ in range(n)]
    for u,v in edges: nb[u].append(v); nb[v].append(u)
    count=Counter(ports)
    colors=[(len(nb[i]),count[i]) for i in range(n)]
    history=[]
    while True:
        types=sorted(set(colors))
        histogram=Counter(colors)
        history.append(tuple((t,histogram[t]) for t in types))
        lut={k:i for i,k in enumerate(types)}
        ids=[lut[k] for k in colors]
        colors=[(ids[i],tuple(sorted(ids[v] for v in nb[i]))) for i in range(n)]
        if len(set(colors))==len(types): break
    return n,len(ports),tuple(history),tuple(sorted(colors))

def row(g):
    n,edges,tips=g
    return ' '.join(map(str,(len(tips),n,len(edges),*tips,*(z for e in edges for z in e))))

def main(exe,bank_path):
    parts=representatives()+[(1,(),(0,)*6)]
    index=defaultdict(list)
    for g in parts:index[invariant(g)].append(g)
    first=0
    with TemporaryDirectory() as tmp:
        raw=Path(tmp)/'joins.txt'
        while first<len(parts):
            Path(bank_path).write_text(''.join(row(g)+'\n' for g in parts),encoding='ascii')
            subprocess.run([exe,bank_path,raw,str(first)],check=True)
            first=len(parts)
            additions=Counter()
            for g in read(raw):
                variants=index[invariant(g)]
                if any(isomorphic(g,h) for h in variants): continue
                variants.append(g); parts.append(g); additions[len(g[2]),g[0]]+=1
                if not g[2]:
                    print('clean closed survivor',row(g),flush=True)
                    return
            print('types',len(parts),'new',sorted(additions.items()),flush=True)
        print('fixed point; no closed graph',Counter(len(g[2]) for g in parts),flush=True)

if __name__=='__main__':
    main(sys.argv[1],sys.argv[2])

