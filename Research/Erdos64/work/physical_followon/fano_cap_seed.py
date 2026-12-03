"""Test the ring-cap criterion on every simple closure of ONE two-point-deleted Fano patch.

Three consecutive heavy links are deliberately retained: their C8 could use
the one mate that is to be deleted from the virtual completion.
"""
import ctypes as ct
from itertools import combinations
import json,os,subprocess,tempfile
from pathlib import Path
from heawood_patch import cycles_paths
from heawood_matching import physical
HERE=Path(__file__).resolve().parent

def pairings(sites):
    if not sites:
        yield ();return
    for i in range(1,len(sites)):
        if sites[0]==sites[i]:continue
        for rest in pairings(sites[1:i]+sites[i+1:]):
            yield tuple(sorted((tuple(sorted((sites[0],sites[i]))),*rest)))

def main():
    patch=json.loads((HERE/'heawood_patch.json').read_text())['[0, 1]']
    sockets=[v for v in range(12) for _ in range(3-sum(v in e for e in patch['edges']))]
    results=[]
    with tempfile.TemporaryDirectory() as tmp:
        lib=Path(tmp)/('seed.dll' if os.name=='nt' else 'seed.so')
        if os.name=='nt':
            prefix=Path(subprocess.check_output(['lean','--print-prefix'],text=True).strip())
            cmd=[str(prefix/'bin/clang.exe'),'-shared','-fuse-ld=lld','-B'+str(prefix/'lib'),'-L'+str(prefix/'lib')]
        else:cmd=[os.environ.get('CC','cc'),'-shared','-fPIC']
        subprocess.run([*cmd,'-O3',str(HERE/'heawood_patch.c'),'-o',str(lib)],check=True)
        dll=ct.CDLL(str(lib))
        for extra in sorted(set(pairings(sockets))):
            es=patch['edges']+list(extra)
            assert len(es)==len(set(map(tuple,es)))==18
            cs=sorted(set(cycles_paths(12,es)),key=int.bit_count)
            U=ct.c_uint;keep=(U*20000)();counts=(ct.c_ulonglong*3)()
            flat=sum((list(e) for e in es),[])
            dll.search(12,18,(ct.c_int*36)(*flat),len(cs),(U*len(cs))(*cs),0,(U*0)(),
                       1,10000,counts,keep)
            assert counts[2]<=10000
            pairable=[]
            for j in range(counts[2]):
                c,h=keep[2*j],keep[2*j+1]
                g,col,marks=physical(dict(vertices=list(range(12)),edges=es),c,h)
                if all(sum(col[v]==s for v in marks)%2==0 for s in (0,1)):
                    pairable.append([c,h])
            results.append(dict(extra=extra,counts=list(counts),even_color_profiles=pairable))
        if os.name=='nt':
            import _ctypes
            _ctypes.FreeLibrary(dll._handle)
    print('closures',len(results),'counts',list(map(sum,zip(*(r['counts'] for r in results)))),
          'pairable',sum(len(r['even_color_profiles']) for r in results))
    (HERE/'fano_cap_seed.json').write_text(json.dumps(results,indent=1)+'\n')
if __name__=='__main__':main()
