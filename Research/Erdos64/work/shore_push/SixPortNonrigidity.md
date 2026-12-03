# The exact two-mate shore cannot have a single disjoint length sum

Assume the original globally least unrestricted counterexample is
cubic and has the specified proper maximum-cut crossing shore B.
Write X1,X2 for the two X mate ends, Y1,Y2 for the two Y mate ends
and X0,Y0 for the two spare degree-two sites. Every other site is
cubic. B has equal class sizes m, is 2-connected and has no dyadic
cycle. Every cyclic bipartite subgraph has cubic deficiency at
least six as proved in `CyclicCuts.md`. Count missing degrees
with multiplicity, including at leaves.

**Claim.** At least two different even total lengths occur for two
vertex-disjoint X-mate-end to Y-mate-end through paths, allowing
either cross pairing. Adding the two real mates gives one physical
simple cycle for each of these lengths plus two.

Suppose every through system has the same total. Obtain one from
2-connectivity and orient both paths P,Q from X to Y. An unused
incidence at an ordinary rail site can be a chord, rung or component
attachment. A same-rail chord is impossible by shortcutting. A
spare port on a rail has no extra incidence.

For a component C outside the two rails write r for its number of
rail attachments and h for its number of spare ports. All feet are
distinct. Each same-rail pair at positions i<j has internal distance
j−i−2 between its neighbors in C, since every detour must give the
original total. Three feet on a single rail contradict triangle
inequality. Thus r≤4; a pair on one rail sharing its neighbor
would give a physical square. The component deficiency is r+h.
If C is a tree its order is r+h−2. With no spare port C must be a
singleton or an edge, since a cyclic C would have deficiency at
most four. The singleton has two same-rail feet, already excluded.
On the isolated edge each end meets both rails, by the same square
test. This gives two private length-two rungs with an edge between
their middle sites. The two feet on each rail are three positions
apart. Call these and the direct cross edges the normal rungs.

The components carrying spare ports have total order at most six.
This follows for trees by summing h+2 over them. A cyclic one uses
both spares and has r=4. It has no leaf (peeling would leave a cyclic
subgraph with deficiency at most five), nor a bridge (both sides
would be cyclic of summed deficiency eight). Subcubicity then gives
2-connectivity. Its four attachment vertices are distinct, degree
two inside C. The constant internal path lengths on each same-rail
pair give the two crossed separating pairs by the argument for
a,b,c,d in `DisjointSectionSwitch.md`: each of their two deletions
separates the other pair. Consider a component after deleting all
four tips. Each tip has just one edge into each of the two channels
formed by deleting its own pair. Thus this component has at most
two outgoing edges, at most one to a member of each pair. Its
deficiency is at most two plus its number of original spares, at
most four. It is acyclic, so its order is at most its number of
spares. Restoring the four tips gives at most six sites in C.

Let E be the total count of exceptional sites on the two rails:
spare ports on the rails and feet of components containing a spare.
E≤8, since a component uses at most four feet and there are only
two spares. All remaining rail sites are paired by normal rungs.
Order them on each side by their matched rank, leaving N such
positions per rail. For an inversion the two disjoint switched
paths force the sum of the two PHYSICAL position gaps to equal
the sum of the rung lengths. Inverting two rungs of equal lengths
would thus give a square or octagon. Every inversion has total
physical gap three and one short and one long rung. Its rank
gap sum is consequently at most three.

Permutations with this rank condition split into ordered blocks
1,21,231,312. The smallest image is at position at most three;
at position two the prefix is 21 or 312, and at position three it
must be 231. Strip that prefix and repeat. Both inversions of a
231 or 312 block already have rank gap sum three. Together they
span every internal space on both rails, so these spaces contain
no exceptional sites. In a 312 block write the top displacements
as (2,−1,−1) within the block. The last two twins have equal rung
type and must be long because two adjacent short rungs would form
a square. The first outlier is short. If the last twin's dimer
partner were three top sites backward, replace those three top
edges by the route through their two dimer middles. The old top
intermediates are the short outlier and the first long twin. Their
now-unused component includes at least one additional long middle
but contains NO spare: its only further neighbors off the two new
rails are the two middles of that first twin's dimer. Both return
to sites on the surviving rails. This contradicts the universal
two-site bound for a no-spare component in the new through system.
The last twin's partner must therefore be three positions forward,
on both rails (two long rungs cannot invert). Start at the short
outlier, run two edges on top to the last twin, three edges through
the two dimer middles to the bottom partner, then two bottom edges
back to the short outlier's bottom foot. Its unit rung gives a
physical C8. Reversing both rails interchanges 231 and 312. Neither
three-site block survives.

There are b blocks 21. Each uses exactly one exceptional site in
its two internal spaces (rank gap sum two, physical gap sum three);
in particular b≤E. Each has one short rung. Break singleton runs
at swaps and at any exceptional spaces. This gives at most
b+(E−b)+1 = E+1 nonempty runs. Within a gap-free singleton run
the rung order is identical on both rails and the positions are
consecutive. Both rails start in X, so the colors determine the
same parity of rung length throughout that run. Two short rungs
give C4 and three long rungs give C8 using the outer two.
Consequently N≤2b+2(E+1). There are 2N+E rail sites, at most
N−b normal long middles, and at most six other sites. Therefore

    2m = |B| ≤ 3N−b+E+6 ≤ 5b+7E+12 ≤ 108.

Finally, for 8≤m≤54 choose h=ceil(m/7) rows of the same nonzero
three-bit quotient label, as in `SyndromeTwoPoles.md`. Each pair
decodes to a nonempty even-sized ordinary two-pole with all edges
uniformly doubled in B. Fix one row in that class as reference;
pair supports are Hamming differences of masks on m−3 coordinates.
A coordinate contributes at most floor(h²/4) to the sum of pair
distances. Some pole thus has order at most

    floor((m−3) floor(h²/4) / binomial(h,2)).

Its EVEN part is at most 28 over this range. Such a pole is excluded
by the archived exhaustive connected cubic-interior two-pole search
through order 28 (`../physical_dichotomy/atom_replay/two_port_check.log`,
with source and replay in the same directory). For m≤7 the square-free
six-deficit bipartite enumeration in `check_six_deficit.py --six`
leaves only C6 or the three length-three arms; each closes via the
real mates as in `../terminal_spectra/SixPortPathAudit.md`. No rigid
case satisfies the hard hypotheses. The final finite exclusions use
the project's existing computational results. This is a length
variation theorem, without a bound on the difference or an exact
dyadic intersection.
