"""Check exceptional-child generation dependencies by literal subset carving DP."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,subprocess
from ordinary_closure import physical_row

def run(exe,lab,split,k,ordinary,ordinary7,defect,defect7,outputs):
    def early(p):
        return [l for l in p.read_text().splitlines() if int(l.split(' ',2)[1])<k]
    O=early(ordinary); D=early(defect)
    def exceptions(allp,N):
        norm=set(early(N))
        return [l for l in allp if int(l.split(' ',1)[0])<8 and l not in norm]
    exO,exD=exceptions(O,ordinary7),exceptions(D,defect7)
    with TemporaryDirectory() as t:
        tmp=Path(t)
        for tag,typed,joins in [('ordinary',False,[(exO,O)]),('defect',True,[(exD,O),(exO,D)])]:
            canon=set()
            for a,b in joins:
                needed={k-int(x.split(' ',2)[1]) for x in a}
                b=[x for x in b if int(x.split(' ',2)[1]) in needed]
                if not a or not b:continue
                A,B=tmp/'a',tmp/'b'
                A.write_text('\n'.join(a)+'\n');B.write_text('\n'.join(b)+'\n')
                subprocess.run([exe,str(A),str(tmp/'raw'),str(k),'8','4','1',str(B)],check=True)
                for j in range(4):
                    raw=tmp/f'raw{j}.g6';typ=tmp/'can'
                    if not raw.stat().st_size:continue
                    subprocess.run([lab,'-q',str(raw),str(typ)],check=True)
                    canon.update(typ.read_bytes().splitlines())
            rows=[]
            for line in sorted(canon):
                r,d,n=physical_row(line,typed)
                if d==8:rows.append(r)
            src=tmp/'candidates';src.write_text(''.join(r+'\n' for r in rows))
            (outputs/f'candidates_{tag}_{k}.rows').write_bytes(src.read_bytes())
            print(tag,'order',k,'exceptional-child candidate types',len(rows),flush=True)
            subprocess.run([split,str(src),str(outputs/f'indispensable_{tag}_{k}.rows')],check=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('solver');p.add_argument('labelg');p.add_argument('split');p.add_argument('k',type=int)
    for name in ('ordinary','ordinary7','defect','defect7','outputs'):p.add_argument(name,type=Path)
    a=p.parse_args();run(a.solver,a.labelg,a.split,a.k,a.ordinary,a.ordinary7,a.defect,a.defect7,a.outputs)

