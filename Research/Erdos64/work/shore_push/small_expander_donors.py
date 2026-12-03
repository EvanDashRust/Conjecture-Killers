"""Check exactly the bounded donor orders needed for vertex expansion 1/10."""

import hashlib
import json
import os
import subprocess


def read_graph(raw, n):
    assert raw[0] == n+63
    bits = [(byte-63 >> shift) & 1 for byte in raw[1:] for shift in range(5,-1,-1)]
    graph = [set() for _ in range(n)]
    for bit,(u,v) in zip(bits,((u,v) for v in range(n) for u in range(v))):
        if bit:
            graph[u].add(v)
            graph[v].add(u)
    return graph


def octagon(graph):
    for start in range(len(graph)):
        stack=[(start,)]
        while stack:
            path=stack.pop()
            if len(path)==8:
                if start in graph[path[-1]]:
                    return path
                continue
            for nxt in graph[path[-1]]:
                if nxt>start and nxt not in path:
                    stack.append(path+(nxt,))
    return None


def main():
    if os.name=="nt":
        home="/tmp/erdos64-reviewer/tool/usr"
        cli=["wsl.exe","-d","TheoremFactory-Checker","--","env",
             f"LD_LIBRARY_PATH={home}/lib/x86_64-linux-gnu:{home}/lib",home+"/bin/nauty-geng"]
    else:
        cli=[os.environ.get("ERDOS_NAUTY_BIN","nauty-geng")]
    for n in range(3,13):
        low=(3*n-1)//2
        if low>n*(n-1)//2:
            continue
        records=subprocess.check_output(cli+["-qcf","-d2",str(n),f"{low}:{n*(n-1)//2}"]).splitlines()
        qualified=0
        digest=hashlib.sha256()
        for raw in records:
            graph=read_graph(raw,n)
            assert all(len(graph[u]&graph[v])<2 for v in range(n) for u in range(v))
            if sum(len(js)==2 for js in graph)>2:
                continue
            assert min(map(len,graph))>=2
            qualified+=1
            path=octagon(graph)
            if path is None:
                raise ValueError(f"surviving donor of order {n}: {raw.decode()}")
            # Independently check the returned literal cycle against graph6 bits.
            assert len(set(path))==len(path)==8
            for x,y in zip(path,path[1:]+path[:1]):
                x,y=sorted((x,y))
                pos=y*(y-1)//2+x
                assert (raw[1+pos//6]-63) >> (5-pos%6) & 1
            digest.update(raw+b" "+bytes(path)+b"\n")
        print(json.dumps(dict(n=n,generated=len(records),qualifying=qualified,
                              witnessed_C8=qualified,witness_sha256=digest.hexdigest())),flush=True)


if __name__=="__main__":
    main()
