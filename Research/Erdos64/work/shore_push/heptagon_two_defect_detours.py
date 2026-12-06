"""Supply a physical strict detour for each possible stopping site of the two-port cap tree."""
from collections import Counter,deque
import gzip
import json
from pathlib import Path
import sys

base=Path(__file__).resolve().parent
source=base/'vivian_replay/heptagon_two_port_cap.json.gz'
target=base/'heptagon_two_defect_paths.json.gz'


def distances(g):
    dist={0:0}
    q=deque([0])
    while q:
        u=q.popleft()
        for v in g[u]:
            if v not in dist:
                dist[v]=dist[u]+1
                q.append(v)
    return dist


def find(g,t,bound):
    path=[0]
    def visit(u,used):
        if u==t:return len(path)-1>bound
        for v in g[u]:
            if v not in used:
                path.append(v)
                if visit(v,used|{v}):return True
                path.pop()
        return False
    assert visit(0,{0})
    return path


def main():
    nodes=json.loads(gzip.decompress(source.read_bytes()))['nodes']
    if '--generate' in sys.argv:
        paths=[find(n['g'],n['site'],2*distances(n['g'])[n['site']]) for n in nodes]
        target.write_bytes(gzip.compress(json.dumps(paths,separators=(',',':')).encode(),mtime=0))
    paths=json.loads(gzip.decompress(target.read_bytes()))
    assert len(paths)==len(nodes)
    counts=Counter()
    for n,p in zip(nodes,paths):
        g,t=n['g'],n['site']
        assert p[0]==0 and p[-1]==t and len(p)==len(set(p))
        assert all(v in g[u] for u,v in zip(p,p[1:]))
        # Verify the strict distance inequality independently of BFS: an explicit
        # shortest-distance upper bound via repeated one-edge neighborhood expansion.
        front={0}
        for d in range(len(g)):
            if t in front:break
            front|={v for u in front for v in g[u]}
        assert t in front and len(p)-1>2*d
        counts[d]+=1
    print(len(nodes),'simple physical detours; stopping-site distances',dict(sorted(counts.items())))


if __name__=='__main__':
    main()
