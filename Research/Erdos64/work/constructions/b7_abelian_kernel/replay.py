"""Compile the H7B certificate against an existing pinned Mathlib checkout."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os,sys,subprocess,time
sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'build'
OUT.mkdir(exist_ok=True)
mathlib=Path(sys.argv[1]).resolve()
lake=os.environ.get('LAKE','lake')
lean=os.environ.get('LEAN','lean')
lookup=subprocess.run([lake,'env',sys.executable,'-c','import os;print(os.environ["LEAN_PATH"])'],
                      cwd=mathlib,capture_output=True,text=True,check=True)
paths=[str((mathlib/p).resolve()) for p in lookup.stdout.strip().split(os.pathsep)]
env=dict(os.environ,LEAN_PATH=os.pathsep.join([str(OUT),*paths]))
def build(src):
    src=Path(src);out=OUT/(src.stem+'.olean')
    start=time.perf_counter()
    res=subprocess.run([lean,'-j1','-o',str(out),src.name],cwd=ROOT,env=env,text=True,encoding='utf-8',capture_output=True)
    if res.stdout.strip():print(res.stdout,flush=True)
    if res.stderr.strip():print(res.stderr,flush=True)
    res.check_returncode()
    print('checked',src.name,round(time.perf_counter()-start,1),'s',flush=True)

if __name__=='__main__':
    if len(sys.argv)>2:
        for name in sys.argv[2:]:
            if '*' in name:
                with ThreadPoolExecutor(max_workers=4)as pool:list(pool.map(build,sorted(ROOT.glob(name))))
            else:build(name)
    else:
        for name in ['AbelianVoltageWalk.lean','H7BMethods.lean','H7BFactorMethods.lean','H7BData.lean']:build(name)
        with ThreadPoolExecutor(max_workers=4)as pool:
            list(pool.map(build,sorted(ROOT.glob('H7BWalks*.lean'))+sorted(ROOT.glob('H7BMatrices*.lean'))))
        build('H7BRigidity.lean')
        build('H7BGauge.lean')
        build('H7BUngrounded.lean')
