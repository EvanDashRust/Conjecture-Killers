"""Check the two saved physical certificates directly from the graph definition."""
import json
from pathlib import Path

for name in ('matched_exchange_6.json','matched_rectangle_exchange.json'):
    data=json.loads(Path(__file__).with_name(name).read_text())
    m,c=data['modulus'],data['slope']
    n=m-1
    path=data['cycle']
    assert len(set(path))==len(path)==2*m-4 and all(0<=v<2*n for v in path)
    edges=list(zip(path,path[1:]+path[:1]))
    joins=0
    mates=0
    for u,v in edges:
        if u//n==v//n:
            assert (u-v)%n in (1,n-1)
            mates+=int(abs(u-v)==n-1)
        else:
            x,y=sorted((u,v))
            assert (c*(x+1))%m==y-n+1
            joins+=1
    assert mates==2 and joins==(6 if name=='matched_exchange_6.json' else 8)
    print(name,len(path),'spokes',joins,'mates',mates)
