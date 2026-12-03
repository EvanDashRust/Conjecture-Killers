from pathlib import Path
import subprocess,time,sys
from collections import Counter
from fused import code_graph,active_ports,dyadic,signature,bits,HERE

if __name__=='__main__':
    for text in sys.argv[1:]:
        n=int(text)
        script=(f'cd /tmp/codex-erdos64-constructions-nauty && '
                f'LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib ./custom -cf -d2 {n} {(3*n-2)//2}:0')
        start=time.perf_counter()
        path=HERE/f'pruned{n}.g6'
        with path.open('wb') as out:
            subprocess.run(['wsl','-d','TheoremFactory-Checker','--','sh','-c',script],stdout=out,check=True)
        models=path.read_text().splitlines()
        counts=Counter()
        for code in models:
            adj=code_graph(code)
            assert len(adj)==n and min(map(len,adj))>=2 and not dyadic(adj)
            ps=active_ports(adj)
            counts[len(ps)]+=1
            if len(ps)<3: print('candidate',n,code,ps,flush=True)
        if n<=15:
            data=(HERE/'blocks.g6' if n<=10 else HERE/f'blocks{n}.g6').read_text().splitlines()
            expected={line.split()[1] for line in data if int(line.split()[0])<=3 and ord(line.split()[1][0])-63==n}
            assert set(models)==expected, (n,len(models),len(expected))
        print('n',n,counts,'time',round(time.perf_counter()-start,2),flush=True)
