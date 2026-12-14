# Packing short returns relative to their hub radii

Use the physical [hub return setup](geodesic_hub_returns.md). A shortest
terminal path \(P\) has \(d\ge1\) edges. At \(r\) distinct integer
coordinates \(i\) of \(P\), private arms lead to \(h\ge1\) different
off-spine hubs. Each arm meets the spine and all hubs only at its ends.
The different arms have disjoint interiors and may meet only at their
common hub. Let \(a_i,b_i\) be the integer minimum and maximum lengths
of simple passages in arm \(i\). Assume \(b_i\ge2a_i-c\) for a fixed
\(c\ge0\). Write \(b\) for the greatest length of a simple path between
the original terminals.

**Written bound.** For every fixed \(0<\epsilon<2/7\), put
\(\rho=(4-3\epsilon)/(2+4\epsilon)>1\). Then
\[
 b-d\ \ge\ \rho\{r-h[6+2\log(d+1)/(-\log(1-\epsilon))]\}
                -(\rho+2c)h .
\]
In particular, if \(r=d+1\) and \(b\le2d\), then
\(h=\Omega_c(d/\log(d+1))\). All comparisons concern genuine simple
paths. The estimate itself needs no dyadic exclusion.

For two tips of one hub the two shortest private arms give a physical
route between them, so \(a_i+a_j\ge |i-j|\) by geodesicity. The real
intervals \([i-a_i,i+a_i]\) meet pairwise, hence have common intersection.
Choose a point \(x\) in that intersection. Projecting it onto the
coordinate hull of the tips only decreases its distance to **every**
tip. Use this clipped \(x\) as center. Thus \(0\le R_i=|i-x|\le d\)
and \(a_i\ge R_i\).

On each side of a given center order the positive radii increasingly.
Call a tip good if it has an inward predecessor on the same side at
radial difference at most \(\epsilon R_i\). Use the immediate
predecessor when it exists. Charge a possible zero radius separately.
On one side there is at most one strictly positive radius below one
because the tips are distinct integer coordinates. Among failed
radii at least one, each after the first is greater than the previous
failed radius times \(1/(1-\epsilon)\): the immediate previous radius
already exceeds or equals that earlier failed radius. Thus at most
\(1+\log(d+1)/[-\log(1-\epsilon)]\) such failures occur per side.
Including both small radii and the possible center coordinate, the
bracket in the theorem bounds all failures per hub.

Associate to a good tip \(i\) the closed spine interval between it and
its inward predecessor. Greedily process these candidates in
nonincreasing \(R_i\). Select a candidate unless it has the color
(hub) of an earlier selected one or its interval meets an earlier
selected interval. Charge each rejected candidate to one earlier
selection blocking it, and charge each selection to itself.

Fix a selection of radius \(R\) at \(i\) with center \(x\). Charged
good tips of its own color have radius at most \(R\), hence lie in
\([x-R,x+R]\). Other charged tips have intervals meeting the selected
interval, and both intervals have length at most \(\epsilon R\). Their
tip coordinates are within \(2\epsilon R\) of \(i\). As \(i=x\pm R\),
all charged coordinates fit in one interval of length at most
\((2+4\epsilon)R\). They are distinct integer positions, so there are
at most \((2+4\epsilon)R+1\) of them.

The two longest arms in a selected pair form a simple replacement of
its support, gaining at least \(2R+2(1-\epsilon)R-2c-\epsilon R
=(4-3\epsilon)R-2c\) edges. All chosen closed intervals are disjoint
and no hub repeats, so all the gains are simultaneously realizable in
one simple terminal path. Sum the charge bound and use at most \(h\)
selections to obtain the formula.

## A physical test at logarithmically many scales

On a unit spine of length \(d=10\cdot16^m\), put tips at \(t_j=16^j\)
for \(1\le j\le m\), all leading to one exterior hub. For each tip make
three internally disjoint private paths to the hub, of physical lengths
\[
                      2t_j,\quad 4t_j+1,\quad 4t_j+2 .
\]
All interiors are fresh. Thus an arm has a power transit, consecutive
transits, and maximum at least twice minimum plus one.
The sum of any two lengths in the same arm is \(6t_j+1,6t_j+2\), or
\(8t_j+3\), none powers. Every other simple cycle must use exactly two
distinct arms and the intervening spine interval, since revisiting the
hub is impossible. At \(i<j\) its length is \(3t_j\) or \(5t_j\) plus
a positive error at most \(3t_i+4<t_j\). These entire open intervals
avoid the powers of two. The original spine is geodesic since the two
shortest arm transits never shorten the physical gap. Every other
simple terminal route uses at most two arms, with combined length
at most \(8\cdot16^m+4<d\). Thus the longest terminal route is shorter
than \(2d\).

The first tip forces every permissible clipped center to lie in
\([16,48]\). The positive radii of tips from \(j=2\) onward grow by a
factor at least sixteen. All except a bounded number of these
\(\Theta(\log d)\) tips fail the close predecessor rule.
Consequently the arm width, power and consecutive-transit conditions
together cannot replace the per-hub logarithm in that particular
count by a constant. Most spine sites and all private-path interiors
are degree two. This test leaves open an improved bound for fully
served spines, and for actual minimum-comparison arms with ordinary
interior degrees.
