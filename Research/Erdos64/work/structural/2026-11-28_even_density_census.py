"""Enumerate biconnected candidates whose density is at least 3/2.

Uses the checked nauty 2.8.8 geng source and project-local WSL toolchain
already employed for the unrestricted two- and three-defect census.
"""
import subprocess
import sys
from pathlib import Path

root=Path(__file__).resolve().parents[1]
src=root/'constructions'
prefix='/tmp/codex-erdos64-constructions-nauty'
wsl=['wsl','-d','TheoremFactory-Checker','--','sh','-c']

def run(cmd,**kwargs):
    return subprocess.run(wsl+[f'cd {prefix} && {cmd}'],check=True,**kwargs)

plugin=(src/'prune_fast.c').read_text()
first=plugin.index('    if(!extendable(g,n,total))')
last=plugin.index('static void makecustom',first)
plugin=plugin[:first]+'''    if(n<10)return 0;
    int top=n-1;
    setword nbr=g[top];
    while(nbr) {
        int a=FIRSTBITNZ(nbr);nbr^=bit[a];
        for(int k=10;k<=n;k+=2)if(k%3!=0 && nbr &&
              reaches_target(g,a,bit[top]|bit[a],nbr,k-2))return 1;
    }
    return 0;
}
'''+plugin[last:]
source=(src/'geng.c').read_text()
source=source.replace('#ifdef PLUGIN\n','static void makecustom(graph*,xword*,int);\n#ifdef PLUGIN\n',1)
source=source.replace('data[1].xlb,data[1].xub,makefgraph);','data[1].xlb,data[1].xub,makecustom);')
name='even_mod_three_density'
if 'build' in sys.argv:
    run(f'cat >{name}.c',input=(source+'\n'+plugin).encode())
    run(f'/opt/theorem-factory/lean/bin/clang -c -O3 -DWORDSIZE=32 -DMAXN=32 -DPREPRUNE=prune_gadgets '
        f'-Iusr/include/nauty -Iusr/include/x86_64-linux-gnu/nauty '
        f'-isystem usr/lib/gcc/x86_64-linux-gnu/13/include '
        f'-isystem usr/include/x86_64-linux-gnu -isystem usr/include {name}.c -o {name}.o')
    run(f'ld -o {name} usr/lib/x86_64-linux-gnu/crt1.o usr/lib/x86_64-linux-gnu/crti.o {name}.o '
        f'usr/lib/x86_64-linux-gnu/libnautyW1-2.8.8.so usr/lib/libcliquer.so.1 /lib/x86_64-linux-gnu/libc.so.6 '
        f'usr/lib/x86_64-linux-gnu/crtn.o -dynamic-linker /lib64/ld-linux-x86-64.so.2')

for n in [int(s) for s in sys.argv[1:] if s.isdigit()]:
    # Tighten only the final edge bound. Permutational restrictions and -f
    # remove triangles of overlapping parity only when they really make C4.
    p=run(f'LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib ./{name} -Cfq -d2 {n} {(3*n+1)//2}:',
          stdout=subprocess.PIPE)
    lines=p.stdout.decode().splitlines()
    print(n,len(lines),lines[:10],flush=True)
