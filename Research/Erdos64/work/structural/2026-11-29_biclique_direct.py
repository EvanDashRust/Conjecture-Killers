"""Alternate proof terms which resolve one packed forced literal with one kernel reflexivity proof."""
from pathlib import Path
import runpy,sys
here=Path(__file__).resolve().parent; lib=runpy.run_path(str(here/'2026-11-29_biclique_packed.py'))
case=int(sys.argv[1]);offset=int(sys.argv[2]);cnt=int(sys.argv[3]) if len(sys.argv)>3 else 180
data,vals,pred,orig,adds=lib['db']['data_for'](case);dst=lib['dst'];base=f'Packed{case:02}'
idx={j:i for i,j in enumerate(orig)};num={j:lib['bits'](v) for j,v in vals.items()}
group=adds[offset:offset+cnt]
name=f'Direct{case:02}S{offset//180:03}';importsrc=f'{base}S{offset//180-1:03}' if offset else f'{base}Roots'
lines=['import DirectStep',f'import {importsrc}','namespace PackedPrimeCover',f'namespace Case{case:02}',
       'set_option maxRecDepth 8192','variable (v : Val) (h : ∀ i, Holds v (root i))','include h']
for k in group:
    a=set(vals[k]);expr=''
    for p in pred[k]:
        c=vals[p];rem=set(c)-a
        parent=f'(h {idx[p]})' if p in idx else f'(t{p} v h)'
        A=lib['bits'](a)
        if not rem:
            expr+=f'(weaken (a:={A}) (c:={num[p]}) rfl {parent})'
            break
        assert len(rem)==1;lit=rem.pop()
        expr+=f'(forceStep v {A} {num[p]} {abs(lit)-1} {str(lit>0).lower()} rfl {parent} '
        a.add(-lit)
    else:raise RuntimeError('missing conflict')
    expr+=')'*(expr.count('(')-expr.count(')'))
    lines.append(f'theorem t{k} : Holds v {num[k]} := {expr}')
if group[-1]==adds[-1]:lines+=[f'theorem no_assignment : False := by simpa [Holds] using t{group[-1]} v h','#print axioms no_assignment']
lines.extend([f'end Case{case:02}','end PackedPrimeCover'])
(dst/(name+'.lean')).write_text('\n'.join(lines)+'\n',encoding='utf8')
