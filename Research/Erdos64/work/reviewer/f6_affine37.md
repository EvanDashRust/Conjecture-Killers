# Markings of the order-1332 affine bases

Section 5 of [García's preprint](https://arxiv.org/html/2609.04686v1)
leaves the orientation instances on certain girth-14 affine Cayley graphs
unresolved. Earlier [formal work for p=29 and p=31](https://www.trureturing.org/research/garcia-2026-erdos64-agl31-orientation/)
explicitly excludes the p=37 multipliers 17 and 24 from its negative argument.
For these two multipliers the constant g mark succeeds.

Normalize generators on the affine line over F37 to t(x)=−x and
g(x)=a x+1, with r=g^(-1), and use the right Cayley graph.
The affine change of coordinates y=((a−1)x+1)/2 sends the generators
to t(y)=1−y and g(y)=a y. At every graph vertex mark its g incidence.
In the H15 expansion, an undirected g/r edge then has incidence weights
1+3=4 and a t edge has weights 3+3=6. These are exactly the external
cycle weights derived in f6_bounds.md. Equivalently, use weights 2,3
on the base and show that its weighted girth exceeds 32.

## Direct arithmetic verification for a=17

The multiplier has order 36: 17^12=26 and 17^18=−1 mod 37.
A short simple base cycle gives a cyclically reduced relation. A word
with no t has weight at least 72. Otherwise rotate the word to

    g^(x1) t g^(x2) t … g^(xk) t

where every x_i is a nonzero signed integer. The group has t^2=1 and
immediate reversal is forbidden. Supposing the weight at most 32 gives
2 sum |x_i|+3k≤32. The linear part implies

    (−1)^k 17^(sum x_i)=1.

Since sum |x_i|<18, k must be even and sum x_i=0. Thus k is 2, 4 or 6.
If S_j=x_1+⋯+x_j with S_0=0, the translation part of the affine product
vanishes exactly when the sum of 17^(S_j) over even j=0,...,k−1 is
equal to the corresponding sum over odd j. Subtracting a common integer
from every level S_j preserves this condition.

* For k=2 the condition 17^(x_1)=1 is impossible.
* For k=4 the total variation sum |x_i|≤10 and the partial sums form
  a closed walk. Its range is at most five. Shift it into [0,5]. The
  powers 17^i at these six levels are 1,17,30,29,12,19. Among their
  21 unordered pair sums with repetitions, modulo 37 the only repeated
  value is 31, from exponent pairs {0,2} and {4,5}. If the two pairs
  of levels agree as multisets, some adjacent partial sums coincide,
  since every even position is adjacent to both odd positions in a
  four-cycle. If the pairs are {0,2} and {4,5}, a closed walk alternating
  these low and high pairs has total variation 2(4+5−0−2)=14. Both
  alternatives contradict the restrictions.
* For k=6, the nonzero x_i have total absolute sum at most seven and
  even, hence all six have absolute value one. The levels fit in [0,3]
  after translation. The two index parity classes use opposite level
  parities. The sum of three powers with levels in {0,2} lies in
  {3,32,24,16}, and with levels in {1,3} it lies in {14,26,1,13}.
  The sets are disjoint modulo 37.

Thus the replacement excludes every external cycle of length at most 64,
and the internal blocks avoid all dyadic cycles. As 24 is the inverse
of 17 in F37, replacing each exponent by its negative gives the same
proof there. Indeed the lower bound on the external girth is attained
at 68: the word gtggtgtrtrtrrt gives a simple 14-cycle with six t
edges for a=17. This supplies a 19980-vertex witness for the specific
affine-family question; the general f(6) bound in f6_bounds.md is smaller.

## All girth-14 multipliers at p=37

The external girth 68 is optimal across this entire affine construction,
even if the marked generator varies arbitrarily from vertex to vertex.
Indeed put A=tgtr and B=gAr. Both are translations, hence commute.
Freely reducing the commutator A B A^(-1) B^(-1) and cyclically cancelling
its two ends gives the nonbacktracking word tggtrtrtggtrtr. This universal
closed walk has 14 steps and six occurrences of t. Its omitted incidences
have types t,g,r with multiplicities 2,6,6, by decomposing at t edges.
If T of the N group elements mark t, then across the N left translates of
this walk the mean number of blocking turns is 6−4T/N ≤ 6, even when the
walk repeats vertices. Thus some translate has edge-weight sum at most
4·14+2·6=68 in the physical minimum-transit metric. A nonbacktracking
closed walk in a simple graph contains a simple cycle of no greater weight,
since all weights are positive. Its simple base cycle lifts to an external
physical cycle of exactly its weight using minimum terminal transits.

f6_affine.py checks all 12 primitive multipliers by enumerating every
simple cycle up to length 16 through the identity as a union of two
short paths. Translation covers the entire Cayley graph. The exact
table is in f6_affine37.log. The multipliers giving girth 14 are
5,15,17,22,24,32, and there are no 15-cycles for any of these.

The four cases 5,15,22,32 admit both a 14-cycle with four t edges
and a 14-cycle with six t edges. A 14-cycle with b t edges omits
generator types t,g,r at 14−2b,b,b vertices (each of its directed
intervals in the g/r factor contributes one omitted g and one omitted
r). Let T be the number of vertices carrying the mark t and N the
order of the affine group. The total number of blocking turns over
the N left translates of such a cycle is bN+(14−3b)T.
Avoiding C64 requires at least five blockers on every such translated
cycle, since all H15 terminal-path length spectra are consecutive and
include the required lengths. For b=4 this forces T≥N/2; for b=6 it
forces T≤N/4. These are incompatible. Thus no orientation works for
these four multipliers, whereas the constant g orientation works for
the two remaining cases. The normalization of all nondegenerate
generator pairs to the form above is the same affine-change argument
spelled out in the linked earlier p=29,31 work.
