"""Check a full replay or rerun Clarence's solver from its verified Git blob.

Python 3.10+, Git and a compiler supporting C++20 and unsigned __int128.
With --check-only the named working directory must already contain 29
files visit-2.txt through visit-30.txt, each the raw stdout for one row.
Otherwise the working directory must be new. Failure or a timeout is fatal.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import os
import re
import subprocess

REV="83e99751b8085c296490ca4aa04f5306bbf27ccf"
BASE="Research/Erdos64/work/clarence/M32_cert/"
SOURCE="search128_min_edge_M.cpp"
DIGEST="c910f9f174235e88f134feb48ec9ea55ac220d902cd33bd6852a10f62e3958be"
HERE=Path(__file__).resolve().parent


def blob(name):
    return subprocess.check_output(["git","show",REV+":"+BASE+name],cwd=HERE)


def inputs():
    files={}
    for row in blob("SHA256SUMS").decode().splitlines():
        h,name=row.split()
        assert name==Path(name).name
        data=blob(name)
        assert sha256(data).hexdigest()==h
        files[name]=data
    assert len(files)==4 and sha256(files[SOURCE]).hexdigest()==DIGEST
    return files


def parse(line):
    m=re.fullmatch(r"\[min_edge_M\] 2 (\d+) max_n=31 ((?:\d+ ){6})CLOSED \([0-9.eE+-]+s\)",
                   line.strip())
    assert m,line
    b=int(m[1])
    counts=tuple(map(int,m[2].split()))
    nodes,leaves,chords,tripods,depth,order=counts
    assert nodes==1+chords+tripods and 1<=leaves<=nodes
    assert b+1<=order<=31 and 0<=depth<nodes
    return b,counts


def verify(root,files):
    heavy=dict(parse(line) for line in files["M31_exact_full.log"].decode().splitlines()
               if line.startswith("[min_edge_M]"))
    assert set(heavy)==set(range(23,31))
    rows=["commit "+REV,"source SHA256 "+DIGEST,
          "b nodes leaves chords tripods depth max_order"]
    totals=[0]*4
    for b in range(2,31):
        key,row=parse((root/f"visit-{b}.txt").read_text(encoding="utf8"))
        assert key==b
        if b in heavy:
            assert heavy[b]==row
        for i in range(4):
            totals[i]+=row[i]
        rows.append(" ".join(map(str,(b,*row))))
    assert totals[0]==29+totals[2]+totals[3]
    rows.append("all 29 CLOSED, eight published counts matched")
    rows.append("totals "+" ".join(map(str,totals)))
    return "\n".join(rows)+"\n"


def main():
    if not __debug__:
        raise RuntimeError("Keep Python assertions on")
    ap=argparse.ArgumentParser()
    ap.add_argument("--work",type=Path,required=True)
    ap.add_argument("--check-only",action="store_true")
    ap.add_argument("--cxx",default="g++",help="compiler path or name")
    ap.add_argument("--zig",action="store_true",help="call the compiler as zig c++")
    ap.add_argument("--threads",type=int,default=3)
    ap.add_argument("--seconds",type=int,default=1800,help="limit for each b separately")
    a=ap.parse_args()
    root=a.work.resolve()
    files=inputs()
    if not a.check_only:
        assert 1<=a.threads and a.seconds>=1
        root.mkdir(parents=True,exist_ok=False)
        source=root/SOURCE
        source.write_bytes(files[SOURCE])
        exe=root/("clarence.exe" if os.name=="nt" else "clarence")
        cmd=[a.cxx]+(["c++"] if a.zig else [])
        subprocess.run(cmd+["-std=c++20","-O3","-pthread",str(source),"-o",str(exe)],
                       cwd=root,check=True)
        for b in range(2,31):
            cmd=[str(exe),"ordinary_cap",str(b),"31","0",str(a.threads),
                 str(a.seconds),str(int(b<=10)),"1"]
            p=subprocess.run(cmd,cwd=root,capture_output=True,check=True)
            line=p.stdout.decode()
            assert parse(line)[0]==b
            (root/f"visit-{b}.txt").write_bytes(p.stdout)
            print(line.strip(),flush=True)
    result=verify(root,files)
    print(result,end="")
    assert result==(HERE/"clarence_m32_replay.txt").read_text(encoding="utf8")


if __name__=="__main__":
    main()
