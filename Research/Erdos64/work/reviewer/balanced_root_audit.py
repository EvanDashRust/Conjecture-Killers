"""Check seeded-run completeness and compute the resulting balanced-order bound."""
import json
from pathlib import Path
import sys


base = Path(__file__).resolve().parent
seeds = (3,5,9,17,33)


def read_log(path):
    data=path.read_bytes()
    encoding='utf-16' if data.startswith(b'\xff\xfe') else 'utf-8'
    return [json.loads(line) for line in data.decode(encoding).splitlines() if line.strip().startswith('{')]


def completed_runs():
    raw={}
    for file in sorted(base.glob('balanced_root_*.log')):
        for row in read_log(file):
            if row['complete'] or not row['exhausted']:
                continue
            key=(row['n'],row['seed'])
            raw[key]=max(raw.get(key,(-1,0)),(row['excess'],row['nodes']))
    completed={}
    for n in sorted({key[0] for key in raw}):
        runs=[raw.get((n,s)) for s in seeds if s<=n]
        if all(runs):
            completed[n]=(min(r[0] for r in runs), sum(r[1] for r in runs))
    return completed


def target_covered(m, completed):
    # Full kernels use the published order-40 benchmark.
    if (2*m)//3 > 40:
        return False
    for s in range(4,(2*m+1)//3+1):
        excess=min(s-5, 2*m-3*s+1)
        excess -= (excess-(s-1))%2
        if excess<0:continue
        if completed.get(s,(-1,0))[0]<excess:
            return False
    return True


if __name__=='__main__':
    done=completed_runs()
    for order,(excess,states) in sorted(done.items()):
        print(order,excess,states)
    if done:
        first=next(m for m in range(3,64) if not target_covered(m,done))
        print('largest continuously verified balanced part:',first-1)
        print('all-bipartite order combining with unbalanced <=122:',min(2*first-1,122))
        if '--save' in sys.argv:
            summary={
                'balanced_max_part':first-1,
                'balanced_max_order':2*(first-1),
                'all_bipartite_max_order':min(2*first-1,122),
                'first_unverified_balanced_order':2*first,
                'root_orders':{str(n):{'excess_cap':e,'nodes_across_adequate_seeds':nodes}
                               for n,(e,nodes) in sorted(done.items())},
                'full_graph_benchmark':{'order':40,'source':'https://arxiv.org/abs/2609.28594'},
                'unbalanced_max_order':122,
            }
            (base/'balanced_root_summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
