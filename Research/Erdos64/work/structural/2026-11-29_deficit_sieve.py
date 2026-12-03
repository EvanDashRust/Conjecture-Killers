"""Build nauty genbg with hereditary pruning of dyadic circuits through the newly inserted vertex."""
from pathlib import Path
import os,subprocess,sys,tarfile
here=Path(__file__).resolve().parent
home=here.parent
out=here/'deficit_sieve';out.mkdir(exist_ok=True)
tool=Path(subprocess.check_output(['lean','+leanprover/lean4:v4.33.1','--print-prefix'],text=True).strip())
inc=home/'reviewer'/'boot_deps'/'ucrt64'/'include'/'nauty'
lib=home/'reviewer'/'boot_deps'/'ucrt64'/'lib'/'libnauty.dll.a'
main=out/'genbg_dyadic.c';exe=out/'genbg_dyadic_v2.exe'
if not exe.exists():
    with tarfile.open(home/'constructions'/'nauty-source.tar.xz') as tar:
        c=tar.extractfile('nauty2_8_8/genbg.c').read().decode()
    c+='''
static int check_paths(graph *g, int start, int now, setword seen, int used,int cap)
{
    if(used>=4 && !(used & (used-1)) && (g[now]&bit[start]))return 1;
    if(used==cap)return 0;
    setword next=g[now]&~seen;
    while(next) { int v=FIRSTBIT(next); next^=bit[v];
        if(check_paths(g,start,v,seen|bit[v],used+1,cap))return 1; }
    return 0;
}
int forbid_dyadic(graph*g,int*degree,int n1,int n2,int maxn2)
{
    int s=n1+n2-1,cap=4;
    while(2*cap<=2*n2 && 2*cap<=n1+n2)cap*=2;
    return check_paths(g,s,s,bit[s],1,cap);
}
'''
    main.write_text(c)
    subprocess.run([str(tool/'bin'/'clang.exe'),'-O3','-std=gnu23','-DPRUNE1=forbid_dyadic','-DMAXN1=24',
                    '-I'+str(inc),'-isystem',str(out/'ucrt64'/'include'),'-B'+str(tool/'lib'),'-L'+str(tool/'lib'),str(main),str(lib),
                    '-fuse-ld=lld','-o',str(exe)],check=True)
env=dict(os.environ);env['PATH']=str(home/'constructions')+os.pathsep+env['PATH']
for m in map(int,sys.argv[1:]):
    dest=out/f'balanced3_{m}.g6';r=subprocess.run([str(exe),'-cZ1d2D3',str(m),str(m),str(3*m-3),str(dest)],env=env,capture_output=True)
    print(m,r.returncode,r.stderr.decode(errors='replace'),flush=True)
    assert r.returncode==0
