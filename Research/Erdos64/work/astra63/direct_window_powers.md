# Direct final slots in a congruent window with two damaged ends

30 December 2026 UTC. This is a finite window lemma and an application
to [the width-window alternative](width_exact_windows.md). A power
arm ending in an actual slot is used even when other power arms reach
the same folded vertex through arbitrarily large hanging pieces. No
upper bound on those other arms is assumed.

## 1. A clean piece

Use a bare through graph, a single edge or 2-connected on inserting
its terminal edge. Its simple through lengths agree modulo an integer
\(g>2\). Write \(q=2^{\nu_2(g)}\). At each internal bare bivalent
use one private restoration to a common z. They are disjoint except
at z, simple and jointly free of dyadic cycles including the bare
piece, with the smaller-order tests of
[short strands](unbounded_group_strands.md) and
[one lead in exact pieces](exact_one_lead.md) available. As in those
notes write D for a direct edge, W for a nonunit restoration realizable
with at most one lead, T for a remaining two-lead restoration. Use
[order-preserving redistribution](two_lead_spread.md#which-arms-require-the-charge)
if necessary. In the application each D or T ends with a single
logical slot from its bare base to a label. W need not have this
property. Call a piece clean when all required interior restorations
are present. Pole incidences need not be restored.

An **offer** means all of the following together.

* Take one genuine through passage. From some position on it, possibly
  a pole, a path leads to z missing that passage after its start.
* It consists of a bare prefix inside the piece, then the restoration
  at one of its interior bare bivalents, of type D or T.
* Its total price c is a power of two and \(q\mid2c\).

An offer *inside an expansion* in the rooted
[series, parallel and rigid decomposition](clean_strands.md#decomposition-and-clean-pieces)
extends through its ancestors. Take the alternative containing it,
complete series passages and use skeleton passages through the selected
links. At a pole the offer avoids the opposite pole. The same extension
works into a possibly damaged ancestor. Congruence passes downward.

**Clean lemma.** A clean piece without an offer is exact. If \(q\le8\)
it is a path of length at most three.

Indeed for \(q\le8\) a T already supplies an offer, on a passage
through its base. Identifying the two terminals gives a power in its
menu by the one-defect comparison, and every price is at least three
because of the two exterior leads. The power is at least four. In its
absence the [D,W strand theorem](unbounded_group_strands.md#a-finite-congruent-piece-is-a-short-path)
applies.

Suppose \(q\ge16\). Here are the details of a cyclic placement count.
In an exact expansion of length \(l\ge5\) there is no W anywhere
in its interior by [the exact exclusion](exact_one_lead.md).
Choose a passage and use the [exact service construction](large_gcd_service.md#assigning-the-arms)
at every internal position. These power arms use only D and T as
last restorations. They have price at most \(q/4\), since a larger
power would give an offer. They are private with possible conflicts
only between poles using the same unused parallel alternative.
Use none at the outer poles of this expansion.

Suppose the selected passage lies on a cycle of b bare steps,
\(b\ge q\), using no other part of this expansion, and every
conflicting pair is at separation less than \(q/2\) along the
passage. Number the cycle modulo b. Use both placements
\[
                          i+c_i,\qquad i-c_i+q
\]
at each of the internal positions. They are distinct since
\(0<q-2c_i<b\). Coincidences between private stations are
impossible. A same-sign collision at distinct sites gives a genuine
arc of length the positive difference of two powers, closing to
twice the larger power. An opposite-sign collision gives an arc of
length \(q-c_i-c_j\), strictly between zero and b, closing to q.
These cannot be spurious two-cycles since a positive difference
of two powers requires the larger power to be at least two.
Within a conflicting pair at least three placements remain,
since equality of its two unordered sets would imply
\(2i\equiv2j\bmod b\) by adding the placements. Its separation
is positive and less than \(b/2\). Thus the expansion contributes
at least \(3(l-1)/2\) positions, an excess above its length of
at least
\[
                              (l-3)/2.                         \tag{1}
\]
These excesses can be added on cycles of distinct links, with
loss l if we ignore a link of length l.

Every exact parallel decision in a clean piece has common length
strictly below \(q/2\). Otherwise take a deepest violation. Each
alternative has length \(l\ge q/2\) and is exact. Use its own
interior service, so the conflict spans are from strictly deeper
parallel decisions. Their lengths are below \(q/2\). Cycling two
alternatives contradicts (1). This proves the required conflict
bound in all exact links. For lengths below five the worst possible
loss is **two**. Ignore lengths one and two. At length three or
four, an exact link is a literal path unless it has a parallel
decision of length three. This follows from simplicity, square
and octagon exclusion and the absence of a rigid node in an
exact expansion. For a path of length three at most one interior
site is W, by [the neighboring W test](unbounded_group_strands.md#three-elementary-rules).
At length four a W can occur only in the middle, by the
[mandatory-position test](exact_one_lead.md#2-a-mandatory-station).
Use every other interior bivalent's D or T power. In a parallel
decision of length three each alternative is a literal three-edge
path and has no W by the [six-cycle exclusion](exact_one_lead.md#3-local-restrictions-on-the-six-cycle).
The two internal powers on one suffice even at total length four.
This verifies the stated short loss.

If some occurrence varies, take a deepest varying one. Its children
are exact and it is not series. In parallel the longer of two
unequal lengths is at least \(q+1\). Its excess (1) beats even a
loss of two on the other link. At a rigid occurrence take the
[first band cycle](armed_slots.md#no-rigid-node), using two different
neighbors of the first pole and a simple path between them within
the connected band. Each internal link has length divisible by
\(q/2\) by the [interior-link lemma](interior_weights.md), and
contributes excess at least \(5/2\). With two or more such links
the cycle has length at least q and positive excess. With one of
length at least q the same holds. With just one of length \(q/2\)
the entry lengths differ by \(q/2\) modulo q. Compare the direct
prefix with entering via the other neighbor and using this link,
then completing past the common site in the skeleton with the
first pole and the other neighbor deleted. Thus an entry has
length at least \(q/2+1\), again giving both required inequalities.
All these contradictions use a real cycle with no marker.
This proves the clean lemma.


## 2. Two damaged ends

Let P be a chosen passage in the bare through graph, still with
all passage lengths congruent modulo g. Now allow missing
restorations within the first and last \(d+2\) sites of P, for
integer \(d\ge1\), and nowhere else. Assume every proper P return
has span less than d. Here the open return misses P and uses no
P edges. It suffices to require this in the bare through graph.
The same meaning of offer applies, using only present restorations.

**Damaged lemma.** In the absence of an offer, cutting out
\(O((1+d)^2)\) steps at the two ends of P leaves a clean exact
series through piece along the remaining middle, possibly empty.
The cuts may be at block joints. In particular the used exact
pieces retain their entire interior bare stars.

Mark the first and last \(d+2\) sites. In the terminal block chain,
blocks without interior marks are clean and exact by §1. It suffices
to show that every nonbridge block with interior marks has P length
\(O((1+d)^2)\). Any such block touches an end strip. All such
blocks except possibly the last one reached from either end lie
in the strips. Cut also at marked joints. The middle series then
has every needed restoration and all lengths fixed.

For that block, use its rooted decomposition at the two transit
sites. A top parallel decision gives a bypass across the full
selected passage, so the length is below d. Otherwise the root is
rigid. On each selected link in the opened skeleton the traversed
length is also below d. In fact the link has a bypass in the
skeleton missing the marker, since the capped skeleton is
3-edge-connected. This gives a path between its ends avoiding
the selected open expansion. Consecutive hits of P on the two
different sides of this expansion give a proper P return spanning
it. The same reasoning applies to a unit link, where the bypass
does not use the link itself.

Call an expanded link dirty if its open interior contains a mark.
There are \(k\le 2d+4\) of them and all are traversed, since
marks lie on P. Every other link is clean, and hence exact.
We bound the number of traversed skeleton links by \(O(k+d+1)\).
Use the ordered [bands](clean_strands.md#decomposition-and-clean-pieces).
Each band has connected interior with at least two vertices. A
seam between bands has two links with distinct ends on each
side. The end bands may have many links to a real outer pole.
Call a band affected if incident to or containing a dirty link.
At most \(2k\) bands are affected.

### High two-part

Suppose \(q\ge16\). The graph of clean internal links in each
band is a forest. A cycle in it would have all links of length
at least \(q/2\) and positive excess by (1). In any tree of
that forest a real pole has at most two neighbors by clean links.
Otherwise two of them are at distance at least two links in the
tree, and the resulting real cycle has excess at least
\(2(5/2)-4>0\). If the forest in one band has n vertices and j
components, there are \(n-j\) forest edges. The other incidences
in the band number at most \(4j+4+2k'\), allowing both real
poles, the two neighboring seams and all \(k'\) dirty links in
or incident to the band. Since each vertex has skeleton degree
at least three, \(n=O(j+k'+1)\). Also \(j\le1+k'\) by
connectivity. Finally, two consecutive unaffected bands would
give a real cycle along their two seam links and one clean
internal path in each between the seam ends. The two internal
paths give the same strict excess above the possible total seam
loss. Thus there are \(O(k+1)\) bands and \(O(k+1)\) skeleton
vertices.

### Low two-part

Suppose \(q\le8\). Every clean link is a path of length at most
three with internal D or W by §1. A clean link internal to a
band has \(g\mid 2l\), so is possible only for \(g=3,4,6\).
Outside these three possibilities the connected band interiors
use only dirty links and have \(O(k)\) vertices altogether.

For the three remaining moduli there is no D on a clean link
anywhere in this skeleton. Such a bivalent would be adjacent to
a link endpoint. There is a skeleton passage visiting that
endpoint while avoiding the link, since deleting the link in the
capped skeleton preserves 2-connectivity and one can cycle the
marker through that vertex. The one omitted step followed by D
gives price two, an offer since \(q\mid4\). Consequently the
length-three link is excluded by the neighboring W rule.
Only \(g=4\) now permits clean internal links. In this case they
have length two, and at most two such links can meet at any
vertex by the [three-neighbor test](unbounded_group_strands.md#three-elementary-rules).

Consider an unaffected middle band, with four exterior incidences.
Its internal graph is a path or a cycle. A path on n vertices
requires at least \(n+2\) exterior incidences so has just two
vertices. A cycle needs at least n such incidences. A four-cycle
expands to an octagon. In a triangle take a left seam end and
a distinct right seam end, with fixed approaches through the
two disjoint exterior shores. The two triangle routes differ by
two, contradicting congruence. Thus the unaffected middle band
has one two-edge rung. Between two successive such bands the
two seam links have equal lengths. Indeed traversing the other
link and both rungs gives the same entry and exit, with the same
outside continuations and the same price modulo four. Each link
has length one or two. Length two makes an octagon. Three such
bands with unit seams give an octagon on the outer rungs and the
four seam links. There are therefore \(O(k+1)\) bands.

It suffices here to count skeleton sites visited by P. Every
such site in a band must touch a seam, a dirty link or a real
terminal link, by the degree-three requirement and the bound of
two clean internal links. The first two possibilities account
for \(O(k+1)\) sites. A visited neighbor of a real terminal
lies within d positions of that terminal on P. For the
traversed link this was already shown. An untraversed link to
that same neighbor provides a proper P return directly. This
accounts for only \(O(d)\) further sites, without bounding
either real terminal degree.

In each case the selected route uses \(O(k+d+1)\) links, each
of length below d. This proves the damaged lemma. In particular,
it does not treat an unmarked vertex in the middle as exceptional
just because it can reach a damaged end by a long path.


## 3. Application to the width windows

Take precisely the setting of
[width exact windows §1](width_exact_windows.md#1-setting-and-conclusion).
Write \(L=\lceil\log_2(2m)\rceil\). For any fixed \(\beta<1\) with
\(0<\beta\) and any fixed \(\delta>0\), the **far-return alternative**
there holds for every integer \(1\le d\le L^\beta\), allowing the
same initial deletion. In particular we get \(m^{1-\delta}\)
disjoint proper Q returns of logical span at least d with at least
one tip on X. As in that result this does not assert simultaneous
substitution of all those returns.

Suppose otherwise. Use the cut and disjoint windows there at
\(a=1,\ J=\lceil L^5\rceil\). Up to \(o(m)\) lost rail positions
they are successful, their through graphs are bare, all their proper
returns have span less than d and they have just the two end strips
of possible missing restorations allowed in §2 here. All choices
of through passages extend on one actual terminal route, including
the reserved nonbare slot outside X. Apart from \(o(m/J)\) windows
each window is exact or has true difference gcd \(g>2\), by
[the small-gcd width calculation](width_exact_windows.md#4-a-genuine-modulus-if-the-cut-is-present).
For a variable window \(g\le d-2\), by the single shorter return
there. The same latter argument only needs the proper-return span
bound and the maximality of its original bare rail length.

In a retained window choose one whole restoration for each unmarked
internal bare bivalent as in [the clean window test](width_exact_windows.md#3-exact-windows-cannot-account-for-almost-all-sites).
A D or T in this choice is always a **single real slot to H**.
Indeed a hanging component with any logical interior vertex must
have at least two distinct real H neighbors by 3-connectivity,
since its only other exit is its joint. It therefore has two
incidences at the merged apex and has at most one lead after
redistribution, hence is W. An open component with no logical
interior vertex can only be one open slot. All finite tests use
the successful fold, with ample order slack for the bounded fresh
comparisons from omission of the other windows.

A window is called selected for testing if it is variable and has
an offer as in §1, using its **own** difference gcd. We claim there
are at least \(\Omega(m/J)\) such windows. Otherwise pass to a
subsequence with \(o(m/J)\) of them. For every other variable
window apply §2, leaving an exact clean middle at cost \(O(d^2)\)
rail positions per window. For an exact window we may also get its
exact clean middle directly by the same block argument. A nonbridge
block with exact lengths has two internally disjoint passages.
The top split is parallel since a rigid node cannot be exact.
Thus every such block spans less than d. Only the end strips
and their meeting blocks need be removed.

Now use [width exact windows §3](width_exact_windows.md#3-exact-windows-cannot-account-for-almost-all-sites)
on those exact clean middles. To recall the accounting, each middle
of length at least five excludes W at every internal bivalent,
including on unchosen branches. Exact service supplies power
stations at every internal position, using only D or T with an
initial bare prefix of at most \(4J^2\). The alternative choices
at exact parallel splits ensure that the negative images are
distinct in every possible conflict pair by
[paired-cap service](paired_cap_service.md#3-descending-blocks-with-only-one-full-sign).
These choices leave all through lengths unchanged. The discarded
\(O(1+d^2)\) positions per window are \(o(m)\) in total. Thus this
is the very same summed-cap contradiction there, with the same
bounds on X, the real labels H, prefixes, and the number of
possible conflicts per station. This proves the claim.

## 4. Power stations and step packets

Take one common true gcd g on at least \(\Omega(m/(Jd))\)
selected windows. Keep at most every other J-window by taking
the larger parity of indices in the original grid. Group the
retained list in order, using one window to carry its offer,
the next \(2J\) as a packet, then repeating. The last incomplete
group may be discarded. There are \(m/L^{O(1)}\) stations.

Each packet has genuine through sums differing by exactly g.
For completeness, subtract each minimum, divide by g and sort the
\(2J\) resulting sets by increasing diameter. They all contain
zero, generate the integers and have positive diameter at most J.
The first J sum to at least \(J+1\) values and cover all residues
modulo each \(1\le r\le J\), since adding each set strictly
enlarges any nonempty proper residue subset. Each later set of
diameter r adds at least r further values using the largest old
element in each residue class and translating by r. Thus the sum
has cardinality at least \(J+1\) plus at least half the total
diameter, giving consecutive integers. Every set was used once.

Choose the cheaper packet traversals and the actual traversals
carrying the offers. Leave all remaining windows and outside
steps at their original choices. This is a single new genuine
terminal route. Its section in place of X has physical site
count \(n=\Theta(m)\), since the unaltered windows leave a fixed
fraction in place and all changed prices are at most J. Every
station has a true power c, a specified label y and an open
path missing this rail and all other supports off H. Only the
actual target can lie on the rail. The final slot is D or T after
a bare prefix of length at most \(4J^2\), by [the prefix bound](residue_prefix.md#a-through-network).
Indeed prepend the selected passage from its first terminal to
the station, reversing orientation if the station is the last
terminal. This is a simple prefix avoiding the opposite terminal.
The bound applies to the actual path without changing its price.
If two stations occur at positions \(F_i<F_j\) on this physical
rail, at least \(j-i\) complete packets intervene when numbered
in station order. They still do after thinning to a subsequence.
With fixed actual powers at the ends, the increments
\(g[0,j-i]\) are genuine simultaneous choices on precisely that
span. A packet includes only through traversals in its windows.


## 5. Pricing a sparse list

Here the number of stations may be smaller than n by any fixed
polylogarithmic factor. We check the quantitative loss needed in
[the summed-cap calculation](rigid_width_exit.md#4-the-weighted-cap-on-all-other-incidences)
since an unspecified \(o(n)\) station loss would not suffice.
Choose a fixed sufficiently small \(\alpha>0\) so the nonbare
slot threshold T of the rigid exit, w and \(|H|+1\) are at most
\(n^{1-64\alpha}\) for large n. Here T denotes the threshold
only. Omit the stations using an exceptional slot of price at
least T. There are at most two. Every remaining c is
\(O(T+J^2)\), hence at most \(O(\log n)\) different powers occur.

Take disjoint consecutive sections of order
\(N'=\lfloor n^{1-\alpha}\rfloor\) on this new X, trimming to
logical endpoints. Omitting the last incomplete section and the
trimmed sites loses \(O(N'+T)\) positions in total, since all
nonbare rail steps have summed cost \(O(T)\). Each full trimmed
section still has order asymptotic to \(N'\).

Use the full menu after the fixed prefix at every station with
\(c>J^4\). Its final slot is nonbare and its maximum dominates
the prefix by an unbounded factor. Thus these stations have
the unit change, relative positive margin, and positive relative
cardinality at their true maxima required in
[the rigid exit §§3–4](rigid_width_exit.md#3-a-long-section-and-its-local-nonbare-chords).
For those whose real label lies on their own section, take the
actual terminal menu of that section with the offered chords
included. The [power-ear count](linear_terminal_unbounded.md#6-charging-all-the-new-arms-on-one-genuine-path)
bounds the number of stations by a constant times its excess
cardinality. A nonempty such menu has difference gcd one, and its
diameter is \(O(N'+J^2T)=O(N')\). In fact any test in this union
projects to a simple logical path. Each used station requires its
whole nonbare final slot, hence the total number of station uses
is \(O(T)\), and each uses at most \(4J^2\) extra bare steps.
The nonbare prices on any logical path total \(O(T)\) after the
two exceptional slots have been omitted. All these section tests
are independent on the new terminal route, as the actual label
of every tested station belongs to its own section and the open
supports are private. Thus the total excess cardinality of the
section menus is \(O(N'+w+1)\) by
[uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test).
Indeed if it exceeds 48 times the largest diameter, the resulting
interval width is at least half the sum of the diameters minus
two. Drop these on-section stations at cost \(O(N'+w+1)\).

For the other stations with \(c>J^4\), work in each section.
Let \(D_y\) be the largest retained true arm maximum at y.
The classes of maxima below \(n^{2\alpha}\) cost at most
\(|H|n^{2\alpha}\) in their cap sum. At a dyadic class
\([D,2D)\) above this cutoff (including a class straddling it),
repeat the [bin-label projection](rigid_width_exit.md#4-the-weighted-cap-on-all-other-incidences)
with bin length a sufficiently small constant times D.
A simple projected cycle of sufficiently many edges gives a real
cycle interval containing a dyadic by the margin and density.
Thus \(O(N'/D+1+|H|)\) bin-label pairs are occupied. This
pays for all pairs with just one station. On pairs of multiplicity
at least two a maximal matching has size \(O(T/D)\). Make the
two-arm substitution through each matched label in its matched
bin on this section, using two different stations. The result is
a genuine simple logical path, since all selected labels lie off
the section. Each substitution uses two nonbare final slots of
maximum at least \(D/2\) apiece. This proves the matching bound
by the arbitrary-path nonbare bill. Drop all stations on matched
bins, at cost \(O(T)\) sites. The remaining labels in this class
are among the matched labels and cost \(O(T)\) in the cap sum.

Over all classes the loss per section at this last step is
\[
                 O\big(N'n^{-2\alpha}+(T+|H|+1)\log n\big).
\]
The retained stations of price \(c>J^4\) have labels off the
section and satisfy, uniformly per section,
\[
                 \sum_y D_y\le |H|n^{2\alpha}
                     +O(T\log n)\le n^{1-60\alpha}.          \tag{2}
\]
All losses so far are \(O(n^{1-\alpha})\) over the entire
rail. Consequently at least \(n/L^{O(1)}\) stations remain.

## 6. The angular test at the actual power

Take a section with at least \(N'/L^{O(1)}\) stations. Thin
to one exact arm power c and one baseline coordinate residue
modulo g, losing at most a polylogarithmic factor. Every pair
of the retained stations offers the prices
\[
                      F_j-F_i+2c+g[0,j-i].
\]
The physical assertion requires that neither endpoint label
occur on the intervening rail span. This will be ensured below.
No other station arm is used on that span.

For \(c>J^4\) use the whole section. Its retained stations
number \(s\ge N'/L^{O(1)}\) and their labels all lie off the
section. Only \(h_c\le n^{1-60\alpha}/c\) different labels are
possible by (2). For the first-to-last range R of the stations
and \(\rho=s/(R+1)\), consider dyadics D congruent to \(2c\bmod g\)
with
\[
           2^{14}(2c+1)/\rho\le D
             \le\min\{R,\ s/(16\max(1,h_c))\}.                \tag{3}
\]
Here \(R\ge s-1,\ \rho\ge L^{-O(1)}\). The ratio of upper
to lower cutoffs is at least \(n^{50\alpha}\) for large n.
The exponent of \(2c\) and all later exponents differing from
it by a multiple of the order of two modulo the odd part of g
are eligible, using period one for odd part one. This uses
\(q\mid2c\). The period is at most \(g\le L^\beta\).
Hence \(\Omega(L^{1-\beta})\) eligible dyadics lie in (3),
more than the \(O((\log L)^2)\) possible exceptions of
[Vivian 439, §§1–2](https://github.com/EvanDashRust/Conjecture-Killers/blob/e57e174c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-439.md#1-a-variable-correction-integer-selection-lemma).

For a nonexceptional D, at least \(s/2\) left indices give
a hit. Every hit uses a baseline span of length at most D.
Greedy selection gives at least \(s/(2(D+1))\) disjoint closed
spans. Independent packet choices on those spans are legal.
The endpoint arms belong to different windows and the open
paths are disjoint off the selected labels. A return to one
label already gives a dyadic. Otherwise the fixed-power
projection allows at most \(2h_c\) hits, since a repeated pair
makes a dyadic and a minimum-three subgraph on those labels
forces a dyadic in the smaller graph, multiplying by D.
This contradicts (3).

For \(c\le J^4\), some labels may lie on the rail. Divide the
chosen section into pieces of \(\lfloor n^\alpha\rfloor\)
consecutive sites, dropping the remainder and every piece meeting
H. The loss is \(O((|H|+1)n^\alpha)\). Thus at least
\(N'/(n^\alpha L^{O(1)})\) full pieces have \(n^\alpha/L^{O(1)}\)
or more stations each, by the trivial upper bound per piece.
On each apply the same angular test through R, omitting the
\(s/(16\max(1,h_c))\) upper cutoff. The ratio of available bounds
is at least \(n^{\alpha/2}\), again enough for a hit. Keep just
one hit per piece. An intervening packet lies wholly between its
two stations, and all its changed traversals use only interiors
of its own windows. Distinct pieces thus give disjoint supports
off H, including the selected endpoint arms. All hit prices
together occupy \(O(\log n)\) dyadic values. Fixed-power
projection allows only \(O(|H|\log n)\) such openings in total,
a contradiction.

This proves the claimed far-return alternative. The integer
argument here does not give the same conclusion for an arbitrary
polynomial d. Both the recurrence of eligible dyadic exponents
and the loss in station density would need a new estimate then.
