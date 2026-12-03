"""Build custom geng in the transient project-scoped WSL toolchain folder."""
from pathlib import Path
import subprocess
import sys
P=Path(__file__).parent
PREFIX='/tmp/codex-erdos64-constructions-nauty'
WSL=['wsl','-d','TheoremFactory-Checker','--']
def run(cmd, **kw):
    subprocess.run(WSL+['sh','-c',f'cd {PREFIX} && {cmd}'],check=True,**kw)
fast=len(sys.argv)>1 and sys.argv[1]=='fast'
name='custom-fast' if fast else 'custom'
source=(P/'geng.c').read_bytes()
if fast:
    source=source.replace(b'#ifdef PLUGIN\n',b'static void makecustom(graph*,xword*,int);\n#ifdef PLUGIN\n',1)
    source=source.replace(b'data[1].xlb,data[1].xub,makefgraph);',b'data[1].xlb,data[1].xub,makecustom);')
source+=b'\n'+(P/('prune_fast.c' if fast else 'prune_gadgets.c')).read_bytes()
run("cat >custom.c",input=source)
run("/opt/theorem-factory/lean/bin/clang -c -O3 -DWORDSIZE=32 -DMAXN=32 -DPREPRUNE=prune_gadgets "
    "-Iusr/include/nauty -Iusr/include/x86_64-linux-gnu/nauty "
    "-isystem usr/lib/gcc/x86_64-linux-gnu/13/include "
    "-isystem usr/include/x86_64-linux-gnu -isystem usr/include custom.c -o custom.o")
run(f"ld -o {name} usr/lib/x86_64-linux-gnu/crt1.o usr/lib/x86_64-linux-gnu/crti.o custom.o "
    "usr/lib/x86_64-linux-gnu/libnautyW1-2.8.8.so usr/lib/libcliquer.so.1 /lib/x86_64-linux-gnu/libc.so.6 "
    "usr/lib/x86_64-linux-gnu/crtn.o -dynamic-linker /lib64/ld-linux-x86-64.so.2")
run(f"LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib ./{name} -cf -d2 11")
