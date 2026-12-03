"""Generate a short list of projected dyadic cycles covering all grounded assignments."""
from pathlib import Path
from collections import Counter
import ctypes as C,json
from time import perf_counter

HERE=Path(__file__).parent
lib=C.CDLL(str(HERE/'s3_h15.dll'))
def canonical(p):
    p=tuple(p);rev=p[::-1]
    return min(q[k:]+q[:k]for q in (p,rev)for k in range(len(p)))

def run():
    cap=4096;length=(C.c_int*cap)();walkdata=(C.c_int*(32*cap))()
    result=(C.c_int*32)();walks=[];clean=[];hist=Counter();start=perf_counter()
    for word in range(6**7):
        hit=lib.witness(word,len(walks),length,walkdata)
        if hit<0:
            k=lib.direct(word,result)
            if k==0:clean.append(word);continue
            hit=len(walks);w=canonical(a//3 for a in result[:k])
            assert w not in walks and hit<cap
            walks.append(w);length[hit]=k
            for j,a in enumerate(w):walkdata[32*hit+j]=a
            assert lib.witness(word,len(walks),length,walkdata)==hit
        hist[hit]+=1
        if word%50000==0:print(word,'walks',len(walks),'clean',clean,'sec',round(perf_counter()-start,2),flush=True)
    data=dict(grounded=6**7,clean=clean,walks=walks,first_hit_counts=list(hist[i] for i in range(len(walks))))
    (HERE/'s3_h15_certificate.json').write_text(json.dumps(data))
    print('clean',clean,'walks',len(walks),'lengths',Counter(map(len,walks)),'s',round(perf_counter()-start,2),flush=True)

if __name__=='__main__':run()
