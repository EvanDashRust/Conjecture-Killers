"""Replay the targeted nine-sector switch experiment; use an installed C++17 compiler or the staged WSL toolchain."""
from pathlib import Path
import argparse,json,shutil,subprocess,tempfile

HERE=Path(__file__).resolve().parent


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--start',type=Path,default=HERE/'second_palette_64522.json')
    ap.add_argument('--seed',type=int,default=642815)
    ap.add_argument('--steps',type=int,default=70000)
    args=ap.parse_args()
    d=json.loads(args.start.read_text())
    serialized='\n'.join([str(len(d['cols'])),' '.join(map(str,d['xlabels']+d['ylabels']))]+
                         [' '.join(map(str,[len(c)]+c)) for c in d['cols']])+'\n'
    compiler=shutil.which('g++') or shutil.which('clang++')
    with tempfile.TemporaryDirectory() as scratch:
        w=Path(scratch);inp=w/'in';out=w/'out';prog=w/'nine'
        if compiler:
            subprocess.run([compiler,'-std=c++17','-O3',str(HERE/'nine_sectors.cpp'),'-o',str(prog)],check=True)
            inp.write_text(serialized)
            subprocess.run([str(prog),str(inp),str(out),str(args.seed),str(args.steps),'4'],check=True)
            raw=out.read_text()
        else:
            wsl=['wsl','-d','TheoremFactory-Checker','--']
            def run(cmd,**kw):return subprocess.run(wsl+['sh','-c',cmd],check=True,**kw)
            folder=run('mktemp -d /tmp/erdos64-nine-run.XXXXXXXX',capture_output=True).stdout.decode().strip()
            base='/tmp/codex-erdos64-constructions-nauty/usr'
            plus='/tmp/erdos64-nine/usr/include'
            run('cat >'+folder+'/main.cpp',input=(HERE/'nine_sectors.cpp').read_bytes())
            run('cd '+folder+' && /opt/theorem-factory/lean/bin/clang -O3 -std=c++17 -c main.cpp -o main.o'
                +' -isystem '+plus+'/c++/13 -isystem '+plus+'/x86_64-linux-gnu/c++/13'
                +' -isystem '+base+'/lib/gcc/x86_64-linux-gnu/13/include'
                +' -isystem '+base+'/include/x86_64-linux-gnu -isystem '+base+'/include')
            crt=base+'/lib/x86_64-linux-gnu/'
            gcc=base+'/lib/gcc/x86_64-linux-gnu/13/'
            syslib='/usr/lib/x86_64-linux-gnu/'
            run('cd '+folder+' && ld -o nine '+crt+'crt1.o '+crt+'crti.o '+gcc+'crtbegin.o main.o '
                +syslib+'libstdc++.so.6 '+syslib+'libm.so.6 '+syslib+'libgcc_s.so.1 '
                +syslib+'libc.so.6 '+gcc+'crtend.o '+crt+'crtn.o -dynamic-linker /lib64/ld-linux-x86-64.so.2')
            run('cat >'+folder+'/in',input=serialized.encode())
            run('cd '+folder+' && ./nine in out '+str(args.seed)+' '+str(args.steps)+' 4')
            raw=run('cat '+folder+'/out',capture_output=True).stdout.decode()
    lines=raw.splitlines()
    at,sector,rank=map(int,lines[0].split())
    result=dict(order_per_class=len(d['cols']),seed=args.seed,step=at,sector_penalty=sector,
                rank_defect=rank,xlabels=d['xlabels'],ylabels=d['ylabels'],
                cols=[list(map(int,row.split())) for row in lines[1:]])
    target=HERE/f'nine_candidate_{args.seed}.json'
    target.write_text(json.dumps(result,separators=(',',':'))+'\n')
    print('saved',target.name,flush=True)


if __name__=='__main__':main()
