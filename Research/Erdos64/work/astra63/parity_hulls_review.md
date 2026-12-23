# Independent audit of the parity reductions

**Correction to the first draft of parity_hulls.md, now applied.** If A has at least two
distinct labels and B just one label y, the separate leaves bearing
y can reach the A hull at several vertices. Reidentifying those leaves
does not give a single gate. Thus exclude this case and its reflection
from the two-sided disjoint-hull argument and use parity_singleton.md.
The replacement separates actual outside components, allows every
eligible y incidence, and uses the accessible matching theorem
parity_virtual.md with the even continuation option. It needs no
control on the number of gates. Its new interval argument controls
a free x, a free y and a possibly repeated paid A label by one
independent nonzero length change per triple of nested rungs, inside
simultaneously skipped A intervals.

Subject to this repair, I found no further gap in the requested
steps. Scope is written arguments with their existing dependencies,
not formal verification.

* large_odd_ear.md also works at order at most N for m≥4. Each
  single-neighbor test is strictly smaller because P is omitted
  except possibly one site. At a central site a wrong-parity
  replacement keeps more than m edges on the other side and hence
  contradicts maximality. The Menger test in U has no separating
  singleton since the trapped cycle part would be a nonempty subset
  behind at most one neighbor. A second label tests even repeated
  incidences of a first label. The bipartite volume estimate follows
  from physical_three.md part 3. If N is at most its fixed cutoff
  then the volume is trivially bounded instead.
* In parity_hulls.md the one-free comparison works after trimming
  the indicated leaves. The exceptional common-contact case uses
  the *other* apex edge after pruning, which is valid for an
  unspecified label. The gate price comparison for an ordinary
  nonbare piece and the volume estimates hold when both hulls are
  nontrivial, both are trivial, or there is only one occupied side.
  For nontrivial hulls, including all vertex nodes of a represented
  block preserves the tree property. Any joining tree segment
  meets each disjoint hull at one gate. The bipartite color tests
  at repeated leaves use an actual distinct label. Single-edge
  middles, when present, determine the flip.
* In parity_growth.md formula (5) from length_growth.md uses an
  even number of chosen ears. Their P saving mod two is the sum
  of the individual colors because each chosen tip occurs once
  among the omitted gap endpoints. Grouped equal-y tree distances
  have the required parity for the retained color, so both the
  strict bound on price differences and all same-x-rail local
  choices remain valid. With both tip lists distinct the maximum
  nested-list weight is superadditive under strict nesting. The
  increasing-chain partition provides the small-weight bound.
  In the tripod argument with disjoint tips each inner doubly
  nested list becomes an increasing list in the other child.
  Each local reversal has the correct parity. Distinct nonneutral
  intervals count by the independent sign-pair argument, even
  when the first chosen substitution in a node is odd. The
  grouped assignment loses at most a factor two to color and
  each W occurs in only one chosen node. I did not audit the
  bounded-degree remainder as requested.
* The no-lines application in parity_growth.md uses the retained
  full incidences. A full W belongs to the block of an extreme
  P-ear since the other contacts are on that section and an
  omitted branch would have just one outside site. Each nonbridge
  block gives a nonzero signed change, and alternating blocks pay
  for the block count. Consecutive bridges have deficient
  junctions, so the local bivalent total is sublinear. The bounded
  tests of no_lines.md hold by N and the cited full-pole results
  once m is large. Alternatively the chosen-parity section of
  local_exact_chain.md applies directly at linear retained volume.
* In parity_reduce.md the simultaneous matching keeps all local
  menus private despite unused contacts. The full current free
  sets in the later rounds must be disjoint, exactly as imposed,
  to lift the projected powers. Their at most four internal free
  visits split into at most five proper ears. In a pendant
  specified-incidence test the only exception to the two-parity
  output is when a leaf root meets the requested apex neighbor,
  giving price two of unspecified parity. This price suffices in
  the anchored application. The largest gap works by the
  first-hit approach through the expanded hull, including at a
  block vertex not itself a cutvertex. The exit leaf and its
  interior are separate from the chosen pair passage. Three
  rounds reduce four free sites to at most one.
