# Independent audit of six_clusters.md

**Verdict.** The candidate passes under its stated assumptions. The graph is
nonempty, finite, simple and cubic. Each vertex lies on a pentagon or on a
triangle meeting a pentagon. This last condition excludes the isolated
triangle type from the seven-piece list. Neither the path proof nor the
following audit deals with an arbitrary number of such isolated triangle
pieces.

The initial candidate and the subsequently checked revision of
six_clusters.md have the respective SHA-256 digests

~~~text
e50d704869120d84eca86d9a4cbe3e029b6f765b27451ce7b6a5b3af9ab37381
07afe3dd8ca03ad7b50a0ee60bee1e9e96cb96be74fb42a5dab280f01d7cb412
~~~

The [published revision](https://github.com/EvanDashRust/Conjecture-Killers/commit/9e4585bc58d82a72bdaed664dd55afe4067acfbb) removes three spaces on the otherwise empty line 68 of the second file. Restoring just those spaces gives its stated digest. The published digest is
~~~text
23258506e32d7962bcb28566bba3ac96ec02538300c2b4d11583b69c70941c50
~~~

The standalone checker [check_six_audit.py](check_six_audit.py) uses the candidate numbering
and Python 3.10+ with assertions enabled. Its transcript is in
[check_six_audit.txt](check_six_audit.txt). The local controls support the written proof. They
do not constitute a formalization of the path optimization.

## A second proof of the finite classification

For a connected component of the edge union of all triangles and pentagons,
start with one polygon. Add polygons that touch the current connected piece
and supply a new edge. An old vertex has at least two old incident edges.
By cubicity, a new polygon cannot pass through an old vertex using two new
edges. Thus the new parts are **ears** between distinct sockets, with all
their interior vertices fresh, separated on the polygon by nonempty old
segments. Each ear has at most four edges.

There are at most two ears. If there are two, one has length one, since
the whole polygon has length at most five. Every two sockets in each
listed piece have some old path of length one, two or three. The local
menu calculation verifies this, including the triangle separately.
Consequently a legal new single edge between sockets must already close
a triangle. A path of length one would duplicate an edge, and a path of
length three would force a square. Add the triangle first. This leaves
only the other ear of the new polygon, whose complementary path is now
old. Thus single-ear additions suffice for induction on the entire union.

For an ear of length \(d\) and an old turn price \(c\) including one
seam, the resulting cycle length is \(c+d-1\). Exclude duplicates and
any occurrence of 4 or 8, and require some occurrence of 3 or 5. Every
new cycle uses the whole ear because its fresh internal vertices have
degree two in this partial graph. The checker compares the resulting
graph with each of the seven listed graphs by all degree-preserving
vertex bijections. Of 164 socket-pair and length choices 21 survive.

| Piece | Socket pair type | Ear length | Result | Labeled choices |
|---|---|---:|---|---:|
| T | any | 4 | R2 | 3 |
| P | p | 2 | R2 | 5 |
| P | t | 3 | X | 5 |
| X | a | 2 | R6 | 2 |
| X | c | 1 | R5 | 2 |
| R2 | a | 2 | R4 | 2 |
| R2 | s | 2 | R5 | 1 |
| R2 | w | 3 | R6 | 1 |

This recovers the classification without consulting an order cutoff.
It also shows why there is no remaining seam within a piece. The two
parallel-seam menus miss exactly for a pair from
\(\{p,a,g\}\times\{d,s,k\}\), up to reversal. At every piece the graph
of socket pairs potentially participating in these doubles is triangle-free,
so no three seams join the same pair of pieces.

## Price tests and the short menus

The physical search finds the stated 15 price sets across all 38 socket
pairs on the six non-T pieces. There is a useful finite check covering
all numbers of ordinary p turns. If a fixed sumset has maximum \(H\) and
contains \(H-2,H-1,H\), adding \(k\) p turns gives the full interval
\[
 [H-2+2k,\ H+5k].
\]
Indeed the three consecutive values can be translated by every \(3i\),
\(0\le i\le k\), after adding \(2k\). For \(k\ge H-6\) its upper endpoint
is at least twice its lower endpoint minus two. Therefore only smaller
eligible \(k\) need checking. This argument applies to the following
bases used in the checker.

* One t and one non-P, and two t and one non-P at order at least four.
  The former misses only for s at total order three.
* The bases aa, ab, ac, ad, bb, bc, bd, sa, sb. The only miss at order
  at least three is sa with four p turns. A second a in place of p
  gives 32.
* One wide interval turn, one e, one g, two t, and three t from order
  four onward.

For the reductions with more non-P sites, two t or a wide interval
already supply a full interval, as do tb, tc, td, te, tk, ts, sb,
bb, bc and bd. Every other menu has successive gaps at most three.
Under the restrictions of price test 2 any wide interval suffices by
slack unless s occurs alongside neutral turns only. Otherwise reduce
e to b, g to a, k to d. Keep two b or a b with c or d when available.
Those pairs fill the interval with sufficient slack. In the remaining
cases reduce spare a turns to p and use the displayed bases. With s,
a b fills the interval with slack at least minus two, leaving the sa
case just checked. The analogous one-t argument uses ta if there is no
second unit or wide interval. These tests handle the gapped cases
without using a saturated interval when only its extrema are known.

## Continuation through fresh sites

Here it is important that the policy applies to the **new** part of a
path only. A return to an earlier fresh site at distance at least two
creates a circuit of non-P sites with at most one nonnormal turn.
The only possible miss has an s at that earlier pivot and all subsequent
turns neutral. The two ordered triples of sockets
\((\text{arrival},\text{departure},\text{return})\) at a possible pivot
are exactly \((3,4,2)\) and \((5,4,2)\) at R2. Departure through 2 on an
r turn requires 4 to have already gone to the base or the predecessor,
so 4 could not accept the return. In particular the old pivot turn
was a and positive. It must be the last positive fresh turn. There is
at most one unused seam producing s there.

The one-choice r continuation after arrival at 3 or 5 of R2 needs a
separate check. If socket 4 returns to the fresh predecessor, the pair
at that predecessor is d, s or k. An X predecessor has positive normal
turns. At R2 the outgoing seam cannot have used 2, since 4 would then
have led to an earlier site. At R6 the policy never sends through 2.
Thus the R2 or R6 predecessor left through 4 and used a or e. The
checker verifies positivity on all twelve predecessor triples of this
kind. This predecessor lies strictly inside any longer return circuit,
excluding the all-neutral tail. The remaining neutral continuations
have two choices, of which at most one can close to the unique pivot.
At the start of the no-P argument an initial R2 can act as a pivot
only before any positive fresh turn. The first immediate parallel case
has no earlier site beyond that predecessor to hit. These checks justify
growth until a base return or a new P, including the argument producing
two P sites in the first place.

At a good outlet of the optimized path, reaching a second fresh site
would leave only the old-t neutral exception. While that exception is
possible, every completed fresh turn was neutral. In particular there
is no earlier fresh s pivot and no forced r due to a parallel fresh
predecessor. The two remaining neutral exits have pair w or g, which
cannot both reach the same ordinary P pivot \(j-1\). A positive choice
kills the exception permanently. Finiteness therefore excludes a second
fresh site.

The first-site alternatives then check as written. On an outer R2
arrival the a choice must already lead to the base before trying r.
The a miss forces four final ordinary p turns, which prevent the r
neutral exception. The two a exits on arrival at 4 have different
neighbors. An X arrival at 1 has at least two different b neighbors
because triples are impossible. At an outer X arrival the a and b
exits together make b, so have different neighbors. In the mixed
six-site exception the shorter closure must have order five and use b,
leaving the triangle s,t,b with \(5+4+7=16\).

## P-site optimization and the final portion

A legal extension to a new P increases the optimized count independently
of how many new non-P sites were required. The rotation at \(q=j\)
keeps the P count and distinct P endpoints, because the suffix is pure
P there. It removes the last t and leaves all earlier protected indices
unchanged. Switching a doubled last seam changes only the turn at a
non-P predecessor. The 20 ordered predecessor triples all admit a
positive normal choice. In the relevant a or b cases the replacement
is c, r or b. If the six-site exception applies, s,t, one c or r, and
three p already have minimum 16.

For a good closure with just one old t and a second t at its pivot,
the sole remaining positive contribution must be the p at the endpoint.
The pivot must immediately precede the old t. The lower endpoint is
\(8+3n_r+4n_u\), with a miss requiring \(7+3n_r+4n_u\) dyadic.
Thus \(n_r\equiv3\bmod4\), so the shorter direct suffix indeed has
a neutral predecessor and a filled interval. Its worst slack is
\(1-3=-2\). With two or more interior old t turns the disjoint
three-site runs give the claimed lower bound on slack. For a non-P
pivot at least two preceding P sites before the first t are available,
and three positive units if the pivot is R2.

On the exceptional longer suffix s,a and four p, the strict-interior
case gives s,a,p,t,t on the middle circuit, admitting 16. If a occurs
at the later pivot, the order-three middle case requires a forward b,
so the closing socket is 1 on X and the backward turn is b too. With
a sole non-P at the later pivot, backward s forces original and forward
r,a in some order, one already successful. The checker directly tests
these socket implications and all the exceptional middle prices. A
supplementary check compared 7469 candidate turn profiles through 24
sites, conditional on a missed longer closure, with both companion
circuits. Only pure tails and the stated shape (2) survived. The
unbounded conclusion uses the proof's site-position argument.

## Diagonal exits and the second closure

The earlier-landing exception has exactly three positive units. At the
X site in the order-four good closure the original turn must then be b.
Its onward and shortcut sockets form c, so the incoming socket is 1
and replacing the onward edge preserves b. The two unchanged t turns
fill the range. Even with the worse new choice at z the extrema cover
\(15+N\).

For the last fresh return, \(d\in\{0,1\}\) and the exceptional dyadic
is \(D=5+2d+N\). Reclosure via the earlier good link has
\(k=m-p_0-d-2\) internal p turns between the pivots. All three changed
turns are on distinct sites. For \(k\ge5\) a filled interval already
has slack at least \(k-7\). For \(k\le4\), if \(D\ge16\), the lower
constraint is weakest as \(D\) grows, and the upper constraint cancels
\(N\). Thus the checker need only test \(D=16\) and \(D=8\). The
exceptional upper endpoint at \(k=0,d=1\) uses the c maximum 6.
At \(D=8,d=0,k=3,4\) the filled interval contains 32. The excluded
\(k=2,d=0\) would give the impossible distance four to \(p_0\).

If there is no wide interval on this new circuit, only a single fresh
b remains. Pairing it with t or any non-P at the earlier pivot fills
or hits by the price tests. When all other turns are p the two good
links at z make opposite choices against the same diagonal outlet.
Switching to the later link creates t at z and preserves the turn at
the landing pivot. If the later pivot has forward t, its shorter pure
suffix has at least five sites, supplying the two required extra p turns.
Thus the last gapped case is genuinely covered.

## Physical controls for the two shortcuts

Both constructions below are open subcubic fragments. They test the local
arguments without claiming optimal paths or dyadic-free closed hosts.
The checker reconstructs a distinct-vertex physical cycle for every
attainable length on each indicated circuit.

* The old-t example uses three r and two u turns giving \(N=17\).
  The original closure realizes \([33,63]\), missing 32 and 64.
  Switching the final three-edge portion to the X shortcut gives
  \([28,54]\) or \([29,53]\) depending on the diagonal outlet.
  Both contain 32.
* The final gapped example uses a path of 42 ordinary pentagons with
  pivots 0 and 8, and a single fresh X with a b turn. The longer good
  suffix, shorter good suffix, middle circuit, original fresh return
  and reclosure via pivot 0 all miss. Their respective orders are
  42, 34, 10, 3 and 43. Reclosing the same fresh return via pivot 8
  gives order 35 and the interval \([73,175]\), containing 128.
  This verifies that the choice of the second good link can matter.
