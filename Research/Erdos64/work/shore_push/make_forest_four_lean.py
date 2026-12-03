"""Build small proof terms for the local d=4 chord/tree obstruction."""

from pathlib import Path

from forest_four_conflicts import data

HERE = Path(__file__).resolve().parent
head = '''import Lean

namespace FourDistanceForest

abbrev Edge := Nat × Nat
structure Rail where
  last : Nat
  additions : List (List Edge)

def hasEnd (v : Nat) (e : Edge) : Bool := e.1 == v || e.2 == v

def choices (g : Rail) (v : Nat) : List Nat :=
  (List.range g.additions.length).filter fun i => (g.additions[i]!).any (hasEnd v)

def selectedEdges (g : Rail) (ids : List Nat) : List Edge :=
  ids.flatMap fun i => (g.additions[i]?).getD []

def adjacent (g : Rail) (edges : List Edge) (u v : Nat) : Bool :=
  (u < g.last && u+1 == v) || (v < g.last && v+1 == u) ||
    edges.any (fun p => (p.1 == u && p.2 == v) || (p.1 == v && p.2 == u))

def conflict (g : Rail) (ids circuit : List Nat) : Bool :=
  let edges := selectedEdges g ids
  let valid := ids.eraseDups.length == ids.length && ids.all (fun i => i < g.additions.length)
  valid && if circuit.isEmpty then
    [0,g.last].any fun v => (edges.filter (hasEnd v)).length ≥ 2
  else
    (circuit.length == 4 || circuit.length == 8) &&
    circuit.eraseDups.length == circuit.length &&
    (circuit.zip (circuit.drop 1 ++ circuit.take 1)).all
      (fun p => adjacent g edges p.1 p.2)

def AllOn (on : Nat → Prop) : List Nat → Prop
  | [] => True
  | i :: is => on i ∧ AllOn on is

def AnyOn (on : Nat → Prop) : List Nat → Prop
  | [] => False
  | i :: is => on i ∨ AnyOn on is

def Covers (g : Rail) (on : Nat → Prop) : Prop :=
  ∀ v, v ≤ g.last → AnyOn on (choices g v)

def Safe (g : Rail) (on : Nat → Prop) : Prop :=
  ∀ ids circuit, conflict g ids circuit = true → ¬AllOn on ids
'''


def llist(items):
    return '[' + ','.join(str(x) for x in items) + ']'


def section(b):
    features, forbidden = data(b)
    minimal = []
    for mask in sorted(forbidden, key=int.bit_count):
        if mask.bit_count() <= 3 and not any(mask & old == old for old in minimal):
            minimal.append(mask)
    fs = range(len(features))
    active = [[i for i, (_, _, feet) in enumerate(features) if v in feet] for v in range(b+1)]
    tree = {}
    def visit(mask):
        if mask in tree:
            return
        bad = next((pat for pat in minimal if pat & mask == pat),None)
        if bad is not None:
            tree[mask] = ('bad', bad)
            return
        missing = [v for v in range(b+1) if not any(mask >> i & 1 for i in active[v])]
        assert missing
        v = min(missing, key=lambda v: len(active[v]))
        tree[mask] = ('split', v)
        for i in active[v]:
            visit(mask | (1 << i))
    visit(0)
    dst = []
    dst.append(f'def rail{b} : Rail := ⟨{b},[' +
               ','.join(llist([f'({a},{z})' for a,z in edges]) for _, edges, _ in features) + ']⟩')
    safety = 'hs' if any(kind == 'bad' for kind, _ in tree.values()) else '_hs'
    dst.append(f'theorem exclude{b} (on : Nat → Prop) (hc : Covers rail{b} on) ({safety} : Safe rail{b} on) : False := by')
    for v in sorted({x for kind,x in tree.values() if kind == 'split'}):
        dst.append(f'  have c{v} : AnyOn on {llist(active[v])} := hc {v} (by decide +kernel)')
    for bad in sorted({x for kind,x in tree.values() if kind == 'bad'}):
        ids = [i for i in fs if bad >> i & 1]
        dst.append(f'  have b{bad} : ¬ AllOn on {llist(ids)} := hs {llist(ids)} {llist(forbidden[bad])} (by decide +kernel)')
    for mask in sorted(tree, key=lambda x: (-x.bit_count(),x)):
        ids = [i for i in fs if mask >> i & 1]
        args = ''.join(f' (h{i} : on {i})' for i in ids)
        kind, n = tree[mask]
        if kind == 'bad':
            parts = [f'h{i}' for i in fs if n >> i & 1] + ['trivial']
            dst.append(f'  have r{mask}{args} : False := b{n} ⟨' + ','.join(parts) + '⟩')
        else:
            dst.append(f'  have r{mask}{args} : False := by')
            opts = active[n]
            if not opts:
                dst.append(f'    exact c{n}')
                continue
            dst.append(f'    have h := c{n}')
            dst.append('    rcases h with ' + ' | '.join([f'h{i}' for i in opts] + ['hfalse']))
            for i in opts:
                child = mask | (1 << i)
                dst.append(f'    · exact r{child} ' + ' '.join(f'h{j}' for j in fs if child >> j & 1))
            dst.append('    · exact hfalse')
    dst.extend(['  exact r0', f'#print axioms exclude{b}'])
    return '\n'.join(dst)


if __name__ == '__main__':
    content = head + '\n\n' + '\n\n'.join(section(b) for b in range(4,9)) + '\n\nend FourDistanceForest\n'
    (HERE / 'FourDistanceForest.lean').write_text(content,encoding='utf-8')
