"""Does any edge of a small cubic graph meet every dyadic cycle?"""
import ctypes as ct
import gzip
import hashlib
import subprocess
import sys
from pathlib import Path
from time import perf_counter

HERE=Path(__file__).parent

def build():
    tool=Path(subprocess.check_output(["lean","--print-prefix"],text=True).strip())
    subprocess.run([str(tool/"bin"/"clang.exe"),"-O3","-shared","-fuse-ld=lld",
                    "-B"+str(tool/"lib"),"-L"+str(tool/"lib"),str(HERE/"edge_check.c"),
                    "-o",str(HERE/"edge_check.dll")],check=True)

def run(n,remote=False):
    lib=ct.CDLL(str(HERE/"edge_check.dll"))
    lib.check_lines.argtypes=[ct.c_char_p,ct.c_int,ct.c_int,ct.c_int,ct.POINTER(ct.c_int)]
    path=HERE/f"cub{n:02d}.g6"
    download=None
    if remote:
        url=f"https://houseofgraphs.org/data/cubics/Generated_graphs.{n:02d}.03.g6.gz"
        download=subprocess.Popen(["curl.exe","-fsSL","--max-time","3600",url],stdout=subprocess.PIPE)
        f=gzip.GzipFile(fileobj=download.stdout)
    elif path.is_file():
        f=path.open("rb")
    else:
        f=gzip.open(str(path)+".gz","rb")
    step=2+(n*(n-1)//2+5)//6
    md=hashlib.sha256()
    count=0
    start=perf_counter()
    with f:
        while block:=f.read(10000*step):
            records,remain=divmod(len(block),step)
            assert remain==0
            md.update(block)
            edge=ct.c_int(-1)
            res=lib.check_lines(block,n,records,step,ct.byref(edge))
            if res:
                if res<0: raise ValueError("malformed cubic graph input")
                print("HITTING EDGE",n,count+res,divmod(edge.value,32),
                      block[(res-1)*step:res*step].decode().strip(),flush=True)
                if download is not None:
                    download.terminate()
                return
            count+=records
            if count % 20000000==0:
                print(n,"processed",count,flush=True)
    if download is not None:
        assert download.wait()==0
    print(n,count,"no hitting edge",round(perf_counter()-start,2),md.hexdigest(),flush=True)

if __name__=="__main__":
    if not (HERE/"edge_check.dll").is_file():
        build()
    remote="--remote" in sys.argv
    for n in (v for v in sys.argv[1:] if v!="--remote"):
        run(int(n),remote)
