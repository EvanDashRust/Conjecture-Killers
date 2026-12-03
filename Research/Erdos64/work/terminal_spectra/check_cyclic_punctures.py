"""Certify degree three by literal lifted circuits and translation counts."""
import ctypes as ct
from collections import Counter
from itertools import combinations_with_replacement, permutations
import json
import os
from pathlib import Path
import subprocess
import tempfile


HERE=Path(__file__).resolve().parent
ZERO=(0,)*8


def geometry():
    edges=[(p,n+7) for p in range(1,8) for n in range(1,8) if not (p&n).bit_count()%2]
    adj=[[] for _ in range(15)]
    for u,v in edges:adj[u].append(v);adj[v].append(u)
    seen={1};todo=[1];tree=set()
    for v in todo:
        for w in adj[v]:
            if w not in seen:
                tree.add(tuple(sorted((v,w))));seen.add(w);todo.append(w)
    chords=[e for e in edges if e not in tree]
    assert len(seen)==14 and len(chords)==8
    return edges,adj,chords


def triple_orbits(edges):
    # Certify each symmetry is an actual graph automorphism before its use.
    perms=[]
    for i,j,k in permutations(range(1,8),3):
        if i^j==k:continue
        pts=[(i if v&1 else 0)^(j if v&2 else 0)^(k if v&4 else 0) for v in range(8)]
        ns=[]
        for n in range(1,8):
            image={pts[v] for v in range(1,8) if (v,n+7) in edges}
            w,=[w for w in range(1,8) if {v for v in range(1,8) if (v,w+7) in edges}==image]
            ns.append(w+7)
        perm=pts+ns
        perms.extend([perm,[0]+[(v-7 if v>7 else v+7) for v in perm[1:]]])
    for f in perms:
        assert {tuple(sorted((f[u],f[v]))) for u,v in edges}==set(edges)
    return sorted({min(tuple(sorted(f[v] for v in q)) for f in perms)
                   for q in combinations_with_replacement(range(1,15),3)})


def words(adj,length):
    def canonical(r):
        rev=r[::-1]
        return min(p[i:]+p[:i] for p in (r,rev) for i,v in enumerate(p) if v==r[0])
    result=set()
    for s in range(1,15):
        def visit(seq):
            if len(seq)==length:
                if s in adj[seq[-1]] and seq[-1]!=seq[1] and seq[-2]!=s:
                    result.add(canonical(tuple(seq)))
                return
            for w in adj[seq[-1]]:
                if w>=s and (len(seq)==1 or w!=seq[-2]):visit(seq+[w])
        visit([s])
    return result


def prepare():
    edges,adj,chords=geometry();reps=triple_orbits(edges)
    forms={}; rows=[]
    def ident(v):
        v=min(v,tuple(-a for a in v))
        return forms.setdefault(v,len(forms))
    ident(ZERO)
    for length in (8,16):
        circuits=sorted(words(adj,length))
        if length==8:assert len(circuits)==21
        level=[]
        for c in circuits:
            prefixes=[];v=[0]*8
            for a,b in zip(c,c[1:]+c[:1]):
                e=tuple(sorted((a,b)));assert e in edges
                prefixes.append(tuple(v))
                if e in chords:v[chords.index(e)]+=1 if a<b else -1
            gaps={ident(tuple(y-x for x,y in zip(prefixes[i],prefixes[j])))
                  for j in range(length) for i in range(j) if c[i]==c[j]}
            if 0 in gaps:continue
            vols=(ident(tuple(v)),*sorted(gaps)); mult=Counter(c)
            assert max(mult.values())<=length//6
            hits=tuple(sum(mult[v] for v in rep) for rep in reps)
            level.append((len(gaps),c,vols,hits))
        rows.extend(sorted(level))
    return chords,reps,forms,rows


def run():
    chords,reps,forms,rows=prepare();cti=ct.c_int
    flat=[];starts=[0]
    for _,_,vols,_ in rows:
        flat.extend(vols);starts.append(len(flat))
    def ints(x):return (cti*len(x))(*x)
    oform=sorted(forms,key=forms.get)
    cforms=(ct.c_byte*(8*len(forms)))(*(a for v in oform for a in v))
    print('chords',chords,'triple orbits',len(reps),'word lengths',dict(Counter(len(c) for _,c,_,_ in rows)),
          'linear forms',len(forms),flush=True)
    result={};proof_words=set()
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/('cyclic.dll' if os.name=='nt' else 'cyclic.so')
        if os.name=='nt':
            root=Path(subprocess.check_output(['lean','--print-prefix'],text=True).strip())
            compile=[str(root/'bin/clang.exe'),'-shared','-fuse-ld=lld','-B'+str(root/'lib'),'-L'+str(root/'lib')]
        else:compile=[os.environ.get('CC','cc'),'-shared','-fPIC']
        subprocess.run([*compile,'-O3',str(HERE/'check_cyclic_punctures.c'),'-o',str(path)],check=True)
        lib=ct.CDLL(str(path));solver=lib.check
        p=ct.POINTER(cti);solver.argtypes=[cti,cti,cti,ct.POINTER(ct.c_byte),p,p,p,p,p,p,cti,p,p];solver.restype=cti
        for degree in (3,):
            permitted=[sum(1<<i for i,m in enumerate(hits) if m<degree) for _,_,_,hits in rows]
            capacity=50000;fails=(cti*(2*capacity))();claimed=(cti*len(rows))();tested=cti(0)
            n=solver(degree,len(reps),len(rows),cforms,ints(starts),ints(flat),ints(permitted),
                     (cti*len(forms))(),(cti*len(forms))(),fails,capacity,claimed,ct.byref(tested))
            assert tested.value==(degree**8-1)//(degree-1) and n<=capacity
            residual=[(fails[2*i],fails[2*i+1]) for i in range(n)]
            assert sum(claimed)+sum(mask.bit_count() for _,mask in residual)==tested.value*len(reps)
            count=Counter()
            for ix,uses in enumerate(claimed):
                if uses:
                    proof_words.add(ix);count[len(rows[ix][1])]+=uses
            result[degree]=dict(ground_projective_covers=tested.value,puncture_orbits=len(reps),
                                claimed_by_length=dict(count),residual_covers=n,residual=residual)
            print('degree',degree,'covers',tested.value,'claimed',dict(count),'residual',n,
                  'residual cases',sum(mask.bit_count() for _,mask in residual),flush=True)
        if os.name=='nt':
            import _ctypes
            _ctypes.FreeLibrary(lib._handle)
    output=dict(chords=chords,projection_orbits=reps,prime_degrees=result,used_words=[rows[i][1] for i in sorted(proof_words)])
    (HERE/'check_cyclic_punctures.json').write_text(json.dumps(output,separators=(',',':'))+'\n')


if __name__=='__main__':run()
