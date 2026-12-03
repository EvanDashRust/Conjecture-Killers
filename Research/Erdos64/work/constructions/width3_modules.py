"""Compile closed finite certificates in independent Lean modules to bound memory."""
import concurrent.futures,os,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).parent
OUT=HERE/'width_kernel'
LEAN=Path.home()/'.elan/toolchains/leanprover--lean4---v4.33.1/bin/lean.exe'
def execute(name):
    env=dict(os.environ,LEAN_PATH=str(OUT.resolve()))
    result=subprocess.run([str(LEAN),'-j1','-M','1500','-o',name+'.olean',name+'.lean'],
                          cwd=OUT,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf8',errors='replace')
    if result.returncode:
        print('ERROR',name,result.returncode,result.stdout[-1500:],flush=True);return False
    return True
def run():
    OUT.mkdir(exist_ok=True)
    raw=(HERE/'WidthThreeLookupMicro.lean').read_text(encoding='utf8')
    a=raw.index('private theorem c0 ');b=raw.index('private theorem a0 ')
    pre=raw[:a].replace('private def p','def p').replace('private theorem inLayer','theorem inLayer')
    pre+='\nend WidthThree\n'
    (OUT/'WidthPrelude.lean').write_text(pre,encoding='utf8')
    print('prelude',len(pre),flush=True)
    if not execute('WidthPrelude'):return
    thems=raw[a:b].strip().splitlines()
    names=[]
    for first in range(0,len(thems),8):
        name=f'WidthRows{first:03}';names.append(name)
        body='import WidthPrelude\nnamespace WidthThree\nset_option maxRecDepth 20000\nset_option maxHeartbeats 4000000\n'
        body+='\n'.join(thems[first:first+8]).replace('private theorem c','theorem c')+'\nend WidthThree\n'
        (OUT/(name+'.lean')).write_text(body,encoding='utf8')
    final='\n'.join('import '+name for name in names)+'\nnamespace WidthThree\nset_option maxRecDepth 20000\nset_option maxHeartbeats 8000000\n'+raw[b:]
    (OUT/'WidthConclusion.lean').write_text(final,encoding='utf8')
    with concurrent.futures.ThreadPoolExecutor(max_workers=4)as pool:
        for i,good in enumerate(pool.map(execute,names)):
            if not good:raise RuntimeError(names[i])
            if i%8==0:print('checked batches',i+1,'/',len(names),flush=True)
    if execute('WidthConclusion'):print('KERNEL CERTIFICATE COMPLETE',flush=True)
if __name__=='__main__':run()
