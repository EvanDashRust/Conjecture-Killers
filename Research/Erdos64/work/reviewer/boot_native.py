"""Native-nauty breadth-first growth from k independent roots, in the WSL project toolchain."""
import argparse,ctypes as ct,json,time
from pathlib import Path

BASE=Path(__file__).resolve().parent


def run(k,limit,cap,cutoff,save,augment=None):
    dll=ct.CDLL(str(BASE/'boot_step.so'));dll.successors.argtypes=[ct.c_char_p,ct.c_int,ct.c_void_p]
    layer={bytes([63+k]+[63]*((k*(k-1)//2+5)//6))};result=[];start=time.monotonic();initial=k;prefix=f'boot_native_{k}'
    if augment:
        tokens=(BASE/augment).read_bytes().splitlines();old=tokens[0][0]-63;initial=old+1
        length=1+(initial*(initial-1)//2+5)//6
        layer={bytes([63+initial])+g[1:]+b'?'*(length-len(g)) for g in tokens};prefix=f'boot_augmented_{k}_{initial}'
    for n in range(initial,limit+1):
        stride=1+(n*(n+1)//2+5)//6;out=ct.create_string_buffer(n*(n-1)//2*stride)
        future=set();trans=0;cut=False
        for token in layer:
            a=dll.successors(token,cutoff,out);assert a>=0;trans+=a
            if a:
                block=out[:a*stride]
                future.update(block[i:i+stride] for i in range(0,len(block),stride))
                if len(future)>cap:cut=True;break
        result.append(dict(order=n,states=len(layer),moves=trans,next=len(future),complete=not cut,witness=min(layer).decode()))
        print(k,n,len(layer),trans,len(future),not cut,round(time.monotonic()-start,2),flush=True)
        if save or not future:(BASE/f'{prefix}_{n}.g6').write_bytes(b'\n'.join(sorted(layer))+b'\n')
        if cut or not future:break
        layer=future
    (BASE/f'{prefix}_summary.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('k',type=int);ap.add_argument('--order',type=int,default=60);ap.add_argument('--cap',type=int,default=5000000);ap.add_argument('--cutoff',type=int,default=64);ap.add_argument('--save',action='store_true');ap.add_argument('--augment');args=ap.parse_args();run(args.k,args.order,args.cap,args.cutoff,args.save,args.augment)
