from pathlib import Path
p=Path('work/constructions')
s=(p/'OddWindingChecks.lean').read_text(encoding='utf-8')
front=s[:s.index('def reps :')]
routes=s[s.index('def routes :'):s.index('inductive Model where')]
methods=s[s.index('def actualCase'):s.index('def solves')]
keys=s[s.index('def caseKeys'):s.index('theorem models_0')]
out=(front+routes+methods+keys).replace('namespace OddWindingChecks','namespace OddWindingShort')
out+="""
def has (x : RouteCase) (k j : Nat) : Bool :=
  x.options.any (fun o => o.k==k && o.j==j)

/-- Strategy 1 is the ordinary single-lap barbell. For strategy 2 use (1,2)
unless the two transports agree up to sign, in which case use (2,2).
Strategy 3 similarly uses (3,3), with a local 5+5+6 winding if their common
order is three. All displayed options were separately checked against the
primitive circuits, stems, and the identical connector path. -/
def mechanism (x : RouteCase) : Nat :=
  if has x 1 1 then 1 else
  if has x 1 2 && has x 2 2 then 2 else
  let a := types.getD x.a default
  let lengths := spectra.getD a.spec []
  if has x 1 2 && has x 3 3 && lengths.contains 5 && lengths.contains 6 then 3 else 0

theorem elementary_odd_group_alternatives :
    routes.all (fun x => mechanism x != 0)=true ∧
    (routes.toList.filter (fun x => mechanism x==1)).length=493 ∧
    (routes.toList.filter (fun x => mechanism x==2)).length=56 ∧
    (routes.toList.filter (fun x => mechanism x==3)).length=1 := by decide +kernel

#print axioms actual_poles
#print axioms all_case_keys
#print axioms actual_winding_choices
#print axioms elementary_odd_group_alternatives
end OddWindingShort
"""
(p/'OddWindingShort.lean').write_text(out,encoding='utf-8')
