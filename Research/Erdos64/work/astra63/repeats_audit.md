# Audit of the independent-triangle proof with arbitrary repeats

**Verdict.** The shortened written proof of independent_repeats.md passes
under its stated assumptions. The result concerns a spanning factor of
triangles and pentagons in a nonempty finite simple cubic graph, with
no seams joining two designated triangles. It does not require the
quotient to be simple, and it gives no unrestricted conclusion for graphs
without that factor condition.

The reviewed revision of independent_repeats.md has SHA-256
~~~text
8241b864aa400109b7376256f2ae69dabfa3fb5cf97e0b53f668dbf37b35796f
~~~
Line numbers below refer to that copy. This is a written independent
review with local computation, without a graph-level formalization.

## Local reductions and arithmetic

* Lines 9–23. A doubled incidence uses diagonal pentagon sockets.
  Two doubles on one pentagon would have four distinct sockets whose
  two disjoint unit arcs each join the two triangles. The six interior
  and seam edges outside those arcs complete a simple eight-cycle.
  After fusion, the only dyadic-missing parallel menu pairs are M with
  consecutive P, M with G, and diagonal P with T. The last is an
  original double which would already have been fused. Every remaining
  double needs a distinct occurrence of the 17 pair at an endpoint.
  At most two such occurrences are possible between the same two sites,
  whereas three seams would require three.
* Lines 25–39. The expanded counts add one site and one triangle for
  each M or R. A mixed internal transit has extreme prices 3 and 7,
  matching the extremes from a consecutive pentagon, a triangle, and
  one seam. An E has maximum 7, adding **three** to the maximum 4 of
  a consecutive pentagon. The exact upper endpoint in the new proof
  is correct. The preliminary estimate with \(+2e\) understated
  this maximum by one per E. Any two of the
  counted increment sets have an interval sum. Every further menu has
  successive gaps at most three. An R alone also supplies an interval.
* Lines 43–53. Put \(W=\delta+e+2g\). The full interval has
  \(U-2L=W-3b\). For integer \(L>1\) the first power at least \(L\)
  is at most \(2L-2\), proving the criterion. For \(b=2\) a miss
  requires the power immediately below \(S+2\) to be \(S\) or
  \(S+1\), since doubling any smaller power would reach the interval.
  If \(\delta>0\) the first case is impossible by the parity of \(e\)
  and \(h\). In the second case \(1\le\delta\le2,\ e=1,\ g=0\), and
  \(2h+2\) is dyadic. Thus \(h\) and \(\delta\) are odd, forcing
  \(\delta=1\). The shorter-menu exceptions in the text also check.
  For a single ordinary bad turn and G, the missing increment two
  would give an odd total physical length.

## Paths and changed turns

The path-length clarification on line 62 is valid. A longest permissible
path has at least two edges. Use two distinct neighbors of T if present,
the sockets 1 and 3 of F if present (their E turn excludes a repeated
neighbor), or consecutive neighbors of an ordinary P in the all-P case.
This justifies the earlier incident seam in the repeated-predecessor
switch on line 99.

The prefix spacing conditions guarantee at least \(1+7(r-1)\) distinct
thin–thin seams when \(r\ge1\) old bad turns lie strictly inside a
suffix. At \(r=2\) the lower bound is eight, already exceeding the
seven needed for three bad turns. With one old bad turn the Z price
test forces the unique thin–thin seam to be the one entering that turn.
The pivot immediately precedes it and is an ordinary P. Hence the
closing end at the terminal must be thick. At F the exits on line 81
are thin E or R turns. No such pair can be parallel to the arrival,
and neither the Z nor alternating exception survives.

At a terminal T, if the longer suffix is Z its pivot is \(p=s-1\),
and \(q\ge s\). The shorter suffix has no thin–thin seam, including
its new closing seam. The same is true when the longer suffix was
already alternating. Thus the shorter miss has an ordinary P pivot,
as does the longer one. Replacing the successor at \(q\) can change
a bad-turn count but cannot change any expansion or E count, since
\(q\) is an ordinary P. The terminal T is also ordinary. This proves
the strict nesting and exact middle count \(S_p-S_q+4\). In the Z case
the two dyadics satisfy \(D\ge2D'\), \(D'\ge8\). The middle interval
starts no later than \(D-D'+6\) and ends no earlier than
\(2(D-D'+3)-3\), so contains \(D\). In the alternating case write
\(S=S_p-S_q+4\). Then \(S_q\ge8\) and
\(S_p\ge2S_q\) imply \(S+2\le S_p\le 2S-2\), proving the stated hit.
The remaining one-T case has a bad backward turn at the later P pivot as claimed.

For a repeated predecessor at an ordinary P endpoint the predecessor
is F with its 1 and 7 seams both joining that endpoint. Since the path
is vertex-simple, the incoming seam of F uses 3 or 4. Entering the
terminal via F socket 1 therefore gives an E. The switch keeps all
earlier turns unchanged and imposes no condition at F. The two good
exits at the terminal are diagonal to one another, so one is outside
the repeated pair. Its closure retains the E and cannot have type Z.

When the longer suffix crosses the last bad turn and is pure P, the
rotation at \(q=s\) removes that turn and reverses only a good subpath.
All retained bad turns have unchanged indices and preceding runs. In
the later one-M case on line 113, if \(q\) itself was M then its old
two sockets are 1 and 7. The closing seam uses 3 or 4. Replacing the
forward edge changes this turn to E or R and creates a thin–thin
closing seam. Each of these cases gives a full interval with its only
ordinary bad turn at the endpoint. The pure-tail calculation then gives
seven immediately preceding ordinary P–P seams even if no old bad turn
exists. The final exits are legal, and the last diagonal-pair alternatives
require only the previously established pure P rules.

## Reproducible controls

Run the standalone checker with assertions enabled.
~~~text
python -B check_repeats_audit.py
~~~
The transcript is in check_repeats_audit.txt. The checker derives all
local physical menus by depth-first search and verifies all fifteen
pairs of counted increment types. It checks 922 ordered endpoint
assignments for parallel seams, the 40 applicable P predecessor switches,
and every permitted change of a fused 17 turn. The 441200 arithmetic
profiles through 18 logical turns include abstract multisets without a
realizable cyclic ordering. This bounded check tests the formulas and
exception lists. The proof for arbitrary order is the inequality argument.

The final controls vary a concrete **open subcubic fragment**. They
do not assert a cubic host or path optimality. Each has a run of
seven P–P seams into
a unique old diagonal, a Z suffix with \(D=32\), and an alternating
nested suffix with \(D'=8\). The checker reconstructs simple physical
cycles for every length listed in each range. The two suffix ranges
are \([33,62]\) and \([9,15]\), so neither contains a dyadic.
The two possible backward choices at the later pivot give middle ranges
\([30,53]\) and \([29,54]\), respectively. Each contains 32.
The checker repeats both cases after replacing a shared T/P pair by a single M or R transit, so the same
calculation tests expansions counted in both nested suffixes.
