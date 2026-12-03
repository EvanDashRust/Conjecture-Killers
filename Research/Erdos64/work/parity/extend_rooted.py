"""Run new disjoint rooted search slices and record each completed seed."""
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import subprocess,sys,json
here=Path(__file__).resolve().parent
review=here.parent/'reviewer'
jobs=[(25,20),(26,9),(27,6),(28,3),(29,0)]
def one(n,e,root):
    file=review/f'balanced_root_{n}_extended_e{e}_s{root}.log'
    if file.is_file():
        rows=[json.loads(x)for x in file.read_text().splitlines()if x.startswith('{')]
        if any(row['exhausted'] and not row['complete'] for row in rows):return
    with file.open('w',encoding='utf-8')as out:
        ret=subprocess.run([sys.executable,str(review/'balanced_root_census.py'),str(n),str(e),'--seed',str(root)],stdout=out)
    if ret.returncode:raise RuntimeError((n,e,root,ret.returncode))
    print(file.name,file.read_text().strip(),flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=6)as pool:
        slices=[pool.submit(one,n,e,r)for r in [9,17,3,5]for n,e in jobs]
        for s in as_completed(slices):s.result()
