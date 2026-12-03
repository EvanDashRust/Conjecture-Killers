"""Produce the 20-state high-girth twist-density certificate in Lean."""
from pathlib import Path
from verify_twist_spacing import main
D=Path(__file__).parent;H,P=main()
def lit(x):return str(x) if x>=0 else f'({x})'
def ar(a):return '#['+','.join(map(str,a))+']'
deps='\n'.join(f'  | {lit(i)}, {lit(j)} => {v}' for (i,j),v in P.items())
table=ar(ar(P.get((i,j),0)-P.get((j,i),0) for j in H) for i in H)
S=(D/'twist_spacing.in').read_text(encoding='utf-8').replace('@MS@',ar(map(lit,H))).replace('@TR@',table)
(D/'TwistSpacing.lean').write_text(S,encoding='utf-8')
