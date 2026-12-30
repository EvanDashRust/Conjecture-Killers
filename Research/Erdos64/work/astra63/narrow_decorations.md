# A linear supply of long internal cycles whenever bare through prices have small spread

30 December 2026 UTC. Written result using the finite
[rail split](folded_spread.md), [shortening in one residue class](residue_prefix.md)
and [nested gain calculation](exact_decorations.md). Here all
private decorations, including an unlimited number with **both**
unit leads, are allowed. Neither a bound on the number of power
exponents nor a normalized mesh of the decoration prices is required.

## 1. The statement

Let F be a finite simple connected graph consisting of the edges
and vertices of simple paths between two specified distinct terminals.
Let b be the largest and \(b-h\) the smallest length of such a
path. All bare edges have length one. Mark at most k exceptional
interior sites. At each unmarked interior bivalent retain one
private decoration to a common exterior vertex z. This is either
a direct unit edge, or a connected finite graph with the base
and z as terminals of positive degree and all other vertices of
degree at least three. Its only meeting with F is its base.
The decorations are disjoint off z. Require the union simple,
dyadic-free, and of order strictly below the
[one-defect minimum](terminal_comparison.md).

There are absolute constants \(c>0\) and \(b_0\) such that if
\[
                 b>b_0,\qquad h+k\le cb ,
\]
then at least \(cb\) different decorations contain a cycle of
length at least \(cb/\log(2b)\) missing both their terminals.
In particular those cycles are mutually vertex-disjoint and off F
and z. Independently at least \(cb\) different decorations have
true terminal maximum at least \(cb\). They need not be the very
same decorations.

For example, if every decorating interior has circumference below
G with \(G\ge2\), then
\[
                       b=O(1+h+k+G\log(2G)).
\]
If all decorating maxima are at most M, then
\(b=O(1+h+k+M)\). This includes the spread-zero case and allows
the exceptional k sites to be placed adversarially. The constants
are unevaluated. The statement does not exclude a long path whose
private two-lead restorations are all very large.

## 2. A path with near-total service

Suppose a claim fails. Use a sequence with \(b\to\infty\),
\(h+k=o(b)\), and with only \(o(b)\) decorations meeting the
failed size test at every fixed positive multiple of the indicated
scale. This follows by taking the proposed constant to zero and
\(b_0\) to infinity.

Decompose the through graph into its terminal block chain,
including bridges. The construction below produces one actual
terminal path P with length \(t\in[b-h,b]\). We use the
[fair choice and its budget](folded_spread.md#2-the-decomposition-and-what-it-costs)
only at blocks of **positive** weight. At zero weight we split
even small exact blocks.

A nonbridge block U has terminal maximum \(b_U\), spread \(h_U\)
and \(k_U\) current internal marks, including inherited losses of
bare incidence. Give it weight \(w_U=12h_U+k_U\).

* When \(w_U>0\) and \(b_U\le100w_U\), stop there and use an
  actual terminal passage of the block. Count every site of that
  passage as potentially unserved.
* At other positive-weight blocks, take the two jointly longest
  internally disjoint terminal rails of
  [the spread split](rail_spread.md#induction-on-order), and the
  two through sides V,W, with internal rung contacts marked.
  Take a fair side and recurse through its whole block chain,
  always retaining the bridges. Write
  \(T_U=2b_U-b_V-b_W\). Then
  \[
    h_V+h_W\le2h_U-T_U,\qquad k_V+k_W\le k_U+6T_U .
  \]
  Here the hypotheses on decorations are unnecessary. Only
  the bare geometry and maximum of the two rails are used.
  Call a split paid if \(k_U+T_U>0\), and free otherwise.
* When \(w_U=0\), the block is exact with no missing interior
  star. Its top node is parallel with two alternatives each
  having just one incidence at either pole, by the
  [exact decomposition](large_gcd_service.md#through-expansions-and-their-pole-incidences).
  Indeed a rigid node cannot be exact, and the initial block
  is nonbridge, hence not a series. Each alternative has length
  \(b_U\ge3\), since two unit links or two length-two paths
  would violate simplicity or square exclusion. Split into those
  two sides and use a fair choice as before. This is a free split
  and both sides have weight zero.

The expected sum of the weights of the next nonbridge blocks at
a split, plus the marks at intermediate joints of the chosen chain,
is at most \(w_U-k_U/2-3T_U\), by the displayed inequalities.
Marks at either external terminal of U are not counted a second
time. At the initial block chain the total weight and intermediate
marks are at most \(12h+k\). Thus the expected sum of all stopped
weights, all internal marked chain joints removed from the recursion,
and all paid charges \(k_U/2+3T_U\) is at most \(12h+k\).
Every paid split costs at least \(1/2\). The construction is finite.
Choose a realization in which that sum is \(o(b)\). The stopped
passages and both poles per paid split then account for \(o(b)\)
sites in total.

At **every** free split both sides have maximum \(b_U\), no rungs,
and all internal stars in the original bare graph. Each side has
just one incidence at each pole, and at least two internal bare
bivalents. At zero weight this last count follows for a path by
its length and for a nonpath by the
[fixed two-spare test](fixed_two_spare_step.md) in a nonbridge
block. For a positive free split use the
[undecorated auxiliary inequality](folded_spread.md#3-a-free-split-and-its-leads).
Counting the actual bivalents of one side by j, that inequality
gives \(b_U\le8(12h_U+j)+1\), whereas
\(b_U>1200h_U\) and \(h_U\ge1\). Hence each side has at least
two bivalents. Restoring these decorations makes z full and
leaves only the two poles possibly deficient. A bare pole of
degree at least three would contradict the one-defect test.
Both poles consequently have degree two in U. The two sides
each need a distinct incidence there. This argument uses no
three-neighbor or one-lead hypothesis.

At a free split, the **unused** side supplies a power spoke to z
at either pole, missing the other pole. The terminal edges in the
side are single incidences, and at least two bivalents inside
have their private decorations. Delete its far leaf pole and
identify the near pole with z, in that side and the decorations.
A common neighbor gives two directly. Otherwise the merger has
degree at least three, and only the former neighbor of the removed
leaf may be a bivalent. A forced dyadic opens to a power path by
[the unused-side comparison](large_gcd_service.md#assigning-the-arms).
It consists of a bare prefix followed by one actual last decoration.
In particular the route does not enter a decoration and leave
through the same joint.

Every interior site of P outside the \(o(b)\) exceptions just
paid for can now be served. Use its own power decoration at a
bare bivalent, or a free split's spare offer at a pole. A power
in an individual decoration follows from the direct edge,
a common neighbor, or identifying its ends and applying the
one-defect test, as in [power service](large_gcd_service.md).
To check coverage, follow that site through the descent until it
is in a stop, a paid pole, a free pole, or a chain joint between
two bridges. A joint incident to a nonbridge child is a pole
of that child. A joint between two bridges, unless marked, has
its full bare star and is bivalent. The unused sides in distinct
free splits have disjoint interiors, even when one split is
nested in another since each deeper split is in the chosen side.
They miss P apart from their two poles. Thus all selected arms
are private off z apart from a possible matching of pairs using
the same unused side from opposite ends.

## 3. Shortening high spokes

The [two-image count](exact_decorations.md#3-large-spokes-and-their-actual-last-parts)
applies to the powers served on P with only \(o(t)\) missing
positions. Briefly, for powers \(a\le t/100\) write both
\(i+a,i-a+C\) at i for a dyadic \(4t/100<C\le8t/100\).
Distinct served positions can collide only in a matched pair,
and each pair can lose at most one image since the two images
sum to \(2i+C\). Thus at most \(2(t+C)/3\) positions have such
low powers. Retain \(\Omega(t)\) stations with power \(Q>t/100\),
using at most one per matched pair.

For a station served from a free split U set \(D=b_U\), and
for a direct use of the station's own decoration put \(D=0\).
Let p be the true terminal maximum of the **last decoration**
used on its spoke, without the approach inside the unused side.
As in [the exact proof](exact_decorations.md#3-large-spokes-and-their-actual-last-parts),
after \(o(t)\) deletions one has uniformly
\[
                              p\le C_1D+o(t).                   \tag{1}
\]
For the claim about maxima this follows just from our failure
assumption. For the cycle claim, at any fixed \(\epsilon>0\)
and \(p\ge\epsilon t\) use
[terminal omission](terminal_omission.md). Outside \(o(t)\)
decorations containing a cycle of length at least
\(\epsilon't/\log(2t)\), an actual interval has signed cost
at most \(-c_0p\) for fixed \(c_0>0\), choosing \(\epsilon'\)
small depending on \(\epsilon\). A fresh approach to the same
base can be taken at cost at most D by using a through path of
the unused side containing that base. Distinct selected stations
retain privacy. If \(D\le c_0p/2\), two such arms within
\(c_0\epsilon t/2\) along P would contradict dyadic avoidance
by summing their actual intervals and the intervening segment.
Only \(O_\epsilon(1)\) such stations remain. Diagonalizing as
\(\epsilon\) decreases gives (1).

The original prefix is at most \(4D^2\) by
[the block-chain bound](residue_prefix.md#a-through-network).
Thus \(Q>t/100\) implies \(D\ge c_2\sqrt t\), in particular
a free split rather than a direct use. At any fixed modulus H
the [same result](residue_prefix.md#a-through-network) preserves
the original terminal approach, shortens the prefix within its
unused side without touching the far pole, and gives an arm of
actual price at most
\[
                         (4H+C_1)D+o(t)                        \tag{2}
\]
congruent to Q modulo H. This argument uses no simultaneous
traversal of the two sides of any split.

## 4. A dense chain, with true lengths and maxima distinguished

Each selected station is on an interval \([x_i,y_i]\) of P,
temporarily taking \(x_i<y_i\) in the direction of P whether
its assigned station is at the left or right end. Write
\(l_i=y_i-x_i\), let \(b_i\) be the terminal maximum of the
corresponding free split, and put \(r_i=b_i-l_i\). The interval
has length at least \(b_i-h_i\ge .99 b_i\) by the split rule.
The intervals are laminar on edges. Nested endpoints are strictly
interior since a chosen side at a free split starts and ends by
compulsory edges outside every further nonbridge block there.
When j descends from i we have
\[
             b_i-b_j\ge l_i-l_j,\qquad r_i\ge r_j.             \tag{3}
\]
Indeed replace the part at j by its maximum. More generally for
an antichain of selected descendants their maxima sum to at
most \(b_i\), since they occupy disjoint blocks of the selected
recursive choices and all their through substitutions can be
made together. The same bound b holds at the root.

The selection in [the exact calculation](exact_decorations.md#4-locating-a-dense-nested-list)
works with the **maxima** as sizes. In detail, if a positive
fraction of t selected maxima exceed \(\eta t\) for some fixed
\(\eta>0\), on a subsequence, a bounded grid of interior points
meets all their intervals. One point yields a linear nested list.
Otherwise retain \(\Omega(t)\) selected maxima uniformly \(o(t)\).
All still cost \(\Omega(\sqrt t)\). Their inclusion forest has
\(O(\sqrt t)\) leaves, hence is partitioned into \(O(\sqrt t)\)
chains by retaining links from a parent to its only child.
The total of the decreases of maxima on these chains is at most
b by (3) and the simultaneous budget at each branching node.
Some chain thus has size at least \(c_3\sqrt t\) and variation
of maxima at most a constant times that size. Indeed short
chains of a sufficiently small constant times \(\sqrt t\)
account for fewer than a quarter of the selected stations,
and the chains with very large variation per station for
fewer than another quarter.

Retain the outer half of the selected chain in the latter case.
Its maxima are comparable since the last retained one is at
least the former number of stations minus two by (3), and
the full variation was bounded by a constant times that number.
Thin either list by at most a factor two, and if necessary
reflect P, to use stations assigned at their left ends only.
We have a nested list of w intervals, with
\[
     w\ge c_4\sqrt t,\qquad w^2/D\to\infty,\qquad
     c_5D\le b_i\le D=O(t),\qquad
     b_{\rm first}-b_{\rm last}\le C_2 w .                    \tag{4}
\]
Here D now denotes the list scale. In the first case take D=b,
in the second the outer maximum \(o(t)\). Constants in this
subsequence calculation need only be fixed and positive.

## 5. Actual gains and closing a power

Take the left and right portions of P between the extremes of
the station endpoints in (4), as two disjoint rails. For a pair
of records \(i<j\), in order from outside inward, one alternative
to going directly from \(x_i\) to \(x_j\) is to cross through
the unused side at i at its maximum \(b_i\), then follow P
backwards from \(y_i\) to \(y_j\), and cross back through the
unused side at j at its maximum \(b_j\). The gain is
\[
                  g_{ij}=2(y_i-x_j)+r_i+r_j .                 \tag{5}
\]
It is an actual simple path. The unused sides meet P just at
their respective poles. Choices on successive disjoint pairs
are independent since the right-rail portions also are disjoint.
By (3) and the strict endpoint order, the gains strictly
decrease over the pairs. They are bounded above by \(3D\)
and below by \(c_5D\). Within any sublist of records their
total range is at most twice the decrease of b across that
sublist, using
\[
     (y_i-y_j)+(x_j-x_i)+(r_i-r_j)=b_i-b_j .
\]

We give the period bookkeeping to specify the role of (2).
Divide the list into J consecutive blocks of almost equal size,
with J a large fixed integer to be chosen. At least three
quarters have decrease of b at most \(4C_2 w/J\). On pairing
successive indices within any such block we get
\(n\sim w/(2J)\) gains, with range at most \(32(C_2+1)n\).
Thus the upper bound \(h_0\) on the step in the
[integer gain lemma](exact_decorations.md#5-a-bounded-step-for-the-long-gains)
can be fixed independently of J. Put
\(H=\operatorname{lcm}(1,\ldots,h_0)\), then choose
\(J>16(H^2+1)\) fixed.

Select one candidate from every other one of the good blocks
in order, so two of them always have a whole good block
strictly between. Two candidates i,j in increasing order have
the same \(x_i\bmod H\) and the same original power \(Q_i\bmod H\).
Use their shortened end arms (2) to z. These two arms and
the segment from \(x_i\) to \(x_j\) give a simple cycle with
baseline a of residue \(2Q_i\bmod H\). Use just the gains from
a good intermediate block. Then
\[
     a=O_H(D+w)+o(t)=o(nD),\qquad n^2/D\longrightarrow\infty ,
\]
by (4) and \(D=\Omega(\sqrt t)\).

The integer gain lemma supplies every multiple of some
\(s\le h_0\) from \(u=o(nD)\) to \(v=\Omega(nD)\). Thus all
prices in \([a+u,a+v]\) with residue \(2Q_i\bmod s\) are
available on simple cycles. Since \(s\mid H\) and
\(Q_i>t/100\) is a power, its double has zero residue on the
two-part of s for large t. On the odd part, powers in its
class have bounded successive ratios by periodicity. The
bound is uniform for \(s\le h_0\). As the interval has
unbounded ratio, it contains a power of two in the required
class, a contradiction. This proves both claims.

The number of unmarked sites used on any path and the prices of
its omitted-side arms were controlled separately. A large price
of an arbitrary bare prefix was not attributed to the last
decoration. This is a written argument using earlier comparison
estimates, without formal verification.
