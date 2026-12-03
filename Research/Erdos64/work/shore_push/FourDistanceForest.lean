import Lean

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


def rail4 : Rail := ⟨4,[]⟩
theorem exclude4 (on : Nat → Prop) (hc : Covers rail4 on) (_hs : Safe rail4 on) : False := by
  have c0 : AnyOn on [] := hc 0 (by decide +kernel)
  have r0 : False := by
    exact c0
  exact r0
#print axioms exclude4

def rail5 : Rail := ⟨5,[[(0,2)],[(1,3)],[(2,4)],[(3,5)]]⟩
theorem exclude5 (on : Nat → Prop) (hc : Covers rail5 on) (hs : Safe rail5 on) : False := by
  have c0 : AnyOn on [0] := hc 0 (by decide +kernel)
  have c1 : AnyOn on [1] := hc 1 (by decide +kernel)
  have b3 : ¬ AllOn on [0,1] := hs [0,1] [0,1,3,2] (by decide +kernel)
  have r3 (h0 : on 0) (h1 : on 1) : False := b3 ⟨h0,h1,trivial⟩
  have r1 (h0 : on 0) : False := by
    have h := c1
    rcases h with h1 | hfalse
    · exact r3 h0 h1
    · exact hfalse
  have r0 : False := by
    have h := c0
    rcases h with h0 | hfalse
    · exact r1 h0
    · exact hfalse
  exact r0
#print axioms exclude5

def rail6 : Rail := ⟨6,[[(0,2)],[(1,3)],[(2,4)],[(3,5)],[(4,6)]]⟩
theorem exclude6 (on : Nat → Prop) (hc : Covers rail6 on) (hs : Safe rail6 on) : False := by
  have c0 : AnyOn on [0] := hc 0 (by decide +kernel)
  have c1 : AnyOn on [1] := hc 1 (by decide +kernel)
  have b3 : ¬ AllOn on [0,1] := hs [0,1] [0,1,3,2] (by decide +kernel)
  have r3 (h0 : on 0) (h1 : on 1) : False := b3 ⟨h0,h1,trivial⟩
  have r1 (h0 : on 0) : False := by
    have h := c1
    rcases h with h1 | hfalse
    · exact r3 h0 h1
    · exact hfalse
  have r0 : False := by
    have h := c0
    rcases h with h0 | hfalse
    · exact r1 h0
    · exact hfalse
  exact r0
#print axioms exclude6

def rail7 : Rail := ⟨7,[[(0,2)],[(0,4)],[(1,3)],[(1,5)],[(2,4)],[(2,6)],[(3,5)],[(3,7)],[(4,6)],[(5,7)],[(0,8),(3,8),(8,9),(3,9),(6,9)],[(1,10),(4,10),(10,11),(4,11),(7,11)]]⟩
theorem exclude7 (on : Nat → Prop) (hc : Covers rail7 on) (hs : Safe rail7 on) : False := by
  have c0 : AnyOn on [0,1,10] := hc 0 (by decide +kernel)
  have c1 : AnyOn on [2,3,11] := hc 1 (by decide +kernel)
  have c2 : AnyOn on [0,4,5] := hc 2 (by decide +kernel)
  have c5 : AnyOn on [3,6,9] := hc 5 (by decide +kernel)
  have c6 : AnyOn on [5,8,10] := hc 6 (by decide +kernel)
  have c7 : AnyOn on [7,9,11] := hc 7 (by decide +kernel)
  have b5 : ¬ AllOn on [0,2] := hs [0,2] [0,1,3,2] (by decide +kernel)
  have b6 : ¬ AllOn on [1,2] := hs [1,2] [0,1,3,4] (by decide +kernel)
  have b10 : ¬ AllOn on [1,3] := hs [1,3] [0,1,5,4] (by decide +kernel)
  have b40 : ¬ AllOn on [3,5] := hs [3,5] [1,2,6,5] (by decide +kernel)
  have b384 : ¬ AllOn on [7,8] := hs [7,8] [3,4,6,7] (by decide +kernel)
  have b768 : ¬ AllOn on [8,9] := hs [8,9] [4,5,7,6] (by decide +kernel)
  have b1025 : ¬ AllOn on [0,10] := hs [0,10] [] (by decide +kernel)
  have b1028 : ¬ AllOn on [2,10] := hs [2,10] [0,1,3,4,5,6,9,8] (by decide +kernel)
  have b1040 : ¬ AllOn on [4,10] := hs [4,10] [0,1,2,4,5,6,9,8] (by decide +kernel)
  have b1056 : ¬ AllOn on [5,10] := hs [5,10] [0,1,2,6,5,4,3,8] (by decide +kernel)
  have b2050 : ¬ AllOn on [1,11] := hs [1,11] [0,1,10,4] (by decide +kernel)
  have b2056 : ¬ AllOn on [3,11] := hs [3,11] [1,2,3,4,11,7,6,5] (by decide +kernel)
  have b2112 : ¬ AllOn on [6,11] := hs [6,11] [1,2,3,5,6,7,11,10] (by decide +kernel)
  have b2304 : ¬ AllOn on [8,11] := hs [8,11] [1,2,3,4,6,7,11,10] (by decide +kernel)
  have b2560 : ¬ AllOn on [9,11] := hs [9,11] [] (by decide +kernel)
  have b3072 : ¬ AllOn on [10,11] := hs [10,11] [0,1,10,4,5,6,9,8] (by decide +kernel)
  have r393 (h0 : on 0) (h3 : on 3) (h7 : on 7) (h8 : on 8) : False := b384 ⟨h7,h8,trivial⟩
  have r777 (h0 : on 0) (h3 : on 3) (h8 : on 8) (h9 : on 9) : False := b768 ⟨h8,h9,trivial⟩
  have r2313 (h0 : on 0) (h3 : on 3) (h8 : on 8) (h11 : on 11) : False := b2304 ⟨h8,h11,trivial⟩
  have r41 (h0 : on 0) (h3 : on 3) (h5 : on 5) : False := b40 ⟨h3,h5,trivial⟩
  have r265 (h0 : on 0) (h3 : on 3) (h8 : on 8) : False := by
    have h := c7
    rcases h with h7 | h9 | h11 | hfalse
    · exact r393 h0 h3 h7 h8
    · exact r777 h0 h3 h8 h9
    · exact r2313 h0 h3 h8 h11
    · exact hfalse
  have r1033 (h0 : on 0) (h3 : on 3) (h10 : on 10) : False := b1025 ⟨h0,h10,trivial⟩
  have r1048 (h3 : on 3) (h4 : on 4) (h10 : on 10) : False := b1040 ⟨h4,h10,trivial⟩
  have r1064 (h3 : on 3) (h5 : on 5) (h10 : on 10) : False := b1056 ⟨h5,h10,trivial⟩
  have r2057 (h0 : on 0) (h3 : on 3) (h11 : on 11) : False := b2056 ⟨h3,h11,trivial⟩
  have r2113 (h0 : on 0) (h6 : on 6) (h11 : on 11) : False := b2112 ⟨h6,h11,trivial⟩
  have r2561 (h0 : on 0) (h9 : on 9) (h11 : on 11) : False := b2560 ⟨h9,h11,trivial⟩
  have r5 (h0 : on 0) (h2 : on 2) : False := b5 ⟨h0,h2,trivial⟩
  have r6 (h1 : on 1) (h2 : on 2) : False := b6 ⟨h1,h2,trivial⟩
  have r9 (h0 : on 0) (h3 : on 3) : False := by
    have h := c6
    rcases h with h5 | h8 | h10 | hfalse
    · exact r41 h0 h3 h5
    · exact r265 h0 h3 h8
    · exact r1033 h0 h3 h10
    · exact hfalse
  have r10 (h1 : on 1) (h3 : on 3) : False := b10 ⟨h1,h3,trivial⟩
  have r1028 (h2 : on 2) (h10 : on 10) : False := b1028 ⟨h2,h10,trivial⟩
  have r1032 (h3 : on 3) (h10 : on 10) : False := by
    have h := c2
    rcases h with h0 | h4 | h5 | hfalse
    · exact r1033 h0 h3 h10
    · exact r1048 h3 h4 h10
    · exact r1064 h3 h5 h10
    · exact hfalse
  have r2049 (h0 : on 0) (h11 : on 11) : False := by
    have h := c5
    rcases h with h3 | h6 | h9 | hfalse
    · exact r2057 h0 h3 h11
    · exact r2113 h0 h6 h11
    · exact r2561 h0 h9 h11
    · exact hfalse
  have r2050 (h1 : on 1) (h11 : on 11) : False := b2050 ⟨h1,h11,trivial⟩
  have r3072 (h10 : on 10) (h11 : on 11) : False := b3072 ⟨h10,h11,trivial⟩
  have r1 (h0 : on 0) : False := by
    have h := c1
    rcases h with h2 | h3 | h11 | hfalse
    · exact r5 h0 h2
    · exact r9 h0 h3
    · exact r2049 h0 h11
    · exact hfalse
  have r2 (h1 : on 1) : False := by
    have h := c1
    rcases h with h2 | h3 | h11 | hfalse
    · exact r6 h1 h2
    · exact r10 h1 h3
    · exact r2050 h1 h11
    · exact hfalse
  have r1024 (h10 : on 10) : False := by
    have h := c1
    rcases h with h2 | h3 | h11 | hfalse
    · exact r1028 h2 h10
    · exact r1032 h3 h10
    · exact r3072 h10 h11
    · exact hfalse
  have r0 : False := by
    have h := c0
    rcases h with h0 | h1 | h10 | hfalse
    · exact r1 h0
    · exact r2 h1
    · exact r1024 h10
    · exact hfalse
  exact r0
#print axioms exclude7

def rail8 : Rail := ⟨8,[[(0,2)],[(0,4)],[(0,5)],[(1,3)],[(1,5)],[(1,6)],[(2,4)],[(2,6)],[(2,7)],[(3,5)],[(3,7)],[(3,8)],[(4,6)],[(4,8)],[(5,7)],[(6,8)],[(0,9),(3,9),(9,10),(3,10),(6,10)],[(0,11),(3,11),(11,12),(3,12),(7,12)],[(0,13),(4,13),(13,14),(4,14),(7,14)],[(1,15),(4,15),(15,16),(4,16),(7,16)],[(1,17),(4,17),(17,18),(4,18),(8,18)],[(1,19),(5,19),(19,20),(5,20),(8,20)],[(2,21),(5,21),(21,22),(5,22),(8,22)]]⟩
theorem exclude8 (on : Nat → Prop) (hc : Covers rail8 on) (hs : Safe rail8 on) : False := by
  have c0 : AnyOn on [0,1,2,16,17,18] := hc 0 (by decide +kernel)
  have c1 : AnyOn on [3,4,5,19,20,21] := hc 1 (by decide +kernel)
  have c2 : AnyOn on [0,6,7,8,22] := hc 2 (by decide +kernel)
  have c3 : AnyOn on [3,9,10,11,16,17] := hc 3 (by decide +kernel)
  have c4 : AnyOn on [1,6,12,13,18,19,20] := hc 4 (by decide +kernel)
  have c5 : AnyOn on [2,4,9,14,21,22] := hc 5 (by decide +kernel)
  have c6 : AnyOn on [5,7,12,15,16] := hc 6 (by decide +kernel)
  have c7 : AnyOn on [8,10,14,17,18,19] := hc 7 (by decide +kernel)
  have c8 : AnyOn on [11,13,15,20,21,22] := hc 8 (by decide +kernel)
  have b9 : ¬ AllOn on [0,3] := hs [0,3] [0,1,3,2] (by decide +kernel)
  have b10 : ¬ AllOn on [1,3] := hs [1,3] [0,1,3,4] (by decide +kernel)
  have b18 : ¬ AllOn on [1,4] := hs [1,4] [0,1,5,4] (by decide +kernel)
  have b24 : ¬ AllOn on [3,4] := hs [3,4] [1,3,4,5] (by decide +kernel)
  have b36 : ¬ AllOn on [2,5] := hs [2,5] [0,1,6,5] (by decide +kernel)
  have b66 : ¬ AllOn on [1,6] := hs [1,6] [0,1,2,4] (by decide +kernel)
  have b72 : ¬ AllOn on [3,6] := hs [3,6] [1,2,4,3] (by decide +kernel)
  have b80 : ¬ AllOn on [4,6] := hs [4,6] [1,2,4,5] (by decide +kernel)
  have b144 : ¬ AllOn on [4,7] := hs [4,7] [1,2,6,5] (by decide +kernel)
  have b161 : ¬ AllOn on [0,5,7] := hs [0,5,7] [0,1,6,2] (by decide +kernel)
  have b192 : ¬ AllOn on [6,7] := hs [6,7] [2,4,5,6] (by decide +kernel)
  have b288 : ¬ AllOn on [5,8] := hs [5,8] [1,2,7,6] (by decide +kernel)
  have b528 : ¬ AllOn on [4,9] := hs [4,9] [1,2,3,5] (by decide +kernel)
  have b576 : ¬ AllOn on [6,9] := hs [6,9] [2,3,5,4] (by decide +kernel)
  have b640 : ¬ AllOn on [7,9] := hs [7,9] [2,3,5,6] (by decide +kernel)
  have b1026 : ¬ AllOn on [1,10] := hs [1,10] [0,1,2,3,7,6,5,4] (by decide +kernel)
  have b1152 : ¬ AllOn on [7,10] := hs [7,10] [2,3,7,6] (by decide +kernel)
  have b1536 : ¬ AllOn on [9,10] := hs [9,10] [3,5,6,7] (by decide +kernel)
  have b2052 : ¬ AllOn on [2,11] := hs [2,11] [0,1,2,3,8,7,6,5] (by decide +kernel)
  have b2065 : ¬ AllOn on [0,4,11] := hs [0,4,11] [0,1,5,6,7,8,3,2] (by decide +kernel)
  have b2178 : ¬ AllOn on [1,7,11] := hs [1,7,11] [0,1,2,6,7,8,3,4] (by decide +kernel)
  have b2304 : ¬ AllOn on [8,11] := hs [8,11] [2,3,8,7] (by decide +kernel)
  have b4192 : ¬ AllOn on [5,6,12] := hs [5,6,12] [1,2,4,6] (by decide +kernel)
  have b4608 : ¬ AllOn on [9,12] := hs [9,12] [3,4,6,5] (by decide +kernel)
  have b5120 : ¬ AllOn on [10,12] := hs [10,12] [3,4,6,7] (by decide +kernel)
  have b8208 : ¬ AllOn on [4,13] := hs [4,13] [1,2,3,4,8,7,6,5] (by decide +kernel)
  have b8324 : ¬ AllOn on [2,7,13] := hs [2,7,13] [0,1,2,6,7,8,4,5] (by decide +kernel)
  have b12288 : ¬ AllOn on [12,13] := hs [12,13] [4,6,7,8] (by decide +kernel)
  have b16417 : ¬ AllOn on [0,5,14] := hs [0,5,14] [0,1,6,7,5,4,3,2] (by decide +kernel)
  have b17408 : ¬ AllOn on [10,14] := hs [10,14] [3,4,5,7] (by decide +kernel)
  have b20480 : ¬ AllOn on [12,14] := hs [12,14] [4,5,7,6] (by decide +kernel)
  have b24576 : ¬ AllOn on [13,14] := hs [13,14] [4,5,7,8] (by decide +kernel)
  have b33026 : ¬ AllOn on [1,8,15] := hs [1,8,15] [0,1,2,7,8,6,5,4] (by decide +kernel)
  have b33032 : ¬ AllOn on [3,8,15] := hs [3,8,15] [1,2,7,8,6,5,4,3] (by decide +kernel)
  have b33796 : ¬ AllOn on [2,10,15] := hs [2,10,15] [0,1,2,3,7,8,6,5] (by decide +kernel)
  have b34816 : ¬ AllOn on [11,15] := hs [11,15] [] (by decide +kernel)
  have b49152 : ¬ AllOn on [14,15] := hs [14,15] [5,6,8,7] (by decide +kernel)
  have b65537 : ¬ AllOn on [0,16] := hs [0,16] [] (by decide +kernel)
  have b65538 : ¬ AllOn on [1,16] := hs [1,16] [] (by decide +kernel)
  have b65540 : ¬ AllOn on [2,16] := hs [2,16] [] (by decide +kernel)
  have b65568 : ¬ AllOn on [5,16] := hs [5,16] [0,1,6,5,4,3,10,9] (by decide +kernel)
  have b65600 : ¬ AllOn on [6,16] := hs [6,16] [0,1,2,4,5,6,10,9] (by decide +kernel)
  have b65664 : ¬ AllOn on [7,16] := hs [7,16] [0,1,2,6,5,4,3,9] (by decide +kernel)
  have b65792 : ¬ AllOn on [8,16] := hs [8,16] [0,1,2,7,6,10,3,9] (by decide +kernel)
  have b69632 : ¬ AllOn on [12,16] := hs [12,16] [0,1,2,3,4,6,10,9] (by decide +kernel)
  have b131076 : ¬ AllOn on [2,17] := hs [2,17] [] (by decide +kernel)
  have b131088 : ¬ AllOn on [4,17] := hs [4,17] [0,1,5,6,7,12,3,11] (by decide +kernel)
  have b131104 : ¬ AllOn on [5,17] := hs [5,17] [0,1,6,5,4,3,12,11] (by decide +kernel)
  have b131136 : ¬ AllOn on [6,17] := hs [6,17] [2,3,11,12,7,6,5,4] (by decide +kernel)
  have b131200 : ¬ AllOn on [7,17] := hs [7,17] [0,1,2,6,5,4,3,11] (by decide +kernel)
  have b131328 : ¬ AllOn on [8,17] := hs [8,17] [2,3,12,7] (by decide +kernel)
  have b133120 : ¬ AllOn on [11,17] := hs [11,17] [0,1,2,3,8,7,12,11] (by decide +kernel)
  have b262160 : ¬ AllOn on [4,18] := hs [4,18] [0,1,5,6,7,14,4,13] (by decide +kernel)
  have b262176 : ¬ AllOn on [5,18] := hs [5,18] [1,2,3,4,13,14,7,6] (by decide +kernel)
  have b262272 : ¬ AllOn on [7,18] := hs [7,18] [0,1,2,6,5,4,14,13] (by decide +kernel)
  have b262400 : ¬ AllOn on [8,18] := hs [8,18] [0,1,2,7,6,5,4,13] (by decide +kernel)
  have b262656 : ¬ AllOn on [9,18] := hs [9,18] [0,1,2,3,5,4,14,13] (by decide +kernel)
  have b263168 : ¬ AllOn on [10,18] := hs [10,18] [0,1,2,3,7,14,4,13] (by decide +kernel)
  have b266240 : ¬ AllOn on [12,18] := hs [12,18] [4,6,7,14] (by decide +kernel)
  have b524290 : ¬ AllOn on [1,19] := hs [1,19] [0,1,15,4] (by decide +kernel)
  have b524292 : ¬ AllOn on [2,19] := hs [2,19] [0,1,15,4,16,7,6,5] (by decide +kernel)
  have b524304 : ¬ AllOn on [4,19] := hs [4,19] [1,2,3,4,16,7,6,5] (by decide +kernel)
  have b524320 : ¬ AllOn on [5,19] := hs [5,19] [1,2,3,4,15,16,7,6] (by decide +kernel)
  have b524352 : ¬ AllOn on [6,19] := hs [6,19] [1,2,4,5,6,7,16,15] (by decide +kernel)
  have b524417 : ¬ AllOn on [0,7,19] := hs [0,7,19] [0,1,15,4,16,7,6,2] (by decide +kernel)
  have b524544 : ¬ AllOn on [8,19] := hs [8,19] [1,2,7,6,5,4,16,15] (by decide +kernel)
  have b524800 : ¬ AllOn on [9,19] := hs [9,19] [1,2,3,5,6,7,16,15] (by decide +kernel)
  have b525312 : ¬ AllOn on [10,19] := hs [10,19] [1,2,3,7,6,5,4,15] (by decide +kernel)
  have b526336 : ¬ AllOn on [11,19] := hs [11,19] [1,2,3,8,7,16,4,15] (by decide +kernel)
  have b528384 : ¬ AllOn on [12,19] := hs [12,19] [1,2,3,4,6,7,16,15] (by decide +kernel)
  have b589824 : ¬ AllOn on [16,19] := hs [16,19] [0,1,15,4,5,6,10,9] (by decide +kernel)
  have b655360 : ¬ AllOn on [17,19] := hs [17,19] [0,1,15,4,16,7,12,11] (by decide +kernel)
  have b786432 : ¬ AllOn on [18,19] := hs [18,19] [0,1,15,4,16,7,14,13] (by decide +kernel)
  have b1048578 : ¬ AllOn on [1,20] := hs [1,20] [0,1,17,4] (by decide +kernel)
  have b1048580 : ¬ AllOn on [2,20] := hs [2,20] [0,1,17,18,8,7,6,5] (by decide +kernel)
  have b1048608 : ¬ AllOn on [5,20] := hs [5,20] [1,2,3,4,18,8,7,6] (by decide +kernel)
  have b1048640 : ¬ AllOn on [6,20] := hs [6,20] [1,2,4,17] (by decide +kernel)
  have b1048704 : ¬ AllOn on [7,20] := hs [7,20] [1,2,6,7,8,18,4,17] (by decide +kernel)
  have b1048832 : ¬ AllOn on [8,20] := hs [8,20] [1,2,7,6,5,4,18,17] (by decide +kernel)
  have b1049600 : ¬ AllOn on [10,20] := hs [10,20] [1,2,3,7,6,5,4,17] (by decide +kernel)
  have b1050624 : ¬ AllOn on [11,20] := hs [11,20] [] (by decide +kernel)
  have b1081344 : ¬ AllOn on [15,20] := hs [15,20] [] (by decide +kernel)
  have b1179648 : ¬ AllOn on [17,20] := hs [17,20] [0,1,17,18,4,3,12,11] (by decide +kernel)
  have b1310720 : ¬ AllOn on [18,20] := hs [18,20] [0,1,17,18,8,7,14,13] (by decide +kernel)
  have b2097153 : ¬ AllOn on [0,21] := hs [0,21] [0,1,19,20,5,4,3,2] (by decide +kernel)
  have b2097156 : ¬ AllOn on [2,21] := hs [2,21] [0,1,19,5] (by decide +kernel)
  have b2097280 : ¬ AllOn on [7,21] := hs [7,21] [1,2,6,7,8,20,5,19] (by decide +kernel)
  have b2101248 : ¬ AllOn on [12,21] := hs [12,21] [1,2,3,4,6,5,20,19] (by decide +kernel)
  have b2359296 : ¬ AllOn on [18,21] := hs [18,21] [0,1,19,5,6,7,14,13] (by decide +kernel)
  have b4194320 : ¬ AllOn on [4,22] := hs [4,22] [1,2,21,5] (by decide +kernel)
  have b4194336 : ¬ AllOn on [5,22] := hs [5,22] [1,2,21,5,22,8,7,6] (by decide +kernel)
  have b4194432 : ¬ AllOn on [7,22] := hs [7,22] [2,3,4,5,22,8,7,6] (by decide +kernel)
  have b4194560 : ¬ AllOn on [8,22] := hs [8,22] [2,3,4,5,21,22,8,7] (by decide +kernel)
  have b4198400 : ¬ AllOn on [12,22] := hs [12,22] [2,3,4,6,7,8,22,21] (by decide +kernel)
  have b4210688 : ¬ AllOn on [14,22] := hs [14,22] [2,3,4,5,7,8,22,21] (by decide +kernel)
  have b4227072 : ¬ AllOn on [15,22] := hs [15,22] [] (by decide +kernel)
  have b4259840 : ¬ AllOn on [16,22] := hs [16,22] [0,1,2,21,5,4,3,9] (by decide +kernel)
  have r33843 (h0 : on 0) (h1 : on 1) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h15 : on 15) : False := b1026 ⟨h1,h10,trivial⟩
  have r33893 (h0 : on 0) (h2 : on 2) (h5 : on 5) (h6 : on 6) (h10 : on 10) (h15 : on 15) : False := b36 ⟨h2,h5,trivial⟩
  have r33905 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h6 : on 6) (h10 : on 10) (h15 : on 15) : False := b80 ⟨h4,h6,trivial⟩
  have r34067 (h0 : on 0) (h1 : on 1) (h4 : on 4) (h8 : on 8) (h10 : on 10) (h15 : on 15) : False := b1026 ⟨h1,h10,trivial⟩
  have r34129 (h0 : on 0) (h4 : on 4) (h6 : on 6) (h8 : on 8) (h10 : on 10) (h15 : on 15) : False := b80 ⟨h4,h6,trivial⟩
  have r34401 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h9 : on 9) (h10 : on 10) (h15 : on 15) : False := b576 ⟨h6,h9,trivial⟩
  have r37937 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h12 : on 12) (h15 : on 15) : False := b5120 ⟨h10,h12,trivial⟩
  have r38161 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h10 : on 10) (h12 : on 12) (h15 : on 15) : False := b5120 ⟨h10,h12,trivial⟩
  have r42033 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h13 : on 13) (h15 : on 15) : False := b8208 ⟨h4,h13,trivial⟩
  have r42257 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h10 : on 10) (h13 : on 13) (h15 : on 15) : False := b8208 ⟨h4,h13,trivial⟩
  have r50273 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h10 : on 10) (h14 : on 14) (h15 : on 15) : False := b17408 ⟨h10,h14,trivial⟩
  have r295985 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h15 : on 15) (h18 : on 18) : False := b263168 ⟨h10,h18,trivial⟩
  have r296209 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h10 : on 10) (h15 : on 15) (h18 : on 18) : False := b263168 ⟨h10,h18,trivial⟩
  have r558129 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h15 : on 15) (h19 : on 19) : False := b524320 ⟨h5,h19,trivial⟩
  have r558353 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h10 : on 10) (h15 : on 15) (h19 : on 19) : False := b524304 ⟨h4,h19,trivial⟩
  have r1082417 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h15 : on 15) (h20 : on 20) : False := b1048608 ⟨h5,h20,trivial⟩
  have r1082641 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h10 : on 10) (h15 : on 15) (h20 : on 20) : False := b1049600 ⟨h10,h20,trivial⟩
  have r2131041 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h10 : on 10) (h15 : on 15) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r4228193 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h10 : on 10) (h15 : on 15) (h22 : on 22) : False := b4194336 ⟨h5,h22,trivial⟩
  have r1125 (h0 : on 0) (h2 : on 2) (h5 : on 5) (h6 : on 6) (h10 : on 10) : False := b36 ⟨h2,h5,trivial⟩
  have r1137 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h6 : on 6) (h10 : on 10) : False := b80 ⟨h4,h6,trivial⟩
  have r1633 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h9 : on 9) (h10 : on 10) : False := b576 ⟨h6,h9,trivial⟩
  have r2149 (h0 : on 0) (h2 : on 2) (h5 : on 5) (h6 : on 6) (h11 : on 11) : False := b2052 ⟨h2,h11,trivial⟩
  have r2161 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h6 : on 6) (h11 : on 11) : False := b80 ⟨h4,h6,trivial⟩
  have r2444 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h8 : on 8) (h11 : on 11) : False := b2052 ⟨h2,h11,trivial⟩
  have r2657 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h9 : on 9) (h11 : on 11) : False := b576 ⟨h6,h9,trivial⟩
  have r2849 (h0 : on 0) (h5 : on 5) (h8 : on 8) (h9 : on 9) (h11 : on 11) : False := b288 ⟨h5,h8,trivial⟩
  have r3121 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h11 : on 11) : False := b2065 ⟨h0,h4,h11,trivial⟩
  have r3617 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h10 : on 10) (h11 : on 11) : False := b1536 ⟨h9,h10,trivial⟩
  have r4377 (h0 : on 0) (h3 : on 3) (h4 : on 4) (h8 : on 8) (h12 : on 12) : False := b9 ⟨h0,h3,trivial⟩
  have r4380 (h2 : on 2) (h3 : on 3) (h4 : on 4) (h8 : on 8) (h12 : on 12) : False := b24 ⟨h3,h4,trivial⟩
  have r4881 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h9 : on 9) (h12 : on 12) : False := b528 ⟨h4,h9,trivial⟩
  have r4884 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h9 : on 9) (h12 : on 12) : False := b528 ⟨h4,h9,trivial⟩
  have r5393 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h10 : on 10) (h12 : on 12) : False := b5120 ⟨h10,h12,trivial⟩
  have r5396 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h10 : on 10) (h12 : on 12) : False := b5120 ⟨h10,h12,trivial⟩
  have r6181 (h0 : on 0) (h2 : on 2) (h5 : on 5) (h11 : on 11) (h12 : on 12) : False := b2052 ⟨h2,h11,trivial⟩
  have r6193 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h11 : on 11) (h12 : on 12) : False := b2065 ⟨h0,h4,h11,trivial⟩
  have r6412 (h2 : on 2) (h3 : on 3) (h8 : on 8) (h11 : on 11) (h12 : on 12) : False := b2052 ⟨h2,h11,trivial⟩
  have r6417 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h11 : on 11) (h12 : on 12) : False := b2304 ⟨h8,h11,trivial⟩
  have r6420 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h11 : on 11) (h12 : on 12) : False := b2052 ⟨h2,h11,trivial⟩
  have r6689 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h11 : on 11) (h12 : on 12) : False := b4608 ⟨h9,h12,trivial⟩
  have r8588 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h8 : on 8) (h13 : on 13) : False := b8324 ⟨h2,h7,h13,trivial⟩
  have r9265 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h13 : on 13) : False := b8208 ⟨h4,h13,trivial⟩
  have r12556 (h2 : on 2) (h3 : on 3) (h8 : on 8) (h12 : on 12) (h13 : on 13) : False := b12288 ⟨h12,h13,trivial⟩
  have r17505 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h10 : on 10) (h14 : on 14) : False := b17408 ⟨h10,h14,trivial⟩
  have r18529 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h11 : on 11) (h14 : on 14) : False := b16417 ⟨h0,h5,h14,trivial⟩
  have r18572 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h11 : on 11) (h14 : on 14) : False := b2052 ⟨h2,h11,trivial⟩
  have r18977 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h11 : on 11) (h14 : on 14) : False := b16417 ⟨h0,h5,h14,trivial⟩
  have r22561 (h0 : on 0) (h5 : on 5) (h11 : on 11) (h12 : on 12) (h14 : on 14) : False := b20480 ⟨h12,h14,trivial⟩
  have r24716 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h13 : on 13) (h14 : on 14) : False := b24576 ⟨h13,h14,trivial⟩
  have r32873 (h0 : on 0) (h3 : on 3) (h5 : on 5) (h6 : on 6) (h15 : on 15) : False := b9 ⟨h0,h3,trivial⟩
  have r33049 (h0 : on 0) (h3 : on 3) (h4 : on 4) (h8 : on 8) (h15 : on 15) : False := b9 ⟨h0,h3,trivial⟩
  have r33052 (h2 : on 2) (h3 : on 3) (h4 : on 4) (h8 : on 8) (h15 : on 15) : False := b24 ⟨h3,h4,trivial⟩
  have r33164 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h8 : on 8) (h15 : on 15) : False := b33032 ⟨h3,h8,h15,trivial⟩
  have r33377 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h9 : on 9) (h15 : on 15) : False := b576 ⟨h6,h9,trivial⟩
  have r33553 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h9 : on 9) (h15 : on 15) : False := b528 ⟨h4,h9,trivial⟩
  have r33556 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h9 : on 9) (h15 : on 15) : False := b528 ⟨h4,h9,trivial⟩
  have r33569 (h0 : on 0) (h5 : on 5) (h8 : on 8) (h9 : on 9) (h15 : on 15) : False := b288 ⟨h5,h8,trivial⟩
  have r33811 (h0 : on 0) (h1 : on 1) (h4 : on 4) (h10 : on 10) (h15 : on 15) : False := b1026 ⟨h1,h10,trivial⟩
  have r33829 (h0 : on 0) (h2 : on 2) (h5 : on 5) (h10 : on 10) (h15 : on 15) : False := b36 ⟨h2,h5,trivial⟩
  have r33841 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h15 : on 15) : False := by
    have h := c4
    rcases h with h1 | h6 | h12 | h13 | h18 | h19 | h20 | hfalse
    · exact r33843 h0 h1 h4 h5 h10 h15
    · exact r33905 h0 h4 h5 h6 h10 h15
    · exact r37937 h0 h4 h5 h10 h12 h15
    · exact r42033 h0 h4 h5 h10 h13 h15
    · exact r295985 h0 h4 h5 h10 h15 h18
    · exact r558129 h0 h4 h5 h10 h15 h19
    · exact r1082417 h0 h4 h5 h10 h15 h20
    · exact hfalse
  have r33873 (h0 : on 0) (h4 : on 4) (h6 : on 6) (h10 : on 10) (h15 : on 15) : False := b80 ⟨h4,h6,trivial⟩
  have r33889 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h10 : on 10) (h15 : on 15) : False := by
    have h := c5
    rcases h with h2 | h4 | h9 | h14 | h21 | h22 | hfalse
    · exact r33893 h0 h2 h5 h6 h10 h15
    · exact r33905 h0 h4 h5 h6 h10 h15
    · exact r34401 h0 h5 h6 h9 h10 h15
    · exact r50273 h0 h5 h6 h10 h14 h15
    · exact r2131041 h0 h5 h6 h10 h15 h21
    · exact r4228193 h0 h5 h6 h10 h15 h22
    · exact hfalse
  have r34065 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h10 : on 10) (h15 : on 15) : False := by
    have h := c4
    rcases h with h1 | h6 | h12 | h13 | h18 | h19 | h20 | hfalse
    · exact r34067 h0 h1 h4 h8 h10 h15
    · exact r34129 h0 h4 h6 h8 h10 h15
    · exact r38161 h0 h4 h8 h10 h12 h15
    · exact r42257 h0 h4 h8 h10 h13 h15
    · exact r296209 h0 h4 h8 h10 h15 h18
    · exact r558353 h0 h4 h8 h10 h15 h19
    · exact r1082641 h0 h4 h8 h10 h15 h20
    · exact hfalse
  have r34068 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h10 : on 10) (h15 : on 15) : False := b33796 ⟨h2,h10,h15,trivial⟩
  have r34337 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h10 : on 10) (h15 : on 15) : False := b1536 ⟨h9,h10,trivial⟩
  have r34913 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h11 : on 11) (h15 : on 15) : False := b34816 ⟨h11,h15,trivial⟩
  have r35089 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h11 : on 11) (h15 : on 15) : False := b2304 ⟨h8,h11,trivial⟩
  have r35092 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h11 : on 11) (h15 : on 15) : False := b2052 ⟨h2,h11,trivial⟩
  have r37132 (h2 : on 2) (h3 : on 3) (h8 : on 8) (h12 : on 12) (h15 : on 15) : False := b33032 ⟨h3,h8,h15,trivial⟩
  have r37905 (h0 : on 0) (h4 : on 4) (h10 : on 10) (h12 : on 12) (h15 : on 15) : False := b5120 ⟨h10,h12,trivial⟩
  have r42001 (h0 : on 0) (h4 : on 4) (h10 : on 10) (h13 : on 13) (h15 : on 15) : False := b8208 ⟨h4,h13,trivial⟩
  have r49292 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h14 : on 14) (h15 : on 15) : False := b49152 ⟨h14,h15,trivial⟩
  have r49697 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h14 : on 14) (h15 : on 15) : False := b49152 ⟨h14,h15,trivial⟩
  have r50209 (h0 : on 0) (h5 : on 5) (h10 : on 10) (h14 : on 14) (h15 : on 15) : False := b17408 ⟨h10,h14,trivial⟩
  have r69905 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h12 : on 12) (h16 : on 16) : False := b69632 ⟨h12,h16,trivial⟩
  have r69908 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h12 : on 12) (h16 : on 16) : False := b69632 ⟨h12,h16,trivial⟩
  have r98401 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h15 : on 15) (h16 : on 16) : False := b65600 ⟨h6,h16,trivial⟩
  have r98577 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h15 : on 15) (h16 : on 16) : False := b65792 ⟨h8,h16,trivial⟩
  have r98580 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h15 : on 15) (h16 : on 16) : False := b65540 ⟨h2,h16,trivial⟩
  have r133665 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h11 : on 11) (h17 : on 17) : False := b133120 ⟨h11,h17,trivial⟩
  have r135441 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h12 : on 12) (h17 : on 17) : False := b131088 ⟨h4,h17,trivial⟩
  have r135444 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h12 : on 12) (h17 : on 17) : False := b131076 ⟨h2,h17,trivial⟩
  have r163937 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h15 : on 15) (h17 : on 17) : False := b131104 ⟨h5,h17,trivial⟩
  have r164113 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h15 : on 15) (h17 : on 17) : False := b131088 ⟨h4,h17,trivial⟩
  have r164116 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h15 : on 15) (h17 : on 17) : False := b131076 ⟨h2,h17,trivial⟩
  have r164385 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h15 : on 15) (h17 : on 17) : False := b131104 ⟨h5,h17,trivial⟩
  have r264737 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h11 : on 11) (h18 : on 18) : False := b262656 ⟨h9,h18,trivial⟩
  have r295457 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h15 : on 15) (h18 : on 18) : False := b262656 ⟨h9,h18,trivial⟩
  have r295953 (h0 : on 0) (h4 : on 4) (h10 : on 10) (h15 : on 15) (h18 : on 18) : False := b263168 ⟨h10,h18,trivial⟩
  have r526881 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h11 : on 11) (h19 : on 19) : False := b524320 ⟨h5,h19,trivial⟩
  have r557601 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h15 : on 15) (h19 : on 19) : False := b524320 ⟨h5,h19,trivial⟩
  have r558097 (h0 : on 0) (h4 : on 4) (h10 : on 10) (h15 : on 15) (h19 : on 19) : False := b524304 ⟨h4,h19,trivial⟩
  have r1048972 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h8 : on 8) (h20 : on 20) : False := b1048580 ⟨h2,h20,trivial⟩
  have r1049649 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h20 : on 20) : False := b1048608 ⟨h5,h20,trivial⟩
  have r1052940 (h2 : on 2) (h3 : on 3) (h8 : on 8) (h12 : on 12) (h20 : on 20) : False := b1048580 ⟨h2,h20,trivial⟩
  have r1065100 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h14 : on 14) (h20 : on 20) : False := b1048580 ⟨h2,h20,trivial⟩
  have r1082385 (h0 : on 0) (h4 : on 4) (h10 : on 10) (h15 : on 15) (h20 : on 20) : False := b1049600 ⟨h10,h20,trivial⟩
  have r2097548 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h8 : on 8) (h21 : on 21) : False := b2097156 ⟨h2,h21,trivial⟩
  have r2098225 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2098273 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h10 : on 10) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2099297 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h11 : on 11) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2101516 (h2 : on 2) (h3 : on 3) (h8 : on 8) (h12 : on 12) (h21 : on 21) : False := b2097156 ⟨h2,h21,trivial⟩
  have r2103329 (h0 : on 0) (h5 : on 5) (h11 : on 11) (h12 : on 12) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2113676 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h14 : on 14) (h21 : on 21) : False := b2097156 ⟨h2,h21,trivial⟩
  have r2130977 (h0 : on 0) (h5 : on 5) (h10 : on 10) (h15 : on 15) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r4194700 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h8 : on 8) (h22 : on 22) : False := b4194560 ⟨h8,h22,trivial⟩
  have r4195377 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) (h22 : on 22) : False := b4194320 ⟨h4,h22,trivial⟩
  have r4195425 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h10 : on 10) (h22 : on 22) : False := b4194336 ⟨h5,h22,trivial⟩
  have r4196449 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h11 : on 11) (h22 : on 22) : False := b4194336 ⟨h5,h22,trivial⟩
  have r4198668 (h2 : on 2) (h3 : on 3) (h8 : on 8) (h12 : on 12) (h22 : on 22) : False := b4194560 ⟨h8,h22,trivial⟩
  have r4200481 (h0 : on 0) (h5 : on 5) (h11 : on 11) (h12 : on 12) (h22 : on 22) : False := b4194336 ⟨h5,h22,trivial⟩
  have r4210828 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h14 : on 14) (h22 : on 22) : False := b4210688 ⟨h14,h22,trivial⟩
  have r4228129 (h0 : on 0) (h5 : on 5) (h10 : on 10) (h15 : on 15) (h22 : on 22) : False := b4194336 ⟨h5,h22,trivial⟩
  have r105 (h0 : on 0) (h3 : on 3) (h5 : on 5) (h6 : on 6) : False := b9 ⟨h0,h3,trivial⟩
  have r170 (h1 : on 1) (h3 : on 3) (h5 : on 5) (h7 : on 7) : False := b10 ⟨h1,h3,trivial⟩
  have r393 (h0 : on 0) (h3 : on 3) (h7 : on 7) (h8 : on 8) : False := b9 ⟨h0,h3,trivial⟩
  have r394 (h1 : on 1) (h3 : on 3) (h7 : on 7) (h8 : on 8) : False := b10 ⟨h1,h3,trivial⟩
  have r396 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h8 : on 8) : False := by
    have h := c8
    rcases h with h11 | h13 | h15 | h20 | h21 | h22 | hfalse
    · exact r2444 h2 h3 h7 h8 h11
    · exact r8588 h2 h3 h7 h8 h13
    · exact r33164 h2 h3 h7 h8 h15
    · exact r1048972 h2 h3 h7 h8 h20
    · exact r2097548 h2 h3 h7 h8 h21
    · exact r4194700 h2 h3 h7 h8 h22
    · exact hfalse
  have r401 (h0 : on 0) (h4 : on 4) (h7 : on 7) (h8 : on 8) : False := b144 ⟨h4,h7,trivial⟩
  have r402 (h1 : on 1) (h4 : on 4) (h7 : on 7) (h8 : on 8) : False := b18 ⟨h1,h4,trivial⟩
  have r404 (h2 : on 2) (h4 : on 4) (h7 : on 7) (h8 : on 8) : False := b144 ⟨h4,h7,trivial⟩
  have r417 (h0 : on 0) (h5 : on 5) (h7 : on 7) (h8 : on 8) : False := b288 ⟨h5,h8,trivial⟩
  have r418 (h1 : on 1) (h5 : on 5) (h7 : on 7) (h8 : on 8) : False := b288 ⟨h5,h8,trivial⟩
  have r420 (h2 : on 2) (h5 : on 5) (h7 : on 7) (h8 : on 8) : False := b36 ⟨h2,h5,trivial⟩
  have r609 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h9 : on 9) : False := b576 ⟨h6,h9,trivial⟩
  have r674 (h1 : on 1) (h5 : on 5) (h7 : on 7) (h9 : on 9) : False := b640 ⟨h7,h9,trivial⟩
  have r801 (h0 : on 0) (h5 : on 5) (h8 : on 8) (h9 : on 9) : False := b288 ⟨h5,h8,trivial⟩
  have r1061 (h0 : on 0) (h2 : on 2) (h5 : on 5) (h10 : on 10) : False := b36 ⟨h2,h5,trivial⟩
  have r1073 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h10 : on 10) : False := by
    have h := c8
    rcases h with h11 | h13 | h15 | h20 | h21 | h22 | hfalse
    · exact r3121 h0 h4 h5 h10 h11
    · exact r9265 h0 h4 h5 h10 h13
    · exact r33841 h0 h4 h5 h10 h15
    · exact r1049649 h0 h4 h5 h10 h20
    · exact r2098225 h0 h4 h5 h10 h21
    · exact r4195377 h0 h4 h5 h10 h22
    · exact hfalse
  have r1121 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h10 : on 10) : False := by
    have h := c5
    rcases h with h2 | h4 | h9 | h14 | h21 | h22 | hfalse
    · exact r1125 h0 h2 h5 h6 h10
    · exact r1137 h0 h4 h5 h6 h10
    · exact r1633 h0 h5 h6 h9 h10
    · exact r17505 h0 h5 h6 h10 h14
    · exact r2098273 h0 h5 h6 h10 h21
    · exact r4195425 h0 h5 h6 h10 h22
    · exact hfalse
  have r1164 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h10 : on 10) : False := b1152 ⟨h7,h10,trivial⟩
  have r1186 (h1 : on 1) (h5 : on 5) (h7 : on 7) (h10 : on 10) : False := b1026 ⟨h1,h10,trivial⟩
  have r1569 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h10 : on 10) : False := b1536 ⟨h9,h10,trivial⟩
  have r2085 (h0 : on 0) (h2 : on 2) (h5 : on 5) (h11 : on 11) : False := b2052 ⟨h2,h11,trivial⟩
  have r2097 (h0 : on 0) (h4 : on 4) (h5 : on 5) (h11 : on 11) : False := b2065 ⟨h0,h4,h11,trivial⟩
  have r2145 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h11 : on 11) : False := by
    have h := c5
    rcases h with h2 | h4 | h9 | h14 | h21 | h22 | hfalse
    · exact r2149 h0 h2 h5 h6 h11
    · exact r2161 h0 h4 h5 h6 h11
    · exact r2657 h0 h5 h6 h9 h11
    · exact r18529 h0 h5 h6 h11 h14
    · exact r2099297 h0 h5 h6 h11 h21
    · exact r4196449 h0 h5 h6 h11 h22
    · exact hfalse
  have r2210 (h1 : on 1) (h5 : on 5) (h7 : on 7) (h11 : on 11) : False := b2178 ⟨h1,h7,h11,trivial⟩
  have r2593 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h11 : on 11) : False := by
    have h := c7
    rcases h with h8 | h10 | h14 | h17 | h18 | h19 | hfalse
    · exact r2849 h0 h5 h8 h9 h11
    · exact r3617 h0 h5 h9 h10 h11
    · exact r18977 h0 h5 h9 h11 h14
    · exact r133665 h0 h5 h9 h11 h17
    · exact r264737 h0 h5 h9 h11 h18
    · exact r526881 h0 h5 h9 h11 h19
    · exact hfalse
  have r4121 (h0 : on 0) (h3 : on 3) (h4 : on 4) (h12 : on 12) : False := b9 ⟨h0,h3,trivial⟩
  have r4137 (h0 : on 0) (h3 : on 3) (h5 : on 5) (h12 : on 12) : False := b9 ⟨h0,h3,trivial⟩
  have r4169 (h0 : on 0) (h3 : on 3) (h6 : on 6) (h12 : on 12) : False := b9 ⟨h0,h3,trivial⟩
  have r4172 (h2 : on 2) (h3 : on 3) (h6 : on 6) (h12 : on 12) : False := b72 ⟨h3,h6,trivial⟩
  have r4177 (h0 : on 0) (h4 : on 4) (h6 : on 6) (h12 : on 12) : False := b80 ⟨h4,h6,trivial⟩
  have r4180 (h2 : on 2) (h4 : on 4) (h6 : on 6) (h12 : on 12) : False := b80 ⟨h4,h6,trivial⟩
  have r4193 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h12 : on 12) : False := b4192 ⟨h5,h6,h12,trivial⟩
  have r4196 (h2 : on 2) (h5 : on 5) (h6 : on 6) (h12 : on 12) : False := b36 ⟨h2,h5,trivial⟩
  have r4361 (h0 : on 0) (h3 : on 3) (h8 : on 8) (h12 : on 12) : False := b9 ⟨h0,h3,trivial⟩
  have r4362 (h1 : on 1) (h3 : on 3) (h8 : on 8) (h12 : on 12) : False := b10 ⟨h1,h3,trivial⟩
  have r4364 (h2 : on 2) (h3 : on 3) (h8 : on 8) (h12 : on 12) : False := by
    have h := c8
    rcases h with h11 | h13 | h15 | h20 | h21 | h22 | hfalse
    · exact r6412 h2 h3 h8 h11 h12
    · exact r12556 h2 h3 h8 h12 h13
    · exact r37132 h2 h3 h8 h12 h15
    · exact r1052940 h2 h3 h8 h12 h20
    · exact r2101516 h2 h3 h8 h12 h21
    · exact r4198668 h2 h3 h8 h12 h22
    · exact hfalse
  have r4369 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h12 : on 12) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r4377 h0 h3 h4 h8 h12
    · exact r4881 h0 h4 h8 h9 h12
    · exact r5393 h0 h4 h8 h10 h12
    · exact r6417 h0 h4 h8 h11 h12
    · exact r69905 h0 h4 h8 h12 h16
    · exact r135441 h0 h4 h8 h12 h17
    · exact hfalse
  have r4370 (h1 : on 1) (h4 : on 4) (h8 : on 8) (h12 : on 12) : False := b18 ⟨h1,h4,trivial⟩
  have r4372 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h12 : on 12) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r4380 h2 h3 h4 h8 h12
    · exact r4884 h2 h4 h8 h9 h12
    · exact r5396 h2 h4 h8 h10 h12
    · exact r6420 h2 h4 h8 h11 h12
    · exact r69908 h2 h4 h8 h12 h16
    · exact r135444 h2 h4 h8 h12 h17
    · exact hfalse
  have r4385 (h0 : on 0) (h5 : on 5) (h8 : on 8) (h12 : on 12) : False := b288 ⟨h5,h8,trivial⟩
  have r4386 (h1 : on 1) (h5 : on 5) (h8 : on 8) (h12 : on 12) : False := b288 ⟨h5,h8,trivial⟩
  have r4388 (h2 : on 2) (h5 : on 5) (h8 : on 8) (h12 : on 12) : False := b36 ⟨h2,h5,trivial⟩
  have r4625 (h0 : on 0) (h4 : on 4) (h9 : on 9) (h12 : on 12) : False := b528 ⟨h4,h9,trivial⟩
  have r4641 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h12 : on 12) : False := b4608 ⟨h9,h12,trivial⟩
  have r5137 (h0 : on 0) (h4 : on 4) (h10 : on 10) (h12 : on 12) : False := b5120 ⟨h10,h12,trivial⟩
  have r5153 (h0 : on 0) (h5 : on 5) (h10 : on 10) (h12 : on 12) : False := b5120 ⟨h10,h12,trivial⟩
  have r6161 (h0 : on 0) (h4 : on 4) (h11 : on 11) (h12 : on 12) : False := b2065 ⟨h0,h4,h11,trivial⟩
  have r6177 (h0 : on 0) (h5 : on 5) (h11 : on 11) (h12 : on 12) : False := by
    have h := c5
    rcases h with h2 | h4 | h9 | h14 | h21 | h22 | hfalse
    · exact r6181 h0 h2 h5 h11 h12
    · exact r6193 h0 h4 h5 h11 h12
    · exact r6689 h0 h5 h9 h11 h12
    · exact r22561 h0 h5 h11 h12 h14
    · exact r2103329 h0 h5 h11 h12 h21
    · exact r4200481 h0 h5 h11 h12 h22
    · exact hfalse
  have r16524 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h14 : on 14) : False := by
    have h := c8
    rcases h with h11 | h13 | h15 | h20 | h21 | h22 | hfalse
    · exact r18572 h2 h3 h7 h11 h14
    · exact r24716 h2 h3 h7 h13 h14
    · exact r49292 h2 h3 h7 h14 h15
    · exact r1065100 h2 h3 h7 h14 h20
    · exact r2113676 h2 h3 h7 h14 h21
    · exact r4210828 h2 h3 h7 h14 h22
    · exact hfalse
  have r16929 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h14 : on 14) : False := b16417 ⟨h0,h5,h14,trivial⟩
  have r17441 (h0 : on 0) (h5 : on 5) (h10 : on 10) (h14 : on 14) : False := b17408 ⟨h10,h14,trivial⟩
  have r18465 (h0 : on 0) (h5 : on 5) (h11 : on 11) (h14 : on 14) : False := b16417 ⟨h0,h5,h14,trivial⟩
  have r32793 (h0 : on 0) (h3 : on 3) (h4 : on 4) (h15 : on 15) : False := b9 ⟨h0,h3,trivial⟩
  have r32809 (h0 : on 0) (h3 : on 3) (h5 : on 5) (h15 : on 15) : False := b9 ⟨h0,h3,trivial⟩
  have r32841 (h0 : on 0) (h3 : on 3) (h6 : on 6) (h15 : on 15) : False := b9 ⟨h0,h3,trivial⟩
  have r32844 (h2 : on 2) (h3 : on 3) (h6 : on 6) (h15 : on 15) : False := b72 ⟨h3,h6,trivial⟩
  have r32849 (h0 : on 0) (h4 : on 4) (h6 : on 6) (h15 : on 15) : False := b80 ⟨h4,h6,trivial⟩
  have r32852 (h2 : on 2) (h4 : on 4) (h6 : on 6) (h15 : on 15) : False := b80 ⟨h4,h6,trivial⟩
  have r32865 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h15 : on 15) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r32873 h0 h3 h5 h6 h15
    · exact r33377 h0 h5 h6 h9 h15
    · exact r33889 h0 h5 h6 h10 h15
    · exact r34913 h0 h5 h6 h11 h15
    · exact r98401 h0 h5 h6 h15 h16
    · exact r163937 h0 h5 h6 h15 h17
    · exact hfalse
  have r32868 (h2 : on 2) (h5 : on 5) (h6 : on 6) (h15 : on 15) : False := b36 ⟨h2,h5,trivial⟩
  have r33033 (h0 : on 0) (h3 : on 3) (h8 : on 8) (h15 : on 15) : False := b9 ⟨h0,h3,trivial⟩
  have r33036 (h2 : on 2) (h3 : on 3) (h8 : on 8) (h15 : on 15) : False := b33032 ⟨h3,h8,h15,trivial⟩
  have r33041 (h0 : on 0) (h4 : on 4) (h8 : on 8) (h15 : on 15) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r33049 h0 h3 h4 h8 h15
    · exact r33553 h0 h4 h8 h9 h15
    · exact r34065 h0 h4 h8 h10 h15
    · exact r35089 h0 h4 h8 h11 h15
    · exact r98577 h0 h4 h8 h15 h16
    · exact r164113 h0 h4 h8 h15 h17
    · exact hfalse
  have r33044 (h2 : on 2) (h4 : on 4) (h8 : on 8) (h15 : on 15) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r33052 h2 h3 h4 h8 h15
    · exact r33556 h2 h4 h8 h9 h15
    · exact r34068 h2 h4 h8 h10 h15
    · exact r35092 h2 h4 h8 h11 h15
    · exact r98580 h2 h4 h8 h15 h16
    · exact r164116 h2 h4 h8 h15 h17
    · exact hfalse
  have r33057 (h0 : on 0) (h5 : on 5) (h8 : on 8) (h15 : on 15) : False := b288 ⟨h5,h8,trivial⟩
  have r33060 (h2 : on 2) (h5 : on 5) (h8 : on 8) (h15 : on 15) : False := b36 ⟨h2,h5,trivial⟩
  have r33297 (h0 : on 0) (h4 : on 4) (h9 : on 9) (h15 : on 15) : False := b528 ⟨h4,h9,trivial⟩
  have r33313 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h15 : on 15) : False := by
    have h := c7
    rcases h with h8 | h10 | h14 | h17 | h18 | h19 | hfalse
    · exact r33569 h0 h5 h8 h9 h15
    · exact r34337 h0 h5 h9 h10 h15
    · exact r49697 h0 h5 h9 h14 h15
    · exact r164385 h0 h5 h9 h15 h17
    · exact r295457 h0 h5 h9 h15 h18
    · exact r557601 h0 h5 h9 h15 h19
    · exact hfalse
  have r33809 (h0 : on 0) (h4 : on 4) (h10 : on 10) (h15 : on 15) : False := by
    have h := c4
    rcases h with h1 | h6 | h12 | h13 | h18 | h19 | h20 | hfalse
    · exact r33811 h0 h1 h4 h10 h15
    · exact r33873 h0 h4 h6 h10 h15
    · exact r37905 h0 h4 h10 h12 h15
    · exact r42001 h0 h4 h10 h13 h15
    · exact r295953 h0 h4 h10 h15 h18
    · exact r558097 h0 h4 h10 h15 h19
    · exact r1082385 h0 h4 h10 h15 h20
    · exact hfalse
  have r33825 (h0 : on 0) (h5 : on 5) (h10 : on 10) (h15 : on 15) : False := by
    have h := c5
    rcases h with h2 | h4 | h9 | h14 | h21 | h22 | hfalse
    · exact r33829 h0 h2 h5 h10 h15
    · exact r33841 h0 h4 h5 h10 h15
    · exact r34337 h0 h5 h9 h10 h15
    · exact r50209 h0 h5 h10 h14 h15
    · exact r2130977 h0 h5 h10 h15 h21
    · exact r4228129 h0 h5 h10 h15 h22
    · exact hfalse
  have r34833 (h0 : on 0) (h4 : on 4) (h11 : on 11) (h15 : on 15) : False := b34816 ⟨h11,h15,trivial⟩
  have r34849 (h0 : on 0) (h5 : on 5) (h11 : on 11) (h15 : on 15) : False := b34816 ⟨h11,h15,trivial⟩
  have r65633 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h16 : on 16) : False := b65600 ⟨h6,h16,trivial⟩
  have r65698 (h1 : on 1) (h5 : on 5) (h7 : on 7) (h16 : on 16) : False := b65538 ⟨h1,h16,trivial⟩
  have r69649 (h0 : on 0) (h4 : on 4) (h12 : on 12) (h16 : on 16) : False := b69632 ⟨h12,h16,trivial⟩
  have r69665 (h0 : on 0) (h5 : on 5) (h12 : on 12) (h16 : on 16) : False := b69632 ⟨h12,h16,trivial⟩
  have r98321 (h0 : on 0) (h4 : on 4) (h15 : on 15) (h16 : on 16) : False := b65537 ⟨h0,h16,trivial⟩
  have r98337 (h0 : on 0) (h5 : on 5) (h15 : on 15) (h16 : on 16) : False := b65568 ⟨h5,h16,trivial⟩
  have r131169 (h0 : on 0) (h5 : on 5) (h6 : on 6) (h17 : on 17) : False := b131104 ⟨h5,h17,trivial⟩
  have r131212 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h17 : on 17) : False := b131076 ⟨h2,h17,trivial⟩
  have r131234 (h1 : on 1) (h5 : on 5) (h7 : on 7) (h17 : on 17) : False := b131200 ⟨h7,h17,trivial⟩
  have r131617 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h17 : on 17) : False := b131104 ⟨h5,h17,trivial⟩
  have r135185 (h0 : on 0) (h4 : on 4) (h12 : on 12) (h17 : on 17) : False := b131088 ⟨h4,h17,trivial⟩
  have r135201 (h0 : on 0) (h5 : on 5) (h12 : on 12) (h17 : on 17) : False := b131104 ⟨h5,h17,trivial⟩
  have r163857 (h0 : on 0) (h4 : on 4) (h15 : on 15) (h17 : on 17) : False := b131088 ⟨h4,h17,trivial⟩
  have r163873 (h0 : on 0) (h5 : on 5) (h15 : on 15) (h17 : on 17) : False := b131104 ⟨h5,h17,trivial⟩
  have r262284 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h18 : on 18) : False := b262272 ⟨h7,h18,trivial⟩
  have r262689 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h18 : on 18) : False := b262656 ⟨h9,h18,trivial⟩
  have r294984 (h3 : on 3) (h6 : on 6) (h15 : on 15) (h18 : on 18) : False := b72 ⟨h3,h6,trivial⟩
  have r294992 (h4 : on 4) (h6 : on 6) (h15 : on 15) (h18 : on 18) : False := b262160 ⟨h4,h18,trivial⟩
  have r295008 (h5 : on 5) (h6 : on 6) (h15 : on 15) (h18 : on 18) : False := b262176 ⟨h5,h18,trivial⟩
  have r524428 (h2 : on 2) (h3 : on 3) (h7 : on 7) (h19 : on 19) : False := b524292 ⟨h2,h19,trivial⟩
  have r524673 (h0 : on 0) (h7 : on 7) (h8 : on 8) (h19 : on 19) : False := b524544 ⟨h8,h19,trivial⟩
  have r524674 (h1 : on 1) (h7 : on 7) (h8 : on 8) (h19 : on 19) : False := b524290 ⟨h1,h19,trivial⟩
  have r524676 (h2 : on 2) (h7 : on 7) (h8 : on 8) (h19 : on 19) : False := b524292 ⟨h2,h19,trivial⟩
  have r524833 (h0 : on 0) (h5 : on 5) (h9 : on 9) (h19 : on 19) : False := b524320 ⟨h5,h19,trivial⟩
  have r528449 (h0 : on 0) (h6 : on 6) (h12 : on 12) (h19 : on 19) : False := b528384 ⟨h12,h19,trivial⟩
  have r528452 (h2 : on 2) (h6 : on 6) (h12 : on 12) (h19 : on 19) : False := b524292 ⟨h2,h19,trivial⟩
  have r528641 (h0 : on 0) (h8 : on 8) (h12 : on 12) (h19 : on 19) : False := b528384 ⟨h12,h19,trivial⟩
  have r528642 (h1 : on 1) (h8 : on 8) (h12 : on 12) (h19 : on 19) : False := b524290 ⟨h1,h19,trivial⟩
  have r528644 (h2 : on 2) (h8 : on 8) (h12 : on 12) (h19 : on 19) : False := b524292 ⟨h2,h19,trivial⟩
  have r557065 (h0 : on 0) (h3 : on 3) (h15 : on 15) (h19 : on 19) : False := b9 ⟨h0,h3,trivial⟩
  have r557121 (h0 : on 0) (h6 : on 6) (h15 : on 15) (h19 : on 19) : False := b524352 ⟨h6,h19,trivial⟩
  have r557124 (h2 : on 2) (h6 : on 6) (h15 : on 15) (h19 : on 19) : False := b524292 ⟨h2,h19,trivial⟩
  have r557313 (h0 : on 0) (h8 : on 8) (h15 : on 15) (h19 : on 19) : False := b524544 ⟨h8,h19,trivial⟩
  have r557316 (h2 : on 2) (h8 : on 8) (h15 : on 15) (h19 : on 19) : False := b524292 ⟨h2,h19,trivial⟩
  have r557569 (h0 : on 0) (h9 : on 9) (h15 : on 15) (h19 : on 19) : False := b524800 ⟨h9,h19,trivial⟩
  have r558081 (h0 : on 0) (h10 : on 10) (h15 : on 15) (h19 : on 19) : False := b525312 ⟨h10,h19,trivial⟩
  have r559105 (h0 : on 0) (h11 : on 11) (h15 : on 15) (h19 : on 19) : False := b526336 ⟨h11,h19,trivial⟩
  have r622593 (h0 : on 0) (h15 : on 15) (h16 : on 16) (h19 : on 19) : False := b589824 ⟨h16,h19,trivial⟩
  have r688129 (h0 : on 0) (h15 : on 15) (h17 : on 17) (h19 : on 19) : False := b655360 ⟨h17,h19,trivial⟩
  have r819264 (h6 : on 6) (h15 : on 15) (h18 : on 18) (h19 : on 19) : False := b786432 ⟨h18,h19,trivial⟩
  have r1048961 (h0 : on 0) (h7 : on 7) (h8 : on 8) (h20 : on 20) : False := b1048704 ⟨h7,h20,trivial⟩
  have r1048962 (h1 : on 1) (h7 : on 7) (h8 : on 8) (h20 : on 20) : False := b1048578 ⟨h1,h20,trivial⟩
  have r1048964 (h2 : on 2) (h7 : on 7) (h8 : on 8) (h20 : on 20) : False := b1048580 ⟨h2,h20,trivial⟩
  have r1052681 (h0 : on 0) (h3 : on 3) (h12 : on 12) (h20 : on 20) : False := b9 ⟨h0,h3,trivial⟩
  have r1052737 (h0 : on 0) (h6 : on 6) (h12 : on 12) (h20 : on 20) : False := b1048640 ⟨h6,h20,trivial⟩
  have r1052740 (h2 : on 2) (h6 : on 6) (h12 : on 12) (h20 : on 20) : False := b1048580 ⟨h2,h20,trivial⟩
  have r1052929 (h0 : on 0) (h8 : on 8) (h12 : on 12) (h20 : on 20) : False := b1048832 ⟨h8,h20,trivial⟩
  have r1052930 (h1 : on 1) (h8 : on 8) (h12 : on 12) (h20 : on 20) : False := b1048578 ⟨h1,h20,trivial⟩
  have r1052932 (h2 : on 2) (h8 : on 8) (h12 : on 12) (h20 : on 20) : False := b1048580 ⟨h2,h20,trivial⟩
  have r1053185 (h0 : on 0) (h9 : on 9) (h12 : on 12) (h20 : on 20) : False := b4608 ⟨h9,h12,trivial⟩
  have r1053697 (h0 : on 0) (h10 : on 10) (h12 : on 12) (h20 : on 20) : False := b1049600 ⟨h10,h20,trivial⟩
  have r1054721 (h0 : on 0) (h11 : on 11) (h12 : on 12) (h20 : on 20) : False := b1050624 ⟨h11,h20,trivial⟩
  have r1081409 (h0 : on 0) (h6 : on 6) (h15 : on 15) (h20 : on 20) : False := b1048640 ⟨h6,h20,trivial⟩
  have r1081412 (h2 : on 2) (h6 : on 6) (h15 : on 15) (h20 : on 20) : False := b1048580 ⟨h2,h20,trivial⟩
  have r1081601 (h0 : on 0) (h8 : on 8) (h15 : on 15) (h20 : on 20) : False := b1048832 ⟨h8,h20,trivial⟩
  have r1081604 (h2 : on 2) (h8 : on 8) (h15 : on 15) (h20 : on 20) : False := b1048580 ⟨h2,h20,trivial⟩
  have r1118209 (h0 : on 0) (h12 : on 12) (h16 : on 16) (h20 : on 20) : False := b69632 ⟨h12,h16,trivial⟩
  have r1183745 (h0 : on 0) (h12 : on 12) (h17 : on 17) (h20 : on 20) : False := b1179648 ⟨h17,h20,trivial⟩
  have r1343552 (h6 : on 6) (h15 : on 15) (h18 : on 18) (h20 : on 20) : False := b1310720 ⟨h18,h20,trivial⟩
  have r2097537 (h0 : on 0) (h7 : on 7) (h8 : on 8) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2097538 (h1 : on 1) (h7 : on 7) (h8 : on 8) (h21 : on 21) : False := b2097280 ⟨h7,h21,trivial⟩
  have r2097540 (h2 : on 2) (h7 : on 7) (h8 : on 8) (h21 : on 21) : False := b2097156 ⟨h2,h21,trivial⟩
  have r2098209 (h0 : on 0) (h5 : on 5) (h10 : on 10) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2099233 (h0 : on 0) (h5 : on 5) (h11 : on 11) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2101313 (h0 : on 0) (h6 : on 6) (h12 : on 12) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2101316 (h2 : on 2) (h6 : on 6) (h12 : on 12) (h21 : on 21) : False := b2097156 ⟨h2,h21,trivial⟩
  have r2101505 (h0 : on 0) (h8 : on 8) (h12 : on 12) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2101506 (h1 : on 1) (h8 : on 8) (h12 : on 12) (h21 : on 21) : False := b2101248 ⟨h12,h21,trivial⟩
  have r2101508 (h2 : on 2) (h8 : on 8) (h12 : on 12) (h21 : on 21) : False := b2097156 ⟨h2,h21,trivial⟩
  have r2129985 (h0 : on 0) (h6 : on 6) (h15 : on 15) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2129988 (h2 : on 2) (h6 : on 6) (h15 : on 15) (h21 : on 21) : False := b2097156 ⟨h2,h21,trivial⟩
  have r2130177 (h0 : on 0) (h8 : on 8) (h15 : on 15) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2130180 (h2 : on 2) (h8 : on 8) (h15 : on 15) (h21 : on 21) : False := b2097156 ⟨h2,h21,trivial⟩
  have r2392128 (h6 : on 6) (h15 : on 15) (h18 : on 18) (h21 : on 21) : False := b2359296 ⟨h18,h21,trivial⟩
  have r4195361 (h0 : on 0) (h5 : on 5) (h10 : on 10) (h22 : on 22) : False := b4194336 ⟨h5,h22,trivial⟩
  have r4196385 (h0 : on 0) (h5 : on 5) (h11 : on 11) (h22 : on 22) : False := b4194336 ⟨h5,h22,trivial⟩
  have r41 (h0 : on 0) (h3 : on 3) (h5 : on 5) : False := b9 ⟨h0,h3,trivial⟩
  have r97 (h0 : on 0) (h5 : on 5) (h6 : on 6) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r105 h0 h3 h5 h6
    · exact r609 h0 h5 h6 h9
    · exact r1121 h0 h5 h6 h10
    · exact r2145 h0 h5 h6 h11
    · exact r65633 h0 h5 h6 h16
    · exact r131169 h0 h5 h6 h17
    · exact hfalse
  have r98 (h1 : on 1) (h5 : on 5) (h6 : on 6) : False := b66 ⟨h1,h6,trivial⟩
  have r100 (h2 : on 2) (h5 : on 5) (h6 : on 6) : False := b36 ⟨h2,h5,trivial⟩
  have r137 (h0 : on 0) (h3 : on 3) (h7 : on 7) : False := b9 ⟨h0,h3,trivial⟩
  have r138 (h1 : on 1) (h3 : on 3) (h7 : on 7) : False := b10 ⟨h1,h3,trivial⟩
  have r140 (h2 : on 2) (h3 : on 3) (h7 : on 7) : False := by
    have h := c7
    rcases h with h8 | h10 | h14 | h17 | h18 | h19 | hfalse
    · exact r396 h2 h3 h7 h8
    · exact r1164 h2 h3 h7 h10
    · exact r16524 h2 h3 h7 h14
    · exact r131212 h2 h3 h7 h17
    · exact r262284 h2 h3 h7 h18
    · exact r524428 h2 h3 h7 h19
    · exact hfalse
  have r145 (h0 : on 0) (h4 : on 4) (h7 : on 7) : False := b144 ⟨h4,h7,trivial⟩
  have r146 (h1 : on 1) (h4 : on 4) (h7 : on 7) : False := b18 ⟨h1,h4,trivial⟩
  have r148 (h2 : on 2) (h4 : on 4) (h7 : on 7) : False := b144 ⟨h4,h7,trivial⟩
  have r161 (h0 : on 0) (h5 : on 5) (h7 : on 7) : False := b161 ⟨h0,h5,h7,trivial⟩
  have r162 (h1 : on 1) (h5 : on 5) (h7 : on 7) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r170 h1 h3 h5 h7
    · exact r674 h1 h5 h7 h9
    · exact r1186 h1 h5 h7 h10
    · exact r2210 h1 h5 h7 h11
    · exact r65698 h1 h5 h7 h16
    · exact r131234 h1 h5 h7 h17
    · exact hfalse
  have r164 (h2 : on 2) (h5 : on 5) (h7 : on 7) : False := b36 ⟨h2,h5,trivial⟩
  have r385 (h0 : on 0) (h7 : on 7) (h8 : on 8) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r393 h0 h3 h7 h8
    · exact r401 h0 h4 h7 h8
    · exact r417 h0 h5 h7 h8
    · exact r524673 h0 h7 h8 h19
    · exact r1048961 h0 h7 h8 h20
    · exact r2097537 h0 h7 h8 h21
    · exact hfalse
  have r386 (h1 : on 1) (h7 : on 7) (h8 : on 8) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r394 h1 h3 h7 h8
    · exact r402 h1 h4 h7 h8
    · exact r418 h1 h5 h7 h8
    · exact r524674 h1 h7 h8 h19
    · exact r1048962 h1 h7 h8 h20
    · exact r2097538 h1 h7 h8 h21
    · exact hfalse
  have r388 (h2 : on 2) (h7 : on 7) (h8 : on 8) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r396 h2 h3 h7 h8
    · exact r404 h2 h4 h7 h8
    · exact r420 h2 h5 h7 h8
    · exact r524676 h2 h7 h8 h19
    · exact r1048964 h2 h7 h8 h20
    · exact r2097540 h2 h7 h8 h21
    · exact hfalse
  have r545 (h0 : on 0) (h5 : on 5) (h9 : on 9) : False := by
    have h := c7
    rcases h with h8 | h10 | h14 | h17 | h18 | h19 | hfalse
    · exact r801 h0 h5 h8 h9
    · exact r1569 h0 h5 h9 h10
    · exact r16929 h0 h5 h9 h14
    · exact r131617 h0 h5 h9 h17
    · exact r262689 h0 h5 h9 h18
    · exact r524833 h0 h5 h9 h19
    · exact hfalse
  have r1057 (h0 : on 0) (h5 : on 5) (h10 : on 10) : False := by
    have h := c5
    rcases h with h2 | h4 | h9 | h14 | h21 | h22 | hfalse
    · exact r1061 h0 h2 h5 h10
    · exact r1073 h0 h4 h5 h10
    · exact r1569 h0 h5 h9 h10
    · exact r17441 h0 h5 h10 h14
    · exact r2098209 h0 h5 h10 h21
    · exact r4195361 h0 h5 h10 h22
    · exact hfalse
  have r2081 (h0 : on 0) (h5 : on 5) (h11 : on 11) : False := by
    have h := c5
    rcases h with h2 | h4 | h9 | h14 | h21 | h22 | hfalse
    · exact r2085 h0 h2 h5 h11
    · exact r2097 h0 h4 h5 h11
    · exact r2593 h0 h5 h9 h11
    · exact r18465 h0 h5 h11 h14
    · exact r2099233 h0 h5 h11 h21
    · exact r4196385 h0 h5 h11 h22
    · exact hfalse
  have r4105 (h0 : on 0) (h3 : on 3) (h12 : on 12) : False := b9 ⟨h0,h3,trivial⟩
  have r4113 (h0 : on 0) (h4 : on 4) (h12 : on 12) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r4121 h0 h3 h4 h12
    · exact r4625 h0 h4 h9 h12
    · exact r5137 h0 h4 h10 h12
    · exact r6161 h0 h4 h11 h12
    · exact r69649 h0 h4 h12 h16
    · exact r135185 h0 h4 h12 h17
    · exact hfalse
  have r4129 (h0 : on 0) (h5 : on 5) (h12 : on 12) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r4137 h0 h3 h5 h12
    · exact r4641 h0 h5 h9 h12
    · exact r5153 h0 h5 h10 h12
    · exact r6177 h0 h5 h11 h12
    · exact r69665 h0 h5 h12 h16
    · exact r135201 h0 h5 h12 h17
    · exact hfalse
  have r4161 (h0 : on 0) (h6 : on 6) (h12 : on 12) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r4169 h0 h3 h6 h12
    · exact r4177 h0 h4 h6 h12
    · exact r4193 h0 h5 h6 h12
    · exact r528449 h0 h6 h12 h19
    · exact r1052737 h0 h6 h12 h20
    · exact r2101313 h0 h6 h12 h21
    · exact hfalse
  have r4162 (h1 : on 1) (h6 : on 6) (h12 : on 12) : False := b66 ⟨h1,h6,trivial⟩
  have r4164 (h2 : on 2) (h6 : on 6) (h12 : on 12) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r4172 h2 h3 h6 h12
    · exact r4180 h2 h4 h6 h12
    · exact r4196 h2 h5 h6 h12
    · exact r528452 h2 h6 h12 h19
    · exact r1052740 h2 h6 h12 h20
    · exact r2101316 h2 h6 h12 h21
    · exact hfalse
  have r4353 (h0 : on 0) (h8 : on 8) (h12 : on 12) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r4361 h0 h3 h8 h12
    · exact r4369 h0 h4 h8 h12
    · exact r4385 h0 h5 h8 h12
    · exact r528641 h0 h8 h12 h19
    · exact r1052929 h0 h8 h12 h20
    · exact r2101505 h0 h8 h12 h21
    · exact hfalse
  have r4354 (h1 : on 1) (h8 : on 8) (h12 : on 12) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r4362 h1 h3 h8 h12
    · exact r4370 h1 h4 h8 h12
    · exact r4386 h1 h5 h8 h12
    · exact r528642 h1 h8 h12 h19
    · exact r1052930 h1 h8 h12 h20
    · exact r2101506 h1 h8 h12 h21
    · exact hfalse
  have r4356 (h2 : on 2) (h8 : on 8) (h12 : on 12) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r4364 h2 h3 h8 h12
    · exact r4372 h2 h4 h8 h12
    · exact r4388 h2 h5 h8 h12
    · exact r528644 h2 h8 h12 h19
    · exact r1052932 h2 h8 h12 h20
    · exact r2101508 h2 h8 h12 h21
    · exact hfalse
  have r32777 (h0 : on 0) (h3 : on 3) (h15 : on 15) : False := b9 ⟨h0,h3,trivial⟩
  have r32785 (h0 : on 0) (h4 : on 4) (h15 : on 15) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r32793 h0 h3 h4 h15
    · exact r33297 h0 h4 h9 h15
    · exact r33809 h0 h4 h10 h15
    · exact r34833 h0 h4 h11 h15
    · exact r98321 h0 h4 h15 h16
    · exact r163857 h0 h4 h15 h17
    · exact hfalse
  have r32801 (h0 : on 0) (h5 : on 5) (h15 : on 15) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r32809 h0 h3 h5 h15
    · exact r33313 h0 h5 h9 h15
    · exact r33825 h0 h5 h10 h15
    · exact r34849 h0 h5 h11 h15
    · exact r98337 h0 h5 h15 h16
    · exact r163873 h0 h5 h15 h17
    · exact hfalse
  have r32833 (h0 : on 0) (h6 : on 6) (h15 : on 15) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r32841 h0 h3 h6 h15
    · exact r32849 h0 h4 h6 h15
    · exact r32865 h0 h5 h6 h15
    · exact r557121 h0 h6 h15 h19
    · exact r1081409 h0 h6 h15 h20
    · exact r2129985 h0 h6 h15 h21
    · exact hfalse
  have r32834 (h1 : on 1) (h6 : on 6) (h15 : on 15) : False := b66 ⟨h1,h6,trivial⟩
  have r32836 (h2 : on 2) (h6 : on 6) (h15 : on 15) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r32844 h2 h3 h6 h15
    · exact r32852 h2 h4 h6 h15
    · exact r32868 h2 h5 h6 h15
    · exact r557124 h2 h6 h15 h19
    · exact r1081412 h2 h6 h15 h20
    · exact r2129988 h2 h6 h15 h21
    · exact hfalse
  have r33025 (h0 : on 0) (h8 : on 8) (h15 : on 15) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r33033 h0 h3 h8 h15
    · exact r33041 h0 h4 h8 h15
    · exact r33057 h0 h5 h8 h15
    · exact r557313 h0 h8 h15 h19
    · exact r1081601 h0 h8 h15 h20
    · exact r2130177 h0 h8 h15 h21
    · exact hfalse
  have r33026 (h1 : on 1) (h8 : on 8) (h15 : on 15) : False := b33026 ⟨h1,h8,h15,trivial⟩
  have r33028 (h2 : on 2) (h8 : on 8) (h15 : on 15) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r33036 h2 h3 h8 h15
    · exact r33044 h2 h4 h8 h15
    · exact r33060 h2 h5 h8 h15
    · exact r557316 h2 h8 h15 h19
    · exact r1081604 h2 h8 h15 h20
    · exact r2130180 h2 h8 h15 h21
    · exact hfalse
  have r65569 (h0 : on 0) (h5 : on 5) (h16 : on 16) : False := b65568 ⟨h5,h16,trivial⟩
  have r65632 (h5 : on 5) (h6 : on 6) (h16 : on 16) : False := b65600 ⟨h6,h16,trivial⟩
  have r65920 (h7 : on 7) (h8 : on 8) (h16 : on 16) : False := b65664 ⟨h7,h16,trivial⟩
  have r69696 (h6 : on 6) (h12 : on 12) (h16 : on 16) : False := b69632 ⟨h12,h16,trivial⟩
  have r69888 (h8 : on 8) (h12 : on 12) (h16 : on 16) : False := b69632 ⟨h12,h16,trivial⟩
  have r98368 (h6 : on 6) (h15 : on 15) (h16 : on 16) : False := b65600 ⟨h6,h16,trivial⟩
  have r98560 (h8 : on 8) (h15 : on 15) (h16 : on 16) : False := b65792 ⟨h8,h16,trivial⟩
  have r131105 (h0 : on 0) (h5 : on 5) (h17 : on 17) : False := b131104 ⟨h5,h17,trivial⟩
  have r131168 (h5 : on 5) (h6 : on 6) (h17 : on 17) : False := b131104 ⟨h5,h17,trivial⟩
  have r131456 (h7 : on 7) (h8 : on 8) (h17 : on 17) : False := b131200 ⟨h7,h17,trivial⟩
  have r135232 (h6 : on 6) (h12 : on 12) (h17 : on 17) : False := b131136 ⟨h6,h17,trivial⟩
  have r135424 (h8 : on 8) (h12 : on 12) (h17 : on 17) : False := b131328 ⟨h8,h17,trivial⟩
  have r163904 (h6 : on 6) (h15 : on 15) (h17 : on 17) : False := b131136 ⟨h6,h17,trivial⟩
  have r164096 (h8 : on 8) (h15 : on 15) (h17 : on 17) : False := b131328 ⟨h8,h17,trivial⟩
  have r262240 (h5 : on 5) (h6 : on 6) (h18 : on 18) : False := b262176 ⟨h5,h18,trivial⟩
  have r262528 (h7 : on 7) (h8 : on 8) (h18 : on 18) : False := b262272 ⟨h7,h18,trivial⟩
  have r266304 (h6 : on 6) (h12 : on 12) (h18 : on 18) : False := b266240 ⟨h12,h18,trivial⟩
  have r266496 (h8 : on 8) (h12 : on 12) (h18 : on 18) : False := b262400 ⟨h8,h18,trivial⟩
  have r294976 (h6 : on 6) (h15 : on 15) (h18 : on 18) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r294984 h3 h6 h15 h18
    · exact r294992 h4 h6 h15 h18
    · exact r295008 h5 h6 h15 h18
    · exact r819264 h6 h15 h18 h19
    · exact r1343552 h6 h15 h18 h20
    · exact r2392128 h6 h15 h18 h21
    · exact hfalse
  have r295168 (h8 : on 8) (h15 : on 15) (h18 : on 18) : False := b262400 ⟨h8,h18,trivial⟩
  have r524417 (h0 : on 0) (h7 : on 7) (h19 : on 19) : False := b524417 ⟨h0,h7,h19,trivial⟩
  have r524418 (h1 : on 1) (h7 : on 7) (h19 : on 19) : False := b524290 ⟨h1,h19,trivial⟩
  have r524420 (h2 : on 2) (h7 : on 7) (h19 : on 19) : False := b524292 ⟨h2,h19,trivial⟩
  have r528385 (h0 : on 0) (h12 : on 12) (h19 : on 19) : False := b528384 ⟨h12,h19,trivial⟩
  have r557057 (h0 : on 0) (h15 : on 15) (h19 : on 19) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r557065 h0 h3 h15 h19
    · exact r557569 h0 h9 h15 h19
    · exact r558081 h0 h10 h15 h19
    · exact r559105 h0 h11 h15 h19
    · exact r622593 h0 h15 h16 h19
    · exact r688129 h0 h15 h17 h19
    · exact hfalse
  have r1048705 (h0 : on 0) (h7 : on 7) (h20 : on 20) : False := b1048704 ⟨h7,h20,trivial⟩
  have r1048706 (h1 : on 1) (h7 : on 7) (h20 : on 20) : False := b1048578 ⟨h1,h20,trivial⟩
  have r1048708 (h2 : on 2) (h7 : on 7) (h20 : on 20) : False := b1048580 ⟨h2,h20,trivial⟩
  have r1052673 (h0 : on 0) (h12 : on 12) (h20 : on 20) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r1052681 h0 h3 h12 h20
    · exact r1053185 h0 h9 h12 h20
    · exact r1053697 h0 h10 h12 h20
    · exact r1054721 h0 h11 h12 h20
    · exact r1118209 h0 h12 h16 h20
    · exact r1183745 h0 h12 h17 h20
    · exact hfalse
  have r1081345 (h0 : on 0) (h15 : on 15) (h20 : on 20) : False := b1081344 ⟨h15,h20,trivial⟩
  have r2097281 (h0 : on 0) (h7 : on 7) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2097282 (h1 : on 1) (h7 : on 7) (h21 : on 21) : False := b2097280 ⟨h7,h21,trivial⟩
  have r2097284 (h2 : on 2) (h7 : on 7) (h21 : on 21) : False := b2097156 ⟨h2,h21,trivial⟩
  have r2101249 (h0 : on 0) (h12 : on 12) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r2129921 (h0 : on 0) (h15 : on 15) (h21 : on 21) : False := b2097153 ⟨h0,h21,trivial⟩
  have r33 (h0 : on 0) (h5 : on 5) : False := by
    have h := c3
    rcases h with h3 | h9 | h10 | h11 | h16 | h17 | hfalse
    · exact r41 h0 h3 h5
    · exact r545 h0 h5 h9
    · exact r1057 h0 h5 h10
    · exact r2081 h0 h5 h11
    · exact r65569 h0 h5 h16
    · exact r131105 h0 h5 h17
    · exact hfalse
  have r96 (h5 : on 5) (h6 : on 6) : False := by
    have h := c0
    rcases h with h0 | h1 | h2 | h16 | h17 | h18 | hfalse
    · exact r97 h0 h5 h6
    · exact r98 h1 h5 h6
    · exact r100 h2 h5 h6
    · exact r65632 h5 h6 h16
    · exact r131168 h5 h6 h17
    · exact r262240 h5 h6 h18
    · exact hfalse
  have r129 (h0 : on 0) (h7 : on 7) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r137 h0 h3 h7
    · exact r145 h0 h4 h7
    · exact r161 h0 h5 h7
    · exact r524417 h0 h7 h19
    · exact r1048705 h0 h7 h20
    · exact r2097281 h0 h7 h21
    · exact hfalse
  have r130 (h1 : on 1) (h7 : on 7) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r138 h1 h3 h7
    · exact r146 h1 h4 h7
    · exact r162 h1 h5 h7
    · exact r524418 h1 h7 h19
    · exact r1048706 h1 h7 h20
    · exact r2097282 h1 h7 h21
    · exact hfalse
  have r132 (h2 : on 2) (h7 : on 7) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r140 h2 h3 h7
    · exact r148 h2 h4 h7
    · exact r164 h2 h5 h7
    · exact r524420 h2 h7 h19
    · exact r1048708 h2 h7 h20
    · exact r2097284 h2 h7 h21
    · exact hfalse
  have r192 (h6 : on 6) (h7 : on 7) : False := b192 ⟨h6,h7,trivial⟩
  have r288 (h5 : on 5) (h8 : on 8) : False := b288 ⟨h5,h8,trivial⟩
  have r384 (h7 : on 7) (h8 : on 8) : False := by
    have h := c0
    rcases h with h0 | h1 | h2 | h16 | h17 | h18 | hfalse
    · exact r385 h0 h7 h8
    · exact r386 h1 h7 h8
    · exact r388 h2 h7 h8
    · exact r65920 h7 h8 h16
    · exact r131456 h7 h8 h17
    · exact r262528 h7 h8 h18
    · exact hfalse
  have r4097 (h0 : on 0) (h12 : on 12) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r4105 h0 h3 h12
    · exact r4113 h0 h4 h12
    · exact r4129 h0 h5 h12
    · exact r528385 h0 h12 h19
    · exact r1052673 h0 h12 h20
    · exact r2101249 h0 h12 h21
    · exact hfalse
  have r4160 (h6 : on 6) (h12 : on 12) : False := by
    have h := c0
    rcases h with h0 | h1 | h2 | h16 | h17 | h18 | hfalse
    · exact r4161 h0 h6 h12
    · exact r4162 h1 h6 h12
    · exact r4164 h2 h6 h12
    · exact r69696 h6 h12 h16
    · exact r135232 h6 h12 h17
    · exact r266304 h6 h12 h18
    · exact hfalse
  have r4352 (h8 : on 8) (h12 : on 12) : False := by
    have h := c0
    rcases h with h0 | h1 | h2 | h16 | h17 | h18 | hfalse
    · exact r4353 h0 h8 h12
    · exact r4354 h1 h8 h12
    · exact r4356 h2 h8 h12
    · exact r69888 h8 h12 h16
    · exact r135424 h8 h12 h17
    · exact r266496 h8 h12 h18
    · exact hfalse
  have r32769 (h0 : on 0) (h15 : on 15) : False := by
    have h := c1
    rcases h with h3 | h4 | h5 | h19 | h20 | h21 | hfalse
    · exact r32777 h0 h3 h15
    · exact r32785 h0 h4 h15
    · exact r32801 h0 h5 h15
    · exact r557057 h0 h15 h19
    · exact r1081345 h0 h15 h20
    · exact r2129921 h0 h15 h21
    · exact hfalse
  have r32832 (h6 : on 6) (h15 : on 15) : False := by
    have h := c0
    rcases h with h0 | h1 | h2 | h16 | h17 | h18 | hfalse
    · exact r32833 h0 h6 h15
    · exact r32834 h1 h6 h15
    · exact r32836 h2 h6 h15
    · exact r98368 h6 h15 h16
    · exact r163904 h6 h15 h17
    · exact r294976 h6 h15 h18
    · exact hfalse
  have r33024 (h8 : on 8) (h15 : on 15) : False := by
    have h := c0
    rcases h with h0 | h1 | h2 | h16 | h17 | h18 | hfalse
    · exact r33025 h0 h8 h15
    · exact r33026 h1 h8 h15
    · exact r33028 h2 h8 h15
    · exact r98560 h8 h15 h16
    · exact r164096 h8 h15 h17
    · exact r295168 h8 h15 h18
    · exact hfalse
  have r65537 (h0 : on 0) (h16 : on 16) : False := b65537 ⟨h0,h16,trivial⟩
  have r65600 (h6 : on 6) (h16 : on 16) : False := b65600 ⟨h6,h16,trivial⟩
  have r65664 (h7 : on 7) (h16 : on 16) : False := b65664 ⟨h7,h16,trivial⟩
  have r65792 (h8 : on 8) (h16 : on 16) : False := b65792 ⟨h8,h16,trivial⟩
  have r131200 (h7 : on 7) (h17 : on 17) : False := b131200 ⟨h7,h17,trivial⟩
  have r262272 (h7 : on 7) (h18 : on 18) : False := b262272 ⟨h7,h18,trivial⟩
  have r4194336 (h5 : on 5) (h22 : on 22) : False := b4194336 ⟨h5,h22,trivial⟩
  have r4194432 (h7 : on 7) (h22 : on 22) : False := b4194432 ⟨h7,h22,trivial⟩
  have r4198400 (h12 : on 12) (h22 : on 22) : False := b4198400 ⟨h12,h22,trivial⟩
  have r4227072 (h15 : on 15) (h22 : on 22) : False := b4227072 ⟨h15,h22,trivial⟩
  have r4259840 (h16 : on 16) (h22 : on 22) : False := b4259840 ⟨h16,h22,trivial⟩
  have r1 (h0 : on 0) : False := by
    have h := c6
    rcases h with h5 | h7 | h12 | h15 | h16 | hfalse
    · exact r33 h0 h5
    · exact r129 h0 h7
    · exact r4097 h0 h12
    · exact r32769 h0 h15
    · exact r65537 h0 h16
    · exact hfalse
  have r64 (h6 : on 6) : False := by
    have h := c6
    rcases h with h5 | h7 | h12 | h15 | h16 | hfalse
    · exact r96 h5 h6
    · exact r192 h6 h7
    · exact r4160 h6 h12
    · exact r32832 h6 h15
    · exact r65600 h6 h16
    · exact hfalse
  have r128 (h7 : on 7) : False := by
    have h := c0
    rcases h with h0 | h1 | h2 | h16 | h17 | h18 | hfalse
    · exact r129 h0 h7
    · exact r130 h1 h7
    · exact r132 h2 h7
    · exact r65664 h7 h16
    · exact r131200 h7 h17
    · exact r262272 h7 h18
    · exact hfalse
  have r256 (h8 : on 8) : False := by
    have h := c6
    rcases h with h5 | h7 | h12 | h15 | h16 | hfalse
    · exact r288 h5 h8
    · exact r384 h7 h8
    · exact r4352 h8 h12
    · exact r33024 h8 h15
    · exact r65792 h8 h16
    · exact hfalse
  have r4194304 (h22 : on 22) : False := by
    have h := c6
    rcases h with h5 | h7 | h12 | h15 | h16 | hfalse
    · exact r4194336 h5 h22
    · exact r4194432 h7 h22
    · exact r4198400 h12 h22
    · exact r4227072 h15 h22
    · exact r4259840 h16 h22
    · exact hfalse
  have r0 : False := by
    have h := c2
    rcases h with h0 | h6 | h7 | h8 | h22 | hfalse
    · exact r1 h0
    · exact r64 h6
    · exact r128 h7
    · exact r256 h8
    · exact r4194304 h22
    · exact hfalse
  exact r0
#print axioms exclude8

end FourDistanceForest
