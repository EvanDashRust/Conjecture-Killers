# Half speed without interpolation inside the exterior

Use [the first-line setting](foot_phases.md) with \(v=1/2\).
Assume every finite nonempty side behind just one vertex is
excluded, W sites are full, and the ordinary physical comparisons
below hold on finite subgraphs. This includes [site deficit](site_deficit.md),
with its computational inputs, and [proper exits](terminal_losses.md),
also on each component reached after removing one site of W.
For example one may take all finite physical comparisons when
\(N=\infty\). A graph merely satisfying tests for embedded
one-vertex extensions would require separate checks of these
stronger hypotheses. No three-neighbor condition is used.

As there, take limits along a sequence of W, with n the span
between extreme feet and positions divided by n, and write
\(\mathcal D\) for the limiting dyadic grid. Use physical edge
lengths divided by n. The conclusions are:

* The limiting foot set F is either \(\{0,1\}\) or
  \(\{0,1/2,1\}\), and \(1\in\mathcal D\).
* For **every** two distinct positions of F the limiting menu
  of proper passages includes their span S and half that span.
  No simultaneous realization of different menus is claimed.
* On a crossing between the extremes, the price with each of
  the macroscopic two-pole traversals individually maximized
  is \(1+o(1)\). In fact there are one or two such traversals.
  All other portions together cost \(o(1)\), and their minimum
  need not be evaluated. Each of the large traversals has
  terminal distance \(d=\Theta(n)\) and terminal maximum
  \(b=2d+o(n)\) in physical units.

Thus a uniform multiplicative margin for full two-pole pieces
would rule out this equality case. A margin for 3-connected
hosts with few lost incidences cannot yet be used on the
interiors of these pieces. In contrast to
[the original line closure](line_closure.md), the proof works
without a second localized law and does not need exact integer
interpolation within any proper passage.

## Feet occupy zero length

The price continuity and obstruction (2) of
[the phase argument](foot_phases.md) apply also at half speed.
At any two points of distance S with \(3S/2\in\mathcal D\)
only \(S/2,S\) are possible. An approach by pairs with spans
increasing to S excludes the upper price, and one by decreasing
spans excludes the lower. Both approaches at once are impossible.
If F has positive Lebesgue measure, choose a small interval of
length l more than 9/10 occupied by density points of F.
For any \(0<S<l/2\) there are two such points in the interval
at separation S, by intersection with its translate. They admit
both approaches to S. Taking \(3S/2\) a sufficiently small
member of the grid proves F null.

## A macroscopic crossing consists of jumps over the gaps

Temporarily use physical unscaled coordinates on the feet,
equal to half their positions on L measured from the left
extreme. All proper prices are between the coordinate separation
minus \(o(n)\) and twice that separation. As in
[the mesh lemma](some_exit.md), take f on W to be the minimum
of a foot coordinate plus distance from a leaf at that coordinate
(split incidences into leaves). It is 1-Lipschitz in W.
All tails to any particular label y have length at least
\(|f-y|-o(n)\). Indeed one sign follows from the minimum, the
other by joining to a minimizing label's leaf and erasing loops
if the labels differ. The same-label case is immediate.

Apply (6) in each direction off a site r as in
[the phase argument](foot_phases.md). All other W sites in
the direction have retained incidences, and the number of
labels and the proper length cap are \(O(n)\). Thus the
good-tail condition holds with a common \(h=o(n)\), \(h\ge1\).
In W with labels every nonempty W set has at least two outside
neighbors by the one-site exclusion. We may therefore use
[the strengthened gap lemma](live_gap.md). All live-site
coordinates divided by n **inside** any fixed limiting gap of
\(F/2\) stay within \(o(1)\) of its ends or outside it. Indeed
a fixed open complementary interval has a corresponding gap of
actual labels with endpoints converging to its ends.

Take any sequence of proper passages between feet converging
to distinct points of F at separation S. Pick finitely many
gaps of \(F/2\) between their limiting coordinates, of total
length at least \(S/2-\epsilon\). Trim them slightly inside
at a further loss at most \(\epsilon\) of total length. Follow
the live sites and labels on the passage in order. For each
trimmed gap select one step crossing it in the forward direction,
which must be a whole private piece. Count a selected piece just
once even if it crosses several gaps. There are boundedly many
selected pieces for fixed \(\epsilon\). For their terminal
minima \(d_i\) and maxima \(b_i\), still in physical units,
\[
 \sum d_i/n\ge S/2-2\epsilon-o(1),\quad
 b_i\ge2d_i-1,\quad
 \sum b_i/n + u\le S+o(1)
\]
where u is the normalized length of the rest. The first estimate
uses the sum of the lengths of **disjoint** trimmed gaps
assigned to a piece as a lower bound on the coordinate change.
All replacements are simultaneous physical operations on just
one path. In particular \(u\le4\epsilon+o(1)\). Maximizing
these pieces gives price at least \(S-4\epsilon-o(1)\).
Minimizing them gives price at most \(S/2+4\epsilon+o(1)\).
This proves the menu assertion by compactness as
\(\epsilon\downarrow0\).

## Only the dyadic spans remain

Obstruction (2) now excludes a dyadic in either open interval
\((S,3S/2)\) or \((3S/2,2S)\). Consequently either S belongs
to the grid or \(3S/2\) does. In the latter case the whole
menu has just the two endpoints.

Choose a single positive length gap between the feet and a
private traversal crossing its central half on a proper passage.
Its maximum b is a positive fraction of n by the coordinate
bound and at most n by substitution. Hold the rest fixed.
The piece, including its two terminals, has no low sites except
possibly those terminals. Every simple terminal path lifts in
place. As the physical feet are held fixed, all savings from b
are confined within \(o(n)\) of zero or \(Sn/2\).
For precision, the path maximizing just this piece is itself
one of the two limiting prices. If it has the lower price
then all such savings are \(o(n)\). Otherwise the assertion
follows by subtraction. In both cases
[the two-band theorem](two_band.md), with at most two low
sites in the piece, is a contradiction. Only here do we use
the hereditary physical inequality on subgraphs inside the
private pieces.

All distances between distinct members of F are thus dyadic
in the same grid. The two endpoints give \(1\in\mathcal D\).
For any interior point both x and \(1-x\) are positive dyadics
less than one, forcing \(x=1/2\). For crossings of the extreme
pair choose both gaps if present. A fixed traversal over the
middle of such a gap crosses its entire open interior up to
\(o(1)\), since its endpoints are live sites or labels, and
the strengthened lemma excludes these throughout the middle
apart from \(o(1)\) at either end. Taking just one such traversal
per gap in the displayed estimates gives \(u=o(1)\) and
\(b_i-2d_i=o(n)\) for the one or two chosen pieces. There
is no room left for an additional macroscopic traversal.
