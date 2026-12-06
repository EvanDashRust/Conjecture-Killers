"""Recreate the ordinary physical banks by order, independently of Vivian's ZIPs.

The emitted graph6 is the real graph with a fresh pendant leaf at each
socket. All graph sites have full degree at least three, giving an exact
uncolored encoding of graph isomorphism preserving socket multiplicities.
"""
import argparse
from collections import Counter
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

def physical_row(g6,defect=False):
    n=g6[0]-63
    assert 1<=n<=62
    adj=[[] for _ in range(n)]
    z=0
    for j in range(1,n):
        for i in range(j):
            if (g6[1+z//6]-63) & (1<<(5-z%6)):
                adj[i].append(j)
                adj[j].append(i)
            z+=1
    true=[i for i,row in enumerate(adj) if len(row)>1]
    assert all(2<=len(adj[i])<=8 for i in true)
    assert sum(len(adj[i])==2 for i in true)==int(defect)
    renumber={v:i for i,v in enumerate(true)}
    sockets=sorted(renumber[row[0]] for row in adj if len(row)==1)
    edges=[(j,renumber[v]) for j,u in enumerate(true) for v in adj[u] if v in renumber and u<v]
    line=' '.join(map(str,(len(sockets),len(true),len(edges),*sockets,*(v for e in edges for v in e))))
    return line,len(sockets),len(true)

def run(bin,lab,dir,cap,threads,max_n,hh,ordinary):
    dir.mkdir(parents=True,exist_ok=True)
    bank=dir/'bank.rows'
    completed=dir/'last-order.txt'
    if not completed.exists():
        w=8 if cap else 7
        bank.write_text(''.join(f"{d} 1 0"+' 0'*d+'\n' for d in ([2] if ordinary else range(3,w+1))),encoding='ascii')
        completed.write_text('1')
    start=int(completed.read_text())+1
    max_found=max(int(l.split()[1]) for l in bank.read_text().splitlines())
    max_sibling=max(int(l.split()[1]) for l in ordinary.read_text().splitlines()) if ordinary else None
    with TemporaryDirectory() as temp:
        tmp=Path(temp)
        n=start
        while n<=max_found+(max_sibling or max_found) and n<=max_n:
            bound=8 if n<=cap else 7
            cmd=[bin,str(bank),str(tmp/'raw'),str(n),str(bound),str(threads),str(int(hh))]
            if ordinary:cmd.append(str(ordinary))
            reply=subprocess.check_output(cmd,text=True).strip()
            canonical=set()
            for t in range(threads):
                raw=tmp/f'raw{t}.g6'
                if raw.stat().st_size==0: continue
                out=tmp/f'canon{t}.g6'
                subprocess.run([lab,'-q',str(raw),str(out)],check=True)
                canonical.update(out.read_bytes().splitlines())
            rows=[]
            hist=Counter()
            for code in sorted(canonical):
                r,d,m=physical_row(code,bool(ordinary))
                assert m==n
                hist[d]+=1
                rows.append(r+'\n')
            with bank.open('a',encoding='ascii') as f:f.writelines(rows)
            completed.write_text(str(n))
            if rows:max_found=n
            print(f'order={n} {reply} exact={dict(sorted(hist.items()))}',flush=True)
            n+=1
    if n>max_found+(max_sibling or max_found):
        total=Counter(int(l.split()[0]) for l in bank.read_text().splitlines())
        print('FIXED POINT',sorted(total.items()),'max order',max_found,flush=True)
    else: print('ORDER BOUND, no fixed point',n-1,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('binary');p.add_argument('labelg');p.add_argument('directory',type=Path)
    p.add_argument('--cap',type=int,default=15)
    p.add_argument('--threads',type=int,default=4)
    p.add_argument('--max-order',type=int,default=120)
    p.add_argument('--allow-high-high',action='store_true')
    p.add_argument('--ordinary',type=Path,help='enumerate one-defect parts against this already closed ordinary bank')
    args=p.parse_args()
    run(args.binary,args.labelg,args.directory,args.cap,args.threads,args.max_order,not args.allow_high_high,args.ordinary)

