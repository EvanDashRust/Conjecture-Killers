"""Extend seed enumeration to all orders 11--15 via nauty geng under WSL."""
from pathlib import Path
import subprocess, time
from collections import Counter

HERE=Path(__file__).parent
if __name__=='__main__':
    import sys
    for text in sys.argv[1:]:
        n=int(text)
        assert 3<=n<=15
        out=HERE/f'blocks{n}.g6'
        script=(f'cd /tmp/codex-erdos64-constructions-nauty && '
                f'LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-geng -cf -d2 {n}')
        start=time.perf_counter()
        with out.open('wb') as f:
            gen=subprocess.Popen(['wsl','-d','TheoremFactory-Checker','--','sh','-c',script],stdout=subprocess.PIPE)
            filt=subprocess.Popen([str(HERE/'filter_g6.exe')],stdin=gen.stdout,stdout=f)
            gen.stdout.close()
            assert filt.wait()==0 and gen.wait()==0
        counts=Counter(line.split()[0] for line in out.read_text().splitlines())
        print(n,sorted(counts.items()),'seconds',round(time.perf_counter()-start,2),flush=True)
