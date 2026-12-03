"""Move each adjacent marked pair of the genuine hard cut, retaining physical cycles."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def main():
    data=json.loads((ROOT/"completion_results.json").read_text())[-1]["result"]
    E=[tuple(edge) for edge in data["T"]+data["M"]]
    c=data["color"]
    M={tuple(sorted(e)) for e in data["M"]}
    marked={v for e in M for v in e}
    def crossing(col):
        return {(min(v,w),max(v,w)) for v,w in E if col[v]!=col[w]}
    old=crossing(c)
    rows=[]
    for a,b in sorted(old):
        if not {a,b}<=marked:continue
        color=[int(x)^(v in (a,b)) for v,x in enumerate(c)]
        fresh=crossing(color)
        assert len(old)==len(fresh) and len(fresh-old)==2
        adj=[set() for _ in c]
        for i,j in fresh:adj[i].add(j);adj[j].add(i)
        def find(s,path,vs,k):
            if len(path)==k:
                return path if s in adj[path[-1]] else None
            for w in sorted(adj[path[-1]]):
                if w>s and w not in vs:
                    hit=find(s,path+[w],vs|{w},k)
                    if hit:return hit
        hit=None
        for k in (4,8,16,32):
            for v in range(len(c)):
                hit=find(v,[v],{v},k)
                if hit:break
            if hit:break
        assert hit is not None and len(set(hit))==len(hit)
        used={tuple(sorted(e)) for e in zip(hit,hit[1:]+hit[:1])}
        assert used<=fresh and len(used&M)==2
        rows.append(dict(flipped=[a,b],released=sorted(fresh-old),length=len(hit),cycle=hit))
    (ROOT/"tied_moves.json").write_text(json.dumps(rows,indent=1)+"\n")
    print("tied moves",len(rows),"shortest crossing lengths",[r["length"] for r in rows])


if __name__=="__main__":
    main()
