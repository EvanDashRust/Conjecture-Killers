"""Speed the finite Lean checks with a balanced lookup of proposed cycle witnesses.
Lean checks every returned list against the actual adjacency and the host theorem
does not assume anything about the table.
"""
from pathlib import Path
from width3_hints import data
HERE=Path(__file__).parent


def tree(items):
    if len(items)==1:
        code,xs=items[0]
        return 'if k == '+str(code)+' then ['+','.join(map(str,xs))+'] else []'
    j=len(items)//2
    return '(if k < '+str(items[j][0])+' then '+tree(items[:j])+' else '+tree(items[j:])+')'


def make():
    _,hints=data()
    src=(HERE/'WidthThree.lean').read_text(encoding='utf8')
    a=src.index('/-- Enumerate simple paths')
    b=src.index('def layer :',a)
    lookup='private def cycleHint (k : Nat) : List Nat :=\n  '+tree(sorted(hints.items()))+'\n\n'
    fingerprint='''private def rowCode (rows : List (List Nat)) : Nat :=
  rows.zipIdx.foldl (fun sofar q =>
    q.1.foldl (fun code u =>
      if u < q.2 then code + (1 <<< (q.2 * (q.2-1) / 2 + u)) else code) sofar) 0

def clean (p : Prefix) : Bool :=
  !smallCycle (edge p.rows) (cycleHint (rowCode p.rows))

'''
    src=src[:a]+lookup+fingerprint+src[b:]
    src=src.replace('    obtain ⟨xs, _, valid⟩ := List.any_eq_true.mp found\n    exact noCycle xs (monotoneCycle inc valid)',
                    '    exact noCycle _ (monotoneCycle inc found)')
    (HERE/'WidthThreeLookup.lean').write_text(src,encoding='utf8')
    # Split the finite computations across individual prefix facts.
    raw=(HERE/'WidthThreeChecked.lean').read_text(encoding='utf8')
    raw=src[:src.index('set_option maxRecDepth 100000 in')]+raw[raw.index('set_option maxRecDepth 20000'):]
    (HERE/'WidthThreeLookupMicro.lean').write_text(raw,encoding='utf8')
    print('validated proposal slots',len(hints))


if __name__=='__main__':
    make()
