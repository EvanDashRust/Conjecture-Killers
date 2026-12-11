# What a linear gap would require at unbounded degree

Use the local hypotheses of the
[bounded-degree theorem](bounded_degree_gap.md), **dropping the
degree bound**. Allow \(o(m)\) exceptional exterior components,
and include in this count every component touching a path
endpoint for which the two attachment and apex conditions were
not assumed. Equivalently impose these conditions also at the
ends, except for \(o(m)\) components overall. Suppose a longest
terminal path of length \(m\) occupies a fixed positive fraction
of the order and has a gap \([m-\epsilon m,m)\) below it.

Divide it as before into \(K=\lceil4/\epsilon\rceil\) bins.
Then **linearly many exterior components meet at least three
bins**. Moreover for some fixed size bound linearly many of
them have order below this bound. The component count holds
on any sequence with \(m\to\infty\), with constants depending
on the fixed fractions. It applies without change to a longest
path in a least one-defect graph, or after deletion of boundedly
many edges. For vertex deletions we need \(o(m)\) affected sites,
as when deleting the bivalent vertex or a cubic vertex.
Path ends are included as possible feet, never stripped
automatically with all their incidences.

Here is a local consequence. If all but \(o(m)\)
components have at most two feet, the relative gap tends to
zero without a maximum-degree assumption. In fact the proof
permits two feet **per bin** in any two bins, allowing unbounded
incidence multiplicities.

## Assumption for contradiction

Pass to a subsequence with only \(o(m)\) components meeting
at least three bins and discard these and the exceptional
components. The [geometric facts](longest_gap.md#geometry-and-the-supply-of-dyadic-lengths)
show that they touch only \(o(m)\) sites, since even an exceptional
component has at most two feet per bin. Keep all chords.
Every surviving component or chord is a connection between
two bins and has a chosen passage of power-of-two length,
including one. In the apex comparison, if the two old neighbors
on the forced cycle had the same actual foot, replacing the
apex by that foot would already give a physical dyadic cycle.
Its **cost** will mean one for a chord or its
order plus one for a component. Any passage and any separation
of feet within a bin are bounded by this cost.

Total cost is at most \(Cm\) for a constant \(C\). Indeed
between two bins chords are weakly reversed, so after orientation
each next chord increases the sum of its coordinates by at least
one. There are boundedly many bin pairs. The component costs are
bounded by twice the graph order. All but \(o(m)\) path sites
are covered, since internal sites of degree at least three have
an extra incidence.

## Three rails when the closing contacts repeat

Here is the version of [the strip argument](longest_gap.md#three-paths-with-longer-arms)
used in this proof. Take linearly many ordered columns with
disjoint private connections from a central bin to two other
bins, using distinct connections even within a column. Assume
bounded cost, disjoint column intervals in order on the center,
strict contact order on the excursion rail and weak order on
the closing rail. Use one power-of-two passage for each arm.
By thinning take fixed lengths \(p,s\), with \(p\) for the excursion
rail. On that rail we require one of the following possibilities.

1. The arm is a chord, \(p=1\).
2. It offers another length at the same ends differing by a number
   not divisible by four.
3. It is the exceptional edge in [the equal-ear lemma](equal_ears.md).
   Its chosen length is two and it can instead reach the other
   outside contact three sites away with length three.

In case 3 space the outside contact intervals strictly apart,
retaining linearly many by bounded cost. Keep a common signed
displacement. In case 2 fix the alternate length as well.
No other arm may use the same supporting component.

Use the paired equal quadruples of the [unit proof](chord_gap.md#a-variant-of-the-three-rail-lemma)
with gain \(2p\). Put \(a=2p\). Before the three excursion columns
of each group and after its mark reserve \(a-1\) extra pairs of
columns, with a baseline excursion between the two contacts in
each pair. As in that proof use linearly many groups of bounded
span on all rails, and fixed quadruple, pairing successive chosen
groups. These additional baseline excursions are fixed when
making the quadruple switches. They are separate from one another
and from all other excursions.

In case 2 changing the first arm of a reserved excursion changes
its length by a fixed \(e\not\equiv0\pmod4\). In case 3 change
either the first or last arm of that excursion, giving \(1+3\)
or \(1-3\) in some order. Choose \(e=-2\). Thus
\(\gcd(a,e)\le2\) since \(p\) is a power of two. Take marks
whose accumulated baseline plus closing-rail coordinate agree
modulo \(a\). The unmodified cycle between any two marks has
residue \(2s\). An appropriate number between zero and \(a-1\)
of the reserved changes just after the first mark makes this
residue zero. Case 1 already has the correct residue. The
correction costs a bounded signed amount. These cycles are
simple even with coincident closing contacts, which are used
only for closure. The progression with step \(a\) still has at
least the rank difference in available steps. The differentiability
argument of the unit proof applies unchanged after normalization,
since the bounded correction vanishes and every sufficiently
large dyadic is divisible by \(a\). This is a contradiction.

## Local changes of target bin

Give each foot the opposite bin as label for each connection
there. We prove that for any fixed integer \(c\ge0\) only
\(o(m)\) sites can witness different labels within distance
\(c\) on their own bin, including at the same site. Suppose
instead linearly many centers have such a pair. Their two
connections may be taken of bounded cost, since each connection
has at most four feet and can be used within distance \(c\)
of only boundedly many centers. Fix those two target bins,
the source bin and the cost bound on a positive fraction.
Write \(\alpha m\) for a lower bound on the number of these
centers, \(\alpha>0\).

**Concentration.** For fixed radius \(T\) and cost cutoff \(L\),
at all but \(o(m)\) of these centers, in each outside bin all
feet of cost-at-most-\(L\) connections from the radius-\(T\)
window are at a single site, if present.

Otherwise there are linearly many centers and a common outside
bin with two distinct such sites per center. Greedily thin the
centers to a fixed sufficiently large spacing, still retaining
linearly many. Take the spacing large compared with \(T,c,L\)
and the bound on the label witnesses. Then every central foot
of a selected connection, including its alternate possible
socket, is separated from the corresponding sites of the next
window by more than twice the cost bound. By the reversal
formula the **entire sets** of outside contacts from successive
windows are in weak reverse order. Two distinct contacts per
set suffice. In fact omit every other window. Any two retained windows
then have a whole intervening set with two distinct sites, so
**any** choices from the retained sets are strictly ordered.
Choose also one of the original two label witnesses at each
center leading to a different bin, fixing that bin by thinning.
The contacts there are in weak reverse order by spacing.
This gives the forbidden three rails. The excursion arm has
the required alternative by the equal-ear lemma or is a chord.

**Cost in a window.** We can now choose intervals of lengths
\(n\to\infty\) inside the source bin on which all but \(o(n)\)
sites have connections to at most \(K\) fixed outside sites with
total cost \(O(n)\), and maximum cost bounded at each stage.
Here are the details to specify the order of choices. Fix \(L\),
take \(n=2T+1\) as large as needed depending on \(L,K\), then
take \(m\) sufficiently large for the preceding concentration
statement. Exclude centers within \(T\) of a bin end. At least
half the original centers can be kept with total cost at most
\(C_0 n\) for all connections incident in the window, for a
constant \(C_0\) independent of \(L,n\). Indeed each connection
is counted for at most \(4n\) centers. The original \(o(m)\)
uncovered sites hit only \(o(m)\) windows for fixed \(n\), so
avoid them too. Discard connections of cost greater than \(L\),
losing at most \(4C_0 n/L\) sites. Discard also those with
a foot in the source bin beyond the window, losing at most
\(2L\) further sites since paired feet are within their cost.
Take \(L\to\infty\) and, for example, \(n\) of order \(L^6\)
at each stage. All remaining connections go from one or two
sites in this interval to exactly one of the fixed outside
sites. Multiple incidences at a foot are allowed.

## A capacity bound for a fixed number of outside sites

Select one power-of-two arm per surviving connection, from
position \(i\) to an outside site, of length \(p\le L\).
The arm interiors are pairwise disjoint and miss all path
sites. Denote by \(D\) the least dyadic strictly above \(2L\).
Place the two integers
\[
                             i+p,\qquad i-p+D .
\]
Every equality between placements of two different arms yields
a path of dyadic length between their outside sites, or a simple
cycle if these sites agree. Indeed equal placements of the same
kind at distinct positions give length \(2\max(p,p')\), using
the unit interval between them. Cross equalities give length
\(D\) by the strict choice of \(D\). At equal positions with
equal lengths the two arms alone give length \(2p\), allowing
two between distinct outside sites. Two chords with the same
ends do not exist. A single arm's placements differ.

For a fixed pair of different outside sites and a fixed length,
two such coincidences on disjoint position intervals are impossible.
Their arms are then distinct, and the two paths would form a
simple cycle of twice that length. All such intervals have length
at most \(D\) and pairwise intersect, so all lie within a span
of \(2D\). At any site there are at most \(KL\) arms, since
equal lengths to the same outside site are impossible there.
Hence deleting \(O_K(L^3)\) arms suffices to remove **all**
coincidences, summing over the at most \(D\) possible lengths.
The placements are in an interval of at most \(n+D\) integers.
Thus there were at most \(n/2+o(n)\) connections in the window.

They must cover \(n-o(n)\) sites. Hence all but \(o(n)\)
connections have two different source sites, and deleting those
touching a repeated source site loses only \(o(n)\) more, since
the total multiplicity over one is \(o(n)\). The remaining
source pairs are disjoint as sets of endpoints. Their intervals
are nested or disjoint, since strict interlacing of two
equal-length replacements would lengthen the longest path.
Each span has length at least three and total span is at most
\(C_0 n\). Every inclusion-minimal interval has two or more
interior sites unmatched in this family. Thus there are only
\(o(n)\) minimal intervals. For fixed \(B\) at most \(B\)
nested intervals of length at most \(B\) can contain any
one such interval. This accounts for all short intervals, since
each contains a minimal one. The number longer than \(B\) is
at most \(C_0 n/B\). Letting \(B\) increase contradicts the
required \(n/2-o(n)\) intervals. This proves local agreement.

## Finishing without a degree bound

Apply the four-foot exclusion and the counting argument of
[the bounded-degree proof](bounded_degree_gap.md). The following
details replace the uses of bounded degree there.

* At any fixed size bound, only boundedly many connections having
  a **pair** of feet in a bin can have that pair start at a given
  site. There are boundedly many options for its other end. For
  the same pair on two components, any two targets in the same
  other bin are within twice the cost bound by the increasing-pair
  formula, using the earlier source foot for the earlier target.
  This bounds the number of possible chosen power-of-two passages
  by their endpoints and length, as two with identical data would
  give a dyadic. If there is just one component the bound is
  immediate. Thus the four-foot exclusion at the site one step
  after the first foot still removes all but \(o(m)\) such
  components. The same reasoning shows that only \(o(m)\)
  three-foot spans fail goodness. For these conclusions take
  fixed cost bounds, then let them tend to infinity, using
  \(\sum\text{cost}\le Cm\).
* The weak ordering and placement estimate \(2R\le m+o(m)\)
  use no degree bound once local agreement is proved.
* If linearly many three-foot spans exist, choose linearly many
  good ones of some fixed bounded cost. By the first bullet we
  can thin them to linearly many pairwise disjoint spans in the
  source bins. Inside each minimize the good span with the same
  singleton foot. Its interior supplies at least two two-foot
  connections at that foot by the earlier proof. To count distinct
  incidences when the singleton foot is repeated, fix the ordered
  source and target bins by thinning first. The disjoint interiors
  give distinct incidences at their charged sites. At each site
  with \(d>0\) charges the excess over one is at least \(d\)
  if any charge is good. If \(j\ge1\) of the disjoint witnesses
  charge it, the excess is at least \(d+2j-1\ge d+j\).
  The sites with bad charges only lose \(o(m)\) in total.
  This again contradicts \(2R\le m+o(m)\).
* Finally the total excess over one is \(o(m)\), so even with
  unbounded degree, at most twice that number of incidences
  belong to sites with excess. Deleting them and the three-foot
  connections leaves the full strips used in the repeated
  halving contradiction.

This proves the claimed linear supply of components meeting at
least three bins. The bounded-order conclusion follows by the
total order bound. No assertion here eliminates these components
when many of them use the same high-degree feet.
