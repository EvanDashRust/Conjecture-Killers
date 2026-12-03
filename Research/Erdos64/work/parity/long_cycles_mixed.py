"""Find explicit larger simple cycles, using the network only for discovery."""
from collections import Counter
import argparse,json
from pathlib import Path
from mixed_cage import rings
from quotient_network import path_list


def run(data):
    rows=data['adj'];g=[sum(1<<u for u in r) for r in rows]
    q=data['quotient'];parts=[];b=0
    for t in data['types']:
        count=15 if t else 7;parts.append(set(range(b,b+count)));b+=count
    w={j:i for i,S in enumerate(parts) for j in S};ports={(w[u],w[v]):u for u,row in enumerate(rows) for v in row if w[u]!=w[v]}
    lib={}
    for a,row in enumerate(q):
        for i in row:
            for j in row:
                if i!=j:
                    lib[i,a,j]={len(p):p for p in path_list(g,parts[a],ports[a,i],ports[a,j])}
    result={}
    wanted=[1<<k for k in range(6,len(g).bit_length())]
    for ring in rings(q,len(q)):
        O=[lib[ring[i-1],v,ring[(i+1)%len(ring)]] for i,v in enumerate(ring)]
        lo=sum(min(x) for x in O);hi=sum(max(x) for x in O)
        for L in wanted:
            if L in result or not lo<=L<=hi:continue
            left=L-lo;path=[]
            for d in O:
                advance=min(left,max(d)-min(d));path.extend(d[min(d)+advance]);left-=advance
            assert len(path)==len(set(path))==L and all(b in rows[a] for a,b in zip(path,path[1:]+path[:1]))
            result[L]=path
        if len(result)==len(wanted):break
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('src',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();d=run(json.loads(a.src.read_text()));a.out.write_text(json.dumps(d));print('verified physical cycles',list(d))
