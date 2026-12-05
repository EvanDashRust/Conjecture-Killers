"""Use the exact clean width-six types as side branches along a terminal route."""
from collections import Counter,defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys

from exceptional_open_transition import read
from width_five_exact_parts import isomorphic
from six_port_type_closure import invariant,row

def main(exe,ordinary_path,saved):
    parts=list(read(ordinary_path))
    n=len(parts)
    parts.append((1,(),(0,0)))
    index=defaultdict(list)
    index[invariant(parts[-1])].append(parts[-1])
    first=n
    with TemporaryDirectory() as tmp:
        raw=Path(tmp)/'partial.txt'
        while first<len(parts):
            Path(saved).write_text(''.join(row(g)+'\n' for g in parts),encoding='ascii')
            nr=len(parts)
            subprocess.run([exe,saved,str(raw),str(first),str(n)],check=True)
            for g in read(raw):
                variants=index[invariant(g)]
                if any(isomorphic(g,h) for h in variants): continue
                parts.append(g); variants.append(g)
            first=nr
            print('ordinary',n,'one-defect types',len(parts)-n,'orders up to',max(g[0] for g in parts[n:]),flush=True)
        audit_root(parts[n:])

def audit_root(defects):
    print('one-defect census',dict(sorted(Counter(len(g[2]) for g in defects).items())),flush=True)
    small=[g for g in defects if len(g[2])<=2]
    assert small==[(1,(),(0,0))]
    print('only body at boundary two is a singleton with coincident sockets; no simple root restoration',flush=True)

if __name__=='__main__':
    if sys.argv[1]=='--root':
        ordinary=list(read(sys.argv[2]))
        combined=list(read(sys.argv[3]))
        assert combined[:len(ordinary)]==ordinary
        audit_root(combined[len(ordinary):])
    else: main(*sys.argv[1:])

