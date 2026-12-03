from pathlib import Path
import json
P=Path("work/constructions")
W=json.loads(Path("work/structural/2026-11-29_class2_integer_witnesses.json").read_text())
for name,r in W.items():
 d=len(r['coefficients_for_basis_multiple']);b=r['basis_multiple']
 s=['import ClassTwoLattice',f'import ClassTwo{name}Data',f'namespace ClassTwoData.{name}','open ClassTwoLattice ClassTwoTheta','set_option maxHeartbeats 10000000','set_option maxRecDepth 100000']
 for j,terms in enumerate(r['coefficients_for_basis_multiple']):
  a='['+','.join('('+str(i)+','+str(q)+')'for i,q in terms)+']'
  s += [f'def t{j} : List (Nat × ℤ) := {a}',
        f'theorem span{j} : (combine wedges t{j} : Vec {d}) = ({b} : ℤ) • basis {j} := by',
        '  funext u; revert u; decide']
 s += [f'theorem basis_multiple (j : Fin {d}) : ∃ terms : List (Nat × ℤ),',
       f'    (combine wedges terms : Vec {d}) = ({b} : ℤ) • basis j := by',
       '  obtain ⟨j,hj⟩ := j',f'  have h : '+ ' ∨ '.join(f'j={i}'for i in range(d))+' := by omega',
       '  rcases h with '+'|'.join('rfl'for _ in range(d))]
 for i in range(d):s.append(f'  · exact ⟨t{i},span{i}⟩')
 s += [f'theorem every_geometry : ∀ r ∈ rows, geometry r=true := by decide',
       f'theorem commutators_killed {{B : Type*}} [AddCommGroup B] (f : Vec {d} →+ B)',
       '    (kill : ∀ i : Nat, f (vector (rows.map (wedge chords)) i)=0)'+ (' (two : ∀ x : B, (2 : ℤ) • x=0 → x=0)'if b==2 else ''),
       f'    (j : Fin {d}) : f (basis j)=0 := by',
       '  obtain ⟨terms, h⟩ := basis_multiple j',
       '  rw [computed_wedges] at kill',
       '  have z := killed f wedges kill terms',
       '  rw [h, map_zsmul] at z']
 s += ['  simpa using z' if b==1 else '  exact two _ z','#print axioms basis_multiple','#print axioms commutators_killed',f'end ClassTwoData.{name}']
 (P/f'ClassTwo{name}Lattice.lean').write_text('\n'.join(s)+'\n',encoding='utf-8')
