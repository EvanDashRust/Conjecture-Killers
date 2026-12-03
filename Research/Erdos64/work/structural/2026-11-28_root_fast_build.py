"""Generate and build the alternative checker/ordering from the shared core."""
from pathlib import Path
import subprocess
from argparse import ArgumentParser

base=Path(__file__).resolve().parent
p=ArgumentParser()
p.add_argument('--variant',choices=['fast','mitm','order'],default='fast')
args=p.parse_args()
orig=(base/'2026-11-28_root_seed.c').read_text()
insert=''
if args.variant in ('fast','mitm'):
    insert+=(base/'2026-11-28_mitm.c').read_text()
    old='endpoints(s,active,1ull<<active,0,cap,&valid,lengths,rooted);'
    assert orig.count(old)==1
    orig=orig.replace(old,'valid=compatibleEndpoints(s,active,valid,lengths,rooted);')
if args.variant in ('fast','order'):
    insert+=(base/'2026-11-28_root_choose.c').read_text()
    old='neighbors(s,active,known,active+1,(active?3:2)-s->degree[active]);'
    assert orig.count(old)==1
    orig=orig.replace(old,'''
    int w=active ? mostConstrained(s,active,known) : active;
    if(w < 0) return;
    swaplabels(s,active,w,known);
    neighbors(s,active,known,active+1,(active?3:2)-s->degree[active]);
    swaplabels(s,active,w,known);
''')
old='static void vertices(Census *s,int active,int known);'
assert orig.count(old)==1
orig=orig.replace(old,insert+'\n'+old)
source=base/('2026-11-28_root_'+args.variant+'.c')
source.write_text(orig)
tool=Path(subprocess.check_output(['lean','+leanprover/lean4:v4.36.0','--print-prefix'],text=True).strip())
subprocess.run([str(tool/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld',
                '-B'+str(tool/'lib'),'-L'+str(tool/'lib'),str(source),'-o',str(source.with_suffix('.dll'))],check=True)
