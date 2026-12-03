"""Specialize the checked voltage certificate construction to the three H7A chords."""
from pathlib import Path
import re,shutil,subprocess,sys
here=Path(__file__).parent;src=here/'h15_kernel';out=here/'h7_kernel';out.mkdir(exist_ok=True)
def read(n):return (src/n).read_text(encoding='utf-8')
def write(n,s):(out/n).write_text(s,encoding='utf-8')
def adapt(s):
    return s.replace('H15','H7A').replace('Fin 7','Fin rankTMP').replace('Fin 15','Fin 7').replace('rankTMP','3').replace('finRange 7','finRange 3')
tree=[(0,5),(0,6),(1,3),(1,5),(2,4),(2,6)];chords=[(3,4),(3,5),(4,6)]
s=adapt(read('AbelianVoltageWalk.lean'))
s=re.sub(r'(def edges : List \(Nat × Nat\) :=\s+).*?(\n\ndef base)',lambda m:m[1]+str(tree+chords)+m[2],s,flags=re.S)
s=re.sub(r'(def chord .*?match i.val with\n).*?(\n\nabbrev Row)',lambda m:m[1]+'  | 0 => (3,4)\n  | 1 => (3,5)\n  | _ => (4,6)'+m[2],s,flags=re.S)
write('AbelianVoltageWalk.lean',s)
s=adapt(read('H15Methods.lean')).replace('a b c d e f g : ℤ','a b c : ℤ').replace('| 2 => c | 3 => d | 4 => e | 5 => f | _ => g','| _ => c')
write('H7AMethods.lean',s)
s=adapt(read('H15FactorMethods.lean')).replace(' + r 3*c 3 + r 4*c 4 + r 5*c 5 + r 6*c 6','')
s=re.sub(r' \+\n    r 3 • unitRow 3 .*?unitRow 6','',s)
s=s.replace(' ∨ j=3 ∨ j=4 ∨ j=5 ∨ j=6','').replace('rfl|rfl|rfl|rfl|rfl|rfl|rfl','rfl|rfl|rfl')
paths={0:[0]}
while len(paths)<7:
    for a,b in tree:
        if a in paths and b not in paths:paths[b]=paths[a]+[b]
        if b in paths and a not in paths:paths[a]=paths[b]+[a]
ps='\n'.join(f'  | {i if i<6 else "_"} => {paths[i]}' for i in range(7))
s=re.sub(r'(def treePath .*?match x.val with\n).*?(\n\ndef pathCount)',lambda m:m[1]+ps+m[2],s,flags=re.S)
write('H7AFactorMethods.lean',s)
write('H7AGauge.lean',adapt(read('H15Gauge.lean')))
write('H7AUngrounded.lean',adapt(read('H15Ungrounded.lean')).replace('Fin 21','Fin 9').replace('% 15','% 7'))
s=read('generate.py').replace('h15_checked_combinations','a7_checked_combinations').replace('H15','H7A')
s=re.sub(r'edges=\[.*?tree=edges\[:14\]',f'edges={tree+chords}\nchords=edges[6:];tree=edges[:6]',s,flags=re.S)
s=s.replace('range(15)','range(7)').replace('(0,)*7','(0,)*3').replace('range(12)','range(1)').replace('seven chord','three chord')
write('generate.py',s);write('replay.py',read('replay.py').replace('H15','H7A'))
for name in ['lean-toolchain']:shutil.copy2(src/name,out/name)
shutil.copy2(here/'a7_checked_combinations.json',out/'a7_checked_combinations.json')
subprocess.run([sys.executable,str(out/'generate.py')],check=True)
