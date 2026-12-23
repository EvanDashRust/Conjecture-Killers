# From localization of a geodesic to strong sections and the exact isolation grid

This is a conditional implication with no maximum degree assumption.
It uses the cited line-root, single-line exterior and physical
comparisons. All graphs are simple, cycles and paths simple, and all
dyadic tests refer to physical lengths.

Let P be an s,t geodesic in a finite connected dyadic-free G with
\(d=|E(P)|\to\infty\), longest s,t length \(b\le C d\) for a fixed C.
Suppose G is a subgraph of a finite 3-connected H, with \(o(d)\) sites
losing any incidence and \(|G|\le N\), the one-defect minimum. Use
the following input for every fixed \(\alpha>0\):
\[
   |P-U|+|\partial_G U|\le\alpha d+o(d),\qquad |U|\le C_\alpha d.
                                                               (L)
\]
Here P in a vertex expression denotes its vertex set. The boundary
counts outside vertices, with no limit on their incident edges.

**Conclusion.** For every \(\eta>0\) and fixed minimum length \(m_0\)
there are vertex-disjoint connected sections of bounded order meeting
P in disjoint full intervals of lengths \(d_i\ge m_0\), with
\(\sum d_i\ge(1-\eta)d\), such that each section has at most
\(\eta d_i\) vertices losing an incidence of H. These are genuine
missing sites in the section. Moreover every system of \(o(d)\)
disjoint paths off P of total order \(O(d)\) can be separated from P
by \(o(d)\) vertices. Hence the simultaneous even-increment grid of
geodesic_isolation.md holds with R=2.

The following weaker sections suffice for (L). Suppose
they cover all but \(\alpha d+o(d)\) sites, every section site is on
a path between the ends of its P interval of length at most \(K_\alpha\),
and the union U has at most \(\alpha d+o(d)\) external neighbors.
Take P, those external neighbors and all initial deficient sites as
the boundary in radius_N.md. Every remaining site in U has its full
degree and is within \(K_\alpha\) of that boundary in the displayed
subgraph. Thus \(|U|=O_\alpha(d)\). The same argument works if missing
incidences not accounted for by the outside neighbors occur at another
\(\alpha d+o(d)\) sites, by removing these sites from U first and
retaining them in the radius test as boundary. Adjust the tolerance
by a constant factor. Any exceptional exterior sites also lying in U
can be removed the same way. We never charge a high-degree boundary vertex
by its degree.

## A stationary law with additional visible lines

Use line_tight.md and fragment_n.md with P as the designated path,
including the original damaged sites in the deleted set Y. These
apply at every fixed order eventually, since \(|G|\le N\) and
\(d\to\infty\). Pass to a jointly decorated subsequential law at a
uniform surviving P site in \(G-Y\). The root component is locally
finite, unmarked, has minimum degree at least three and at most
two ends, and has no nonempty finite side behind two or fewer sites.
The last assertion follows from 3-connectivity of H by transfer of
every incidence at the finitely many sites, including the absence of
neighbors in Y. This is a physical test, independent of any
two-defect comparison. Dyadic exclusion transfers as well.
There is exactly one P line, isometric. Indeed every other P site in
a fixed ball has bounded P index distance by isometry in the finite
graphs, and a uniform P site is within bounded index distance of Y
with vanishing probability. Call the intensity of line_intensity.md
based on P \(\mu\). In particular \(\mu(P)=1\).

We will use arbitrary additional systems of oriented disjoint paths
of total order at most \(C'd\) with \(o(d)\) ends, retaining all their
edges as separate colors wherever they survive, even when the
systems overlap each other. Each system individually becomes a
possibly empty disjoint family of double rays in the visible component.
Indeed the breaks and endpoints total \(o(d)\), invisible in every
fixed ball by line_tight.md. For one such system Q,
\[
                          \mu(Q)\le C'.
\]
Count Q sites assigned to their nearest P site with distance and
ball-size cutoffs, transfer the finite count bound, and remove the
cutoffs. This inequality need not be equality.

On an invariant event with Q nonempty, restrict the intensity measure
to Q and normalize. It is finite positive, has Q-site transport and
detects the same invariant null events there by the intensity rules.
The same works for any union of **disjoint** designated line systems.
The two-level flag premises used for Q hold as follows. The flags in
fragment_n.md have intensity tending to zero and every clear component
meeting P is finite. For each level add flags at Q vertices whose
clear component misses P. These added flags have intensity tending to
zero. Indeed along a subsequence every fixed ball about the P root is
eventually clear almost surely. Thus each visible Q vertex eventually
connects to a P site in a clear ball. Use dominated convergence against
the finite measure on Q. Now each clear component meeting Q is finite.
For any two levels, distributing the first-level flag count of each
second-level clear component uniformly to its Q sites has expectation
at most the first-level flag intensity divided by the positive Q
normalization. Seeing any flag within fixed radius has probability
tending to zero by the doubled-ball truncation. This proves exactly
the flag assumptions of line_unmarked.md, reindexing the levels by
bounds tending to zero. The corresponding edge cuts for
line_root_one_end.md follow by cutting edges at flags and in clear
components not meeting Q. These arguments do not require uniform
integrability of the orders of off-line decorations. Invariant
conditioning is harmless throughout.

## A locally optimal comparison line

For every fixed integer W>1 choose in G a simple s,t path Q of
maximum weighted length, giving edges of P weight \(1+W\) and all
other edges weight one. Include all W as separate countable
decorations. Since \(|E(Q)|\le Cd\), comparison with P gives
\[
          |E(P)-E(Q)|\le(C-1)d/W .
\]
The event that the visible Q system shares no edge with P has
probability at most \((C-1)/W\), by looking at the outgoing P edge
at the root. Thus almost surely some finite W supplies a nonempty
Q. We can work separately at each W on its invariant event E of a
shared edge.

A finite change on one Q line missing the remaining Q sites cannot
increase weight, by transfer back to the original s,t optimization.
The surviving interval and new route avoid all deleted sites, and
the route cannot meet an old Q vertex outside the removed interval.
In particular whenever retained Q edges are reused in either order
and the deleted gaps have total physical length g, the total number
of newly inserted edges is at most \(H_0g\), with \(H_0=1+W\).
Weights are used only in this comparison.

Two ends are impossible on E. Cutvertices are excluded as in
line_closure.md by the finite-side test, longitudinal order of
cutvertices, stationarity and minimum degree three. Apply the
two-ended line argument there with Q as designated system. With two
or more lines use their passages. With one line, all bounds on
single passages installed between connected guards are now multiplied
by at most \(H_0\). This preserves the finite means in
line_root_two_ends.md, including the outer-guard comparison for a
single through path in a two-socket band. No nonbare finite expansions
exist by the finite-side test, so the unmarked no-expansion proof of
line_closure.md applies. The menu and phase arguments use unchanged
physical lengths. This excludes two ends. Since the events E cover
almost surely, the P law is one-ended and therefore 3-connected.

On E, line_root_one_end.md applied to Q now gives exactly one Q
line and positive physical metric speed. In fact **every component
off Q is finite**. Here are the changes to line_unmarked.md needed
for the bounded weights.

* In the sparse-feet proof an infinite block is still impossible,
  since proper passages across a fixed pair of feet have length
  bounded by \(H_0\) times their gap. Connecting chosen W-neighbors
  of successive feet costs at most \(H_0\) times the foot gap.
  The resulting traces still have sublinear individual costs in
  the tails, by positive density in the contrary case. The mean
  assignment cost per Q site is at most \(H_0\). Thus the
  distinguished-second-line contradiction is unchanged.
* In the off-line tripod calculation apply only to the good sites
  of the fixed ambient speed cutoff a. The tree distances p used
  for any two selected feet of a color obey
  \(a|i-j|\le p\le H_0|i-j|\). At short scale S the representatives
  at a common vertex are separated in line coordinates by at least
  \(S/H_0\), within span \(4S/a\), so the bounded color count still
  holds. Use dyadic bins of \(D/(128H_1)\) sites where \(H_1\) is
  a fixed power of two at least \(H_0\), from a sufficiently high
  initial separation g onwards. Scales run to \(H_0m\) on an
  interval of m edges. There are \(O_{H_0}(m/D)\) bins and boundedly
  many possible offsets at each scale. Each price at least D forces
  gap at least \(D/H_0\), so the nested-bin disjointness holds.
  Every claimed reversal and four-ear improvement deletes gaps of
  weight at most D/128 apiece at its own scale, paid by the new
  physical edges. In the comparison between two scales the later
  price alone pays the two gaps, exactly as before. The same
  overlay and geometric sum give \(T\le2q+O_{a,H_0}(m/g)\).
* Thus the infinite-color and finite-color contradictions, using
  the corrected recurrence phrasing in tripod_line_review.md and
  the Q flags above, give the asserted finiteness. No detour or
  speed-half comparison for this weighted Q is invoked.

## Assigning finite pieces to the geodesic

Work at a fixed W on E. Assign each Q site to a nearest site of
\(P\cap Q\) in Q order, breaking ties towards the earlier Q site.
Every Q site has such an owner since a common edge exists. By
intensity transport the expected number owned by a P site, counting
zero off E, is at most C. In particular each P site owns finitely many
Q sites almost surely, simultaneously along the line. No relationship
between the two path orders is assumed.

For an interval I of n consecutive P vertices keep these sites,
the Q sites owned by I, and every whole component of the complement
of Q for which all P sites in it lie in I and all its Q neighbors
have owners in I. Take the component of the induced graph containing
the P interval. This is a finite section. Indeed only finitely many
Q sites are owned by I, each has finite degree, and the off-Q
components are finite. Sections for disjoint I are disjoint by
ownership, including the P sites in the off-Q components. No interior
vertex of a retained whole off-Q component can lose an incidence.
Losses may occur at Q sites owned by I and at P sites of I.

Here are explicit bounds on the expected proportion of such losses
for \(I=[0,n-1]\). Each P site i charges itself and every Q site
it owns. For each charged vertex v there is a finite set of P
indices, including i, such that v loses no incidence if I contains
that set. For v on Q include owners of adjacent Q sites and of
all Q neighbors of each incident off-Q component, and every P
site in those components. For v off Q include all P sites of its
component and owners of all its Q neighbors. Taking the connected
component of the interval cannot create additional losses at a
retained vertex. Let \(X_R(i)\) count charges whose required set
escapes \([i-R,i+R]\), and set it to zero off E. Then
\(\mathbb E X_R(0)\to0\) by dominated convergence against the
integrable charge count. Shift stationarity gives
\[
 \mathbb E[{\bf1}_E\,\#\text{losses in section of I}]
       \le n\mathbb E X_R(0)+2R(1+C).
\]
In particular this is \(o(n)\). Neither off-Q component order nor
degree at an exterior site appears in this bound.

## Local transfer and the section count

For any fixed n implement a truncated ownership rule in the finite
residual graph \(G-Y\). A Q site must see a common P site within
J steps along its surviving Q path to have an owner. Use full
off-Q components of order at most J only, requiring either a P
site or a Q neighbor and requiring all the same owner conditions
including actual ownership of every Q neighbor. Always keep the
P interval itself, skipping it if it meets Y. This is a bounded
radius rule for fixed n,J. One explores within J steps on Q from
the interval, checks nearest ownership by looking J more steps,
and inspects incident off-Q components up to J sites plus their
neighbors and the relevant Q ownership tests. A P neighbor is in
I precisely by membership in the locally listed interval. The
rule keeps the disjointness of the untruncated rule, including at
P sites in unassigned components. Record as losses every vertex
marked by original damage, seeing Y, or missing an edge of the
residual graph in its retained section.

In the law on E, for fixed n the truncated section and its count
agree eventually with their full versions as \(J\to\infty\).
There are only finitely many owned Q vertices and incident components
to inspect. Original damage and marks are absent in the law.
In order, take W large enough to make \(\Pr(E^c)\) small, then n
large enough for the length and seam costs and by the estimate above
and Markov's inequality, then J large. Bound the order of the retained
section by a further constant V, losing arbitrarily little probability
by local finiteness. With these constants, at a uniform surviving P
start, the probability of a retained section of order at most V and
at most \(\eta(n-1)\) losses is arbitrarily close to one in the
finite graphs, by local convergence and the negligible number of
starts near a break. Choose a residue class of starts modulo n
by averaging. Its successful intervals are disjoint and cover all
but the required tolerance, as they lose one edge per n vertices,
the two outer partial intervals and the failed starts in that class.
Take the failure probability and \(1/n\) sufficiently small in terms
of \(\eta\). A contrary sequence with order cutoffs tending to
infinity would admit this construction with one fixed V. This
gives the bounded-order claim.

## Isolation, the grid and tests

Include any proposed system T off P of \(o(d)\) paths of order
\(O(d)\) in the joint limit. If it had \(\rho d\) disjoint links
to P, use the strong sections with \(\eta\ll\rho\). Each link
leaving its initial section hits a distinct site losing an incidence.
After discarding these and uncovered starts, a positive fraction
of P sites see T within a bounded distance. The same holds after
removing Y, as only \(o(d)\) of the disjoint links hit Y. Thus
T is visible with positive probability. Restrict intensity to the
union of the disjoint systems P and T, which has finite positive
intensity and the required flags. The one-ended two-distinguished-line
theorem, or the full uniqueness result of line_root_one_end.md,
contradicts the presence of two lines. This proves isolation and
allows a separator of order \(o(d)\) by Menger. No conclusion is
being drawn about the number of its incident edges.

Use the strong sections on any \(o(d)\) disjoint prescribed P
intervals of total length \(h\ge\alpha d\), for fixed positive
\(\alpha\). Discard any section straddling an interval end or
meeting a specified \(o(d)\) forbidden set. Their lengths sum to
\(o(d)\) since order is bounded at each fixed tolerance. Sections
meeting T give disjoint links, so their lengths also sum to \(o(d)\).
In the remaining sections within the intervals the local gcd test
of geodesic_integers.md applies, with \(m_0\) large and the tolerance
small. The physical site estimate of site_deficit.md gives each increment maximum at
least \(d_i-O(1+\eta d_i)\) because terminal deficits and other
deficits total at most three times the number of losses. The tests
are on proper bounded-order sections. Apply the bounded sum proof
there to the finite list of actual menus, all containing zero.
The result is every even increment from a fixed K up to
\(h-\epsilon d\) for each fixed \(\epsilon>0\), first taking
\(\eta\) small and \(m_0\) large. The selected paths in these
sections concatenate physically with the retained P. This is the
needed simultaneous grid avoiding T and the prescribed sites off
the untouched backbone.

Consequently the proof of the two local tests in geodesic_margin.md
works without the degree hypothesis. In the first test select the
long excursions of the proposed substitutions with an increasing
threshold so that their number is \(o(d)\). They are a system T as
above, their total order bounded by the global s,t maximum. Shorter
excursions can meet an unaffected bounded section only near an
interval end by isometry, costing \(o(d)\) after the threshold is
chosen with the number of prescribed intervals. In the second test
the ears themselves form the forbidden system after stripping their
tips. The same bounded-gcd sum over each interval gives a bounded
endpoint loss per interval, absorbed in the average as in that
proof. These two tests contradict geodesic_dichotomy.md when
\(b\le2d+o(d)\) and \(z=O(d^{1-\delta})\). The implication still
requires (L), or the weak sections implying (L), in the first place.
