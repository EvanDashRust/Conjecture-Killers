"""Run the supplement in a writable copy; each command consumes its real files."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse,hashlib,json,os,subprocess,sys,time

HERE=Path(__file__).resolve().parent
WORK=HERE.parent
PREV=WORK/'physical_dichotomy'/'review'
PIN=WORK/'mathlib4'
def py(name,*args):
    return [sys.executable,str(HERE/name),*args]
def prior(name):
    return [sys.executable,str(PREV/name)]
def lean(name):
    return ['lean',str(HERE/name)]
def group(commands):
    records=[]
    for cmd in commands:
        tick=time.monotonic()
        p=subprocess.run(cmd,cwd=PIN,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                         encoding='utf-8',errors='replace',env={**os.environ,'PYTHONUTF8':'1'})
        last=p.stdout.strip().splitlines()
        print(Path(cmd[1]).name,'exit',p.returncode,flush=True)
        records.append(dict(entry=Path(cmd[1]).name,args=cmd[2:],code=p.returncode,
                            seconds=round(time.monotonic()-tick,2),output=p.stdout[-16000:]))
        if p.returncode:raise RuntimeError((cmd,last[-12:]))
    return records
def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--receipt',type=Path,required=True)
    args=cli.parse_args()
    groups=[
        [py(n+'.py') for n in ['heawood_patch','heawood_matching','signed_ports','fano_fringe',
            'fano_transits','fano_selection','verify_heawood_weights','verify_heawood_matching',
            'verify_signed_ports','verify_fano_fringe','verify_fano_assembly','fano_cap_seed','verify_fano_cap_seed']],
        [py(n+'.py') for n in ['triangle_double_join','hex_star','verify_hex_star','mixed_stars',
            'verify_mixed_stars','bare_square','verify_bare_square','check_heavy_ring','prism_leaf',
            'bridge_caps']]+[py('bridge_caps.py','--all-cuts'),py('bridge_ring.py')],
        [py('one_two.py','16'),py('check_profiles.py'),lean('TriangleTransfer.lean'),lean('PortBudget.lean')],
        [prior('verify_strip_eliminations.py'),prior('verify_closures.py')]
    ]
    groups[1].append(py('verify_bridge_ring_json.py'))
    with ThreadPoolExecutor(max_workers=3) as pool:
        results=list(pool.map(group,groups))
    args.receipt.write_text(json.dumps(dict(python=sys.version,lean=subprocess.check_output(
        ['lean','--version'],cwd=PIN,text=True).strip(),runs=sum(results,[])),indent=1)+'\n',encoding='utf-8')
if __name__=='__main__':main()
