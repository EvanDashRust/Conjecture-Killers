"""Compile and run the WSL nauty step; sync its summaries and extremal states."""
import subprocess,sys
from pathlib import Path

B=Path(__file__).parent;WSL=['wsl','-d','TheoremFactory-Checker','--','sh','-c'];P='/tmp/codex-erdos64-constructions-nauty';D='/tmp/erdos64-reviewer/bootstrap'


def run(command,**kwargs):return subprocess.run(WSL+[f'cd {D} && '+command],check=True,**kwargs)


def build():
    subprocess.run(WSL+['mkdir -p '+D],check=True)
    for f in ('boot_step.c','boot_native.py'):run('cat >'+f,input=(B/f).read_bytes())
    run(f'/opt/theorem-factory/lean/bin/clang -c -fPIC -O3 -DWORDSIZE=64 -I{P}/usr/include/nauty -I{P}/usr/include/x86_64-linux-gnu/nauty -isystem {P}/usr/lib/gcc/x86_64-linux-gnu/13/include -isystem {P}/usr/include/x86_64-linux-gnu -isystem {P}/usr/include boot_step.c -o boot_step.o && ld -shared -o boot_step.so boot_step.o {P}/usr/lib/x86_64-linux-gnu/libnauty-2.8.8.so')


if __name__=='__main__':
    if sys.argv[1]=='build':build()
    else:
        k=int(sys.argv[1]);args=(' --save' if k<=4 else '');prefix=f'boot_native_{k}'
        if len(sys.argv)>2:
            name=Path(sys.argv[2]).name;args+=' --augment '+name;prefix=f'boot_augmented_{k}';run('cat >'+name,input=(B/name).read_bytes())
        run('cat >boot_native.py',input=(B/'boot_native.py').read_bytes())
        run(f'LD_LIBRARY_PATH={P}/usr/lib/x86_64-linux-gnu:{P}/usr/lib python3 -u boot_native.py {k} '+args)
        names=run(f'ls {prefix}_*',capture_output=True).stdout.decode().split()
        for name in names:(B/name).write_bytes(run('cat '+name,capture_output=True).stdout)
