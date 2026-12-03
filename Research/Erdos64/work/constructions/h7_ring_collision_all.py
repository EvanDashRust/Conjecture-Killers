from h7_ring_collision import search
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json,sys,itertools,os
E=[(0,5),(0,6),(1,3),(1,5),(2,4),(2,6),(3,4),(3,5),(4,6)]
def main(arg):
 h,e,ab,k=arg;file=Path(__file__).with_name(f'h7_ring_collision_{h}_{e[0]}{e[1]}_{ab[0]}{ab[1]}.json')
 r=search(h,e,ab,k);file.write_text(json.dumps(r));return [h,e,ab,len(r['branches']),r['unknown']]
if __name__=='__main__':
 h,k=map(int,sys.argv[1:]);todo=[(h,e,ab,k)for e in E for ab in itertools.combinations(range(3),2)]
 with ProcessPoolExecutor(max_workers=3)as P:
  for r in P.map(main,todo,chunksize=1):print(*r,flush=True)
