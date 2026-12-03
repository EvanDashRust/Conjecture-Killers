"""Finite local proof search for phase profiles of period six, slope +1."""
from itertools import product, combinations
from collections import Counter
from pathlib import Path
import ctypes, subprocess, sys

here = Path(__file__).resolve().parent
c_source = r"""
static int mag(int x) { return x<0?-x:x; }
static int power(int x) { return x>0 && !(x&(x-1)); }
__declspec(dllexport) int first(const int *d,int span,int far) {
 int p[160]; for(int i=0;i<6+span;++i)p[i]=6*(i/6)+d[i%6];
 for(int h=1;h<=span;++h)for(int i=0;i<6;++i){
  int l=i+h;
  if((!far || !((i-l)&1)) && power(2+h+mag(p[l]-p[i])))return h;
  for(int j=i+1;j<l-1;++j)for(int k=j+1;k<l;++k){
   if(far && (((i&1)+(j&1)+(k&1)+(l&1))!=2 || ((i-j)&1)==0))continue;
   int u=mag(p[i]-p[j])+mag(p[k]-p[l]);
   int v=mag(p[i]-p[k])+mag(p[j]-p[l]);
   int w=mag(p[i]-p[l])+mag(p[j]-p[k]);
   int z=(v<w?v:w);
   if(z<u && power(4+j-i+l-k+z)) return h;
  }
 }
 return 0;
}
"""

def build():
    src=here/'two_rim_profiles_local.c'; src.write_text(c_source)
    dll=src.with_suffix('.dll')
    tool=Path(subprocess.check_output(['lean','+leanprover/lean4:v4.33.1','--print-prefix'],text=True).strip())
    subprocess.run([str(tool/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld',
                   '-B'+str(tool/'lib'),'-L'+str(tool/'lib'),str(src),'-o',str(dll)],check=True)
    return ctypes.CDLL(str(dll)).first


def profiles():
    # If any forward ten-step increment on either strand exceeds 24, there is
    # a 32-cycle rectangle with outer sides 2 and inner sides 12. Otherwise,
    # three successive increments are positive, sum to 30 modulo n and ≤72.
    for a,b in product(range(1,25), repeat=2):
        if not 1 <= 30-a-b <= 24: continue
        D=(0,a+b-18,a-6)
        if len(set(d%6 for d in D))==3:yield D


def run(span,phase_bound):
    first=build(); data=(ctypes.c_int*6)()
    groups={}
    for A in profiles():
        mask=sum(1<<(t%6) for t in A); groups.setdefault(mask,[]).append(A)
    span_hist=Counter(); missing=[]
    for b in [*range(-phase_bound,phase_bound+1),*range(600,606)]:
        far=b>=600
        for mask, outer in groups.items():
            inner_mask=((mask>> (b%6)) | (mask<<(6-(b%6)))) & 63
            for A,B in product(outer,groups.get(63^inner_mask,[])):
                data[:]=(A[0],B[0]+b,A[1],B[1]+b,A[2],B[2]+b)
                h=first(data,span,far)
                span_hist[h]+=1
                if not h and len(missing)<30:missing.append(tuple(data))
        if b%20==0: print('phase',b,'unresolved',span_hist[0],flush=True)
    print('span histogram', dict(sorted(span_hist.items())), 'missing examples', missing,flush=True)

if __name__=='__main__': run(*map(int,sys.argv[1:]))
