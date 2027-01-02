# Many short choices out of every part of a large price gap

2 January 2027 UTC. This tests a large genuine arm by every path outside it. We use [the diameter after losses](ap_diameter.md#4-consequences) to vary the **last** contacts on a cheapest path just above a gap. A single proper jump per start would allow a high hub to supply almost all returns. Instead one gets a list of different possible receivers **in each short band**, with disjoint open parts between different bands.

## 1. A finite statement

Let P be a simple path of m edges between fixed ends in a simple graph H. Assume that no path between those ends costs strictly between \(m-G\) and m, where G is a positive integer. Assume also that after deleting any h or fewer vertices of H each remaining component has intrinsic diameter through d, with \(d\ge1\) integral. Take any index interval I on P of diameter through \(G/4\), with \(100d<G\). Choose sites c of I with the whole band \([c-2d,c+2d]\) in I. Different chosen c must be at mutual distance at least \(10d\). At every c consider all simple paths with endpoints
\[
           i\in[c-d,c+d],\qquad |j-i|\ge G,
\]
of price through d and otherwise off P. In particular j is outside I. Use all such paths or choose witnesses of the following properties.

* For each c the set of possible j has at least \(h+1\) members. More generally **no h sites off the band** \([c-2d,c+2d]\) meet every such choice. This counts genuine vertex hits, including blocked tips.
* All choices at **different** c are disjoint openly. Even choosing one option arbitrarily per band gives paths disjoint except for coincident destinations. At one c no internal privacy between different options is claimed.
* On any one further P interval of diameter through \(G/4\) disjoint from I, the destinations are ordered in reverse P order. If \(c<c'\), every j there from c is at least every such \(j'\) from \(c'\). This holds without requiring separation among destinations.

To see the first property delete any h or fewer of the indicated sites. Join the positions c and \(c+2d\) by a path of length through d in the deletion, feasible since their old section survives. Read its successive P hits. Before a first portion whose price is less than its absolute displacement, all displacements together have sum at most d. Some such first portion is necessary since the total displacement is \(2d\). Its initial tip is in the required band. Its span has to reach G, since otherwise it substitutes for the old section, saving positively but by less than G. This argument also works when both P ends coincide with the two contacts of a proper test, provided one works in the actual graph of permitted returns. Endpoints use the ordinary path order throughout.

If two choices in different bands meet openly, join their initial tips through that meeting and erase loops. Their displacement is at least \(8d\) and at most \(G/4\), whereas the price is at most \(2d\). This is a forbidden proper substitution. For the last assertion, strictly increasing tips in the two intervals would instead give a two-path reversal. The two omitted gaps have total at least \(8d\) and at most \(G/2\), the two inserted prices sum to at most \(2d\), and all remaining vertices between the gaps are retained in reverse order. This gives a simple forbidden shorter path. The same proof works when the further interval is before I.

There are two useful versions. Exclude an initial \(\lfloor h/2\rfloor\) vertices off I. One can still choose at every c at least \(\lfloor h/(2(2r+1))\rfloor\) destinations separated by more than r in P order for any integer \(r\ge0\), by paying the r-neighborhoods of earlier destinations. Here r must be below \(G/2\) so the deleted neighborhoods are off I. Or, with r zero, one can select one witness per c with any given destination used at most \(\lceil 2M/h\rceil\) times when there are M bands and \(h>0\), by choosing at each step a least used destination among the available list. The disjointness between the bands is automatic for both versions.

## 2. Next to a genuine large arm

Take either minimum X of order n under [the diameter hypotheses](ap_diameter.md) and the exact interval hypotheses on the particular arm below. In a body at a cutvertex use the corresponding minimum lobe. A strict ordinary arm between contacts a and b has full open interior U with no further attachments and a genuine exterior. Let H be the graph retaining the exterior and omitting U and all arm edges. At every polynomial scale \(n^\alpha\le D\le\max\mathcal L(U)\), use [the exact interval](radial_ap_interval.md#1-physical-statement-and-quantifiers) to take
\[
                    [u,v]\subseteq\mathcal L(U)\cap[1,D],
                    \qquad w=v-u\ge n^\omega
\]
for some fixed \(\omega>0\). The same statements apply to any other actual interval with these data. We suppose H contains an a,b path. The contacts are retained in H.

For every fixed \(0<\epsilon<\omega\) there is a fixed \(\sigma>0\) such that §1's diameter condition holds in H with \(h=\lfloor n^\sigma\rfloor\), \(d=\lceil n^\epsilon\rceil\). Indeed for any additional subpower losses, if a remaining H path exists, split one such path at its visits to a,b. Trim the possible end contacts off each resulting portion. The remainder has a subpower connection in X with the losses and **both contacts** deleted, since the old remainder witnesses connectivity. That connection cannot enter U. The at most three portions with the end steps restored give a subpower walk in H. The stated powers follow by a worst-sequence choice with loss exponent tending to zero. A disconnected exterior causes no extra expense here. If an edge ab was also a permitted exterior edge, the same proof keeps it only in the exterior.

Suppose some H passage attains at least \(4D\). Fix one power Q in \([2D,4D]\). The interval
\[
                             [Q-v,Q-u]
\]
is missing in H. Every actual representative there would close to a simple Q-cycle through the genuine arm. The shortest exterior costs subpower, less than \(Q-v\). Choose an H passage P of **least** price m above \(Q-u\). Thus
\[
                      G=m-(Q-v)+1>w,\qquad G\le m .
\]
There is no price strictly between \(m-G\) and m. In particular §1 applies to both end intervals of length \(\lfloor w/4\rfloor\), and to every internal interval of this length, taking for instance \(\epsilon<\omega/4\). At each such location there are \(\gtrsim w/n^\epsilon\) different bands, each with a list of \(n^{\sigma/2}\) distinct exterior jumps for large n. At the first interval they all go strictly forwards, and at the last they all go strictly backwards. These are actual paths of X avoiding U. One has no requirement of using the same repeated hub in all the tests.

For instance in [the common defect block situation](ap_turn.md#4-what-this-gives-toward-order) use a polynomial-price off-core branch at the hub. If the competing exterior has that scale of price as well, decrease D by a fixed factor. A cut of only subpower many physical sites away from any one of the indicated bands cannot hit its cheap exits. Distinct bands can however send their lists to many different parts of P. The order restriction in §1 is local to each destination interval. No contradiction from these restrictions alone is asserted.

[Checks](radial_gap_collars_check.py) and [receipt](radial_gap_collars_check.txt) exercise first displacements, the connected reversal with explicit private vertices and the closed-window rounding.
