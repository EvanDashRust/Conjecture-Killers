"""Reconcile the native proof counts and the exact three query stages."""
from pathlib import Path
root=Path(__file__).resolve().parent
levels=[]
current=None
for line in (root/"sixth_fan.txt").read_text().splitlines():
    a=line.split()
    if not a:continue
    if a[0]=='STAGE':
        _,number,code=a
        current={"id":int(number),"code":code,"data":{}}
        levels.append(current)
    elif a[0]=='PASS':
        _,i,v,steps,visits,rank,depth,order=a
        i=int(i)
        assert current['code'][i]==v and i not in current['data']
        assert 1<=int(steps)<=1_000_000 and int(visits)>0 and int(rank)<=int(steps)
        assert int(depth)<=100 and int(order)<=246
        current["data"][i]=(int(steps),int(visits))
    else:
        raise ValueError(line)
assert len(levels)==3
for i,n in enumerate([27,47,73]):
    row=levels[i]
    assert row["id"]==i+1 and len(row["code"])==n
    skip={j for j,c in enumerate(row["code"]) if c=="-"}
    assert skip==set(range(n))-set(row["data"])
    if i<2:assert skip==[{0,1,2,3,9},{0,1,2,3}][i]
    print("stage",i+1,"total",n,"proved",n-len(skip),"unpaid",sorted(skip))
    print("nodes, DFS",*[sum(x[j] for x in row["data"].values()) for j in (0,1)])
