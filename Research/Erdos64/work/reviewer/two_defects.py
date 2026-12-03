"""Exhaust square-free connected graphs on n vertices with two deficiencies."""
import argparse
import hashlib
import subprocess


def graph6(line):
    n=line[0]-63
    g=[0]*n
    bit=0
    for j in range(n):
        for i in range(j):
            if (line[1+bit//6]-63) & (32 >> (bit%6)):
                g[i]|=1<<j
                g[j]|=1<<i
            bit+=1
    return g


def has_cycle(g,k):
    if k>len(g):
        return False
    def dfs(root,u,used,depth):
        if depth==k:
            return bool(g[u] & (1<<root))
        candidates=g[u]&~used
        while candidates:
            bit=candidates&-candidates
            candidates-=bit
            if dfs(root,bit.bit_length()-1,used|bit,depth+1):
                return True
        return False
    return any(dfs(root,root,(1<<(root+1))-1,1) for root in range(len(g)-k+1))


def run(n):
    root="/tmp/erdos64-reviewer/tool/usr/"
    cmd=["wsl.exe","-d","TheoremFactory-Checker","--","env",
         "LD_LIBRARY_PATH="+root+"lib/x86_64-linux-gnu:"+root+"lib",
         root+"bin/nauty-geng","-qcf","-d2","-D3",str(n),str((3*n-2)//2)]
    proc=subprocess.Popen(cmd,stdout=subprocess.PIPE)
    count=0
    after8=0
    digest=hashlib.sha256()
    for line in proc.stdout:
        digest.update(line)
        g=graph6(line.strip())
        assert len(g)==n
        assert sorted(v.bit_count() for v in g)==[2,2]+[3]*(n-2)
        count+=1
        if not has_cycle(g,8):
            after8+=1
            if not has_cycle(g,16):
                print("WITNESS",line.strip().decode(),flush=True)
                proc.terminate()
                return
    assert proc.wait()==0
    print(n,count,after8,0,digest.hexdigest(),flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("orders",nargs="+",type=int)
    for n in parser.parse_args().orders:
        run(n)
