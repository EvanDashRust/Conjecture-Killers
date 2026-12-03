"""Generate independent closed-kernel calculations per concrete prefix;
aggregate the verified transitions without recursively recomputing layers."""
from pathlib import Path
from itertools import combinations
from fold import find_cycles
from width3_hints import encode
import sys
HERE=Path(__file__).parent
def powers(xs):
    if not xs:return [()]
    prev=powers(xs[1:])
    return prev+[(xs[0],)+r for r in prev]
def tables():
    nodes=[((),())];levels=[[0]];ids={nodes[0]:0};steps={}
    for n in range(11):
        layer=[]
        for m in levels[-1]:
            adj,bd=nodes[m];out=[]
            for sel in powers(bd):
                child=tuple((n,)+r if i in sel else r for i,r in enumerate(adj))+(sel,)
                offered=bd+(n,);need={i for i in offered if len(child[i])<3}
                if len(need)>3 or any(next(find_cycles(child,d,1),None) for d in (4,8)):continue
                for kept in powers(offered):
                    if len(kept)>3 or not need.issubset(kept):continue
                    z=(child,kept)
                    if z not in ids:ids[z]=len(nodes);nodes.append(z)
                    out.append(ids[z])
            steps[m]=out;layer+=out
        levels.append(layer)
    return nodes,levels,steps
def literal(x):
    if isinstance(x,int):return str(x)
    return '['+','.join(literal(t) for t in x)+']'
def names(xs):
    return '['+','.join(f'p{v}' for v in xs)+']'
def make():
    nodes,levels,steps=tables()
    src=(HERE/'WidthThree.lean').read_text(encoding='utf8')
    begin=src.index('set_option maxRecDepth 100000 in')
    tail=src.index('private theorem stopsAfter')
    lines=[src[:begin],'set_option maxRecDepth 20000','set_option linter.unusedSimpArgs false']
    for j,(g,bd) in enumerate(nodes):
        lines.append(f'private def p{j} : Prefix := ⟨{literal(g)},{literal(bd)}⟩')
    for j,out in steps.items():
        lines.append(f'private theorem c{j} : (next p{j}).filter clean = {names(out)} := by decide +kernel')
    lines.append('private theorem a0 : layer 0 = [p0] := rfl')
    for k in range(1,12):
        old=levels[k-1];ts=','.join('c'+str(v) for v in old)
        lines.append(f'private theorem a{k} : layer {k} = {names(levels[k])} := by\n'
             f'  rw [show {k} = {k-1}+1 from rfl, layer, a{k-1}, List.filter_flatMap]\n'
             f'  simp only [List.flatMap_cons, List.flatMap_nil, {ts}, List.nil_append, List.cons_append]')
    lines.append('private theorem stops : layer 11 = [] := a11')
    for k in range(1,11):
        lines.append(f'private theorem open{k} : (layer {k}).all (fun p => !p.boundary.isEmpty) = true := by rw [a{k}]; decide +kernel')
    lines.append('private theorem unfinished : ∀ i : Fin 11, 0 < i.val →\n    (layer i.val).all (fun p => !p.boundary.isEmpty) = true := by\n  intro i hi\n  have h := i.isLt\n  have cases : '+ ' ∨ '.join(f'i.val = {k}' for k in range(1,11))+' := by omega\n  rcases cases with '+ ' | '.join('h'+str(k) for k in range(1,11)))
    for k in range(1,11):lines.append(f'  · rw [h{k}]; exact open{k}')
    lines.append(src[tail:])
    (HERE/'WidthThreeChecked.lean').write_text('\n'.join(lines),encoding='utf8')
    print(len(nodes),[len(l) for l in levels])
if __name__=='__main__':make()
