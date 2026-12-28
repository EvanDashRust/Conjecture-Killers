# Compensation across a cut after deleting one real slot

Use a finite weak singleton failure B of order \(n<N\), with terminals s,t, as in [bounded gap singleton](bounded_gap_singleton.md). Assume all ordinary bodies of order less than n pass the weak two-lead test and
\[
                      (2+L(B))\cap\mathcal D=\varnothing.
\]
Thus the physical H obtained by closing B at a fresh bivalent q has no dyadic. This extra no-hit hypothesis forces \(n=N-1\) because the fresh closing is a one-defect witness. It is not a consequence of a general failure of (W). The cut argument uses no relative-gap bound or growing-order premise. See also the [single-slot comparison](slot_omission.md).

Use the actual simple 3-connected skeleton with marker \(e=st\). Its physical marker costs two in H. For a real edge f write \(F\) for the full slot menu, \(k_f\) for its number of children, \(z_f\) for its number of identifications and \(j_f=k_f+1-z_f\) for its ordinary joins. Call f flexible if \(z_f>0\). It is then nonbare. Replacing an identification by an ordinary join adds exactly one open site and one to every through price, and the reverse change on a nonbare slot subtracts one from both. Only the selected joins change. This is the physical layout of [rigid connector budget](rigid_connector_budget.md). We use actual separated copies if a contact was shared.

## Conclusions

**Three-edge cut.** Suppose \(\{e,f,g\}\) is a cut and both real edges are nonbare. Then
\[
                           z_f=z_g=0.                             \tag{1}
\]
Thus in particular no flexible slot has any **incompatible nonbare** slot at this opening, by the three-edge criterion of [general pole geometry](general_pole_geometry.md). Incompatible means they cannot both occur in one simple terminal route. The common-terminal case is included.

**Four-edge cut.** Suppose \(\{e,f,g,h\}\) is the boundary of a shore separating s and t. Use distinct cut contacts on each side for the stated rule. Suppose g is nonbare and \(z_f\ge1\). All the following witnesses **avoid the open g**. Requirements on H or B are distinguished explicitly.

* If h is bare or \(j_h\ge1\), B has a terminal path of length D passing h and avoiding f.
* Either B has a terminal path of length \(D-1\) passing h and avoiding f, or B has a cycle of length \(D'-1\) through f,h.
* If h is flexible then B has a cycle of length \(D-2\) through f,h. In particular if all three real members are flexible, **each** prescribed pair occurs on such a cycle missing the third.
* If \(z_f\ge2\) and \(j_h\ge2\) then B has a terminal path of length \(D+2\) passing h and avoiding f. If \(z_f,z_h\ge2\) then B has a cycle of length \(D-4\) through f,h.

Here all powers are at least four and may differ. The conditions on h are physical counts, so a fully identified nonbare h is not assumed to admit a negative shift. At an internal cycle of price \(D-r\), no subset of its privately used slots admits changes of actual prices totaling \(+r\). On a terminal path of price \(D+j\), no such changes total \(-j-2\). Both follow by independent substitution in the original graph.

## The common interval test

Let the deleted g have distinct anchors u,v and m open sites. Its menu contains an actual interval \(I=[a,2a+c]\), with \(c\ge1,\ w=a+c\ge5\). In fact a proper child with raw \([l,2l+b]\) has \(b\ge3\), and \(l\ge2\) since adjacent-terminal children were excluded by the smaller-body dipole test. Its order is at least eight. Summing the intervals and paying at most \(k_g+1\) ordinary joins gives \(w\ge5k_g\). The open order m is at least \(8k_g-(k_g+1)\ge6\).

Delete g completely and change the other cut edges by integer price increments \(d_i\) as indicated below. A change \(d_e=-1\) makes e a single edge. A change \(d_e=-2\) identifies s,t. These compare with **the two-edge price in H**. If all the changes in the real slots use nonbare joins, the order of the new graph is
\[
                  n+1-m+\sum_{i\ne g} d_i .                      \tag{2}
\]
The formula also holds for contracting one bare h as described below. We require distinctly marked u,v, an actual simple comparison graph and all sites full except possibly u,v, with their degrees at least two. Its order is to be strictly below n. If there is no dyadic then both marked sites are bivalent and the graph is connected by N. Its u,v menu includes a raw interval \([l,2l+3]\) by the block-chain comparison. Indeed there are no hanging branches by N, and each of k nonbridge blocks supplies excess three with at most \(k-1\) joining edges.

When lifting a u,v path to \(H-g\), write \(\Delta\) for the sum of the increments on the changed members used. Its old cost equals its comparison cost minus \(\Delta\). If \(|\Delta|\le t_0\le2\), take
\[
                    C=[a+t_0,2a+c-t_0].
\]
It is nonempty by \(w\ge5\), and its excess is \(c-3t_0\ge-5\). Adding it to \([l,2l+3]\) gives an integer interval of excess at least minus two, starting at least at three. It contains a dyadic D, since the largest excess of a dyadic-free such interval is minus three. In the representation \(D=\lambda+d\) with \(\lambda\) a u,v price and \(d\in C\), the used g price \(d+\Delta\) belongs to I. The lifted path and that traversal of g give one simple physical D-cycle in H, impossible. Consequently the comparison graph **must already have a dyadic**.

These lifts are valid for complete private slots because each used changed slot is traversed in full. Changes inside one copy cannot create a cycle crossing a second copy without visiting the cut anchors. For a contraction, a visit at the merged site using incidences on just one preimage stays there, and a visit using both sides is expanded by the original crossing once. Distinct changed edges that are contracted below have distinct ends. Lifting never repeats an anchor. In particular no disconnected total is promoted to a cycle.

Every dyadic in the comparison now uses a nonempty even subset of surviving cut members on its lift. A cycle confined to a child is impossible. The lift has price \(D-\Delta\). A u,v passage uses an odd subset, since u and v were opposite. Thus the test only needs bounds for odd subsets, while the possible dyadic origins use even subsets. This distinction permits cancellation on **all** possible cycles at a three-edge cut.

## Three-edge proof

Suppose \(z_f\ge1\). A singleton shore would make f incident to s or t. This is excluded by end rigidity. To see it directly, move the identification to this contact in the original f, keeping its through prices and total open order fixed. The other end stays with at least one incidence and cannot be a different marker end. Every internal anchor still gets at least three incidences. No new dyadic is introduced. The body would be of order n with at most one bivalent, contradicting N. So both shores are nonsingletons and the cut endpoints are distinct on each by 3-connectivity. Indeed a shore with just one or two boundary sites would be separated by deleting them unless the shore consisted of those sites. Two sites alone have boundary size at least four.

Use the increments
\[
                              d_e=-1,\qquad d_f=1.
\]
There is no duplicate marker edge in the opened simple graph. Each other anchor off g retains at least three logical incidences. At u,v there are at least two. Formula (2) gives order \(n+1-m<n\). Each u,v path has \(\Delta=\pm1\), so a dyadic must occur. Every crossing cycle uses e,f together, with \(\Delta=0\), which is impossible. This proves \(z_f=0\). Interchange the edges for \(z_g=0\).

More generally the same proof excludes replacing f by any real private through menu \(F'\subseteq F+1\), with open-order increase less than m, preserving at least one incidence at each end and simplicity. Use the same single marker edge and lift each used price to the old value one less. With distinct contacts on each side, if f instead admits \(F'\subseteq F+2\) with open-order increase less than \(m+1\), one may identify s,t, taking \(t_0=2\). Here assume the identification preserves simplicity. In the original setting s,t have no common neighbor by the no-hit condition, and with distinct contacts the replacement is off their stars. This extension requires an actual private realization with full interior degrees, no internal dyadic and the usual simple traversal property. No synthetic menu is used.

## Four-edge proof

Use this table. A label ef with number k indicates a possible dyadic in the comparison using e and f, whose lifted H price is \(D-k\). For cycles with e the resulting B terminal price is therefore \(D-k-2\). Omitted pairs have zero increment and would already give a physical dyadic.

| \(d_e\) | \(d_f\) | \(d_h\) | \(t_0\) | Possible pairs and their increments |
|---:|---:|---:|---:|---|
| \(-1\) | \(1\) | \(-1\) | 1 | eh \(-2\) |
| \(-1\) | \(1\) | \(0\) | 1 | eh \(-1\), fh \(1\) |
| \(-1\) | \(1\) | \(1\) | 1 | fh \(2\) |
| \(-2\) | \(2\) | \(-2\) | 2 | eh \(-4\) |
| \(-2\) | \(2\) | \(2\) | 2 | fh \(4\) |

Each row is used only under its stated feasibility hypothesis. All odd subsets of the three surviving edges satisfy the stated bound, since e and f cancel. Formula (2) gives order at most \(n+3-m<n\). The degree checks are as before. The direct marker edge is absent originally. When identifying s,t the absence of a common neighbor is preserved by the changes, since the other changed slots are off s,t and have private interiors. At the first row a bare h can be contracted. Its endpoints have no common neighbor in the modified graph, since each is incident with no other crossing edge by distinctness of the cut contacts. In this row e is a real unit edge. Thus no parallel edge appears. At all other changed nonbare contacts, ordinary joins may become identifications or conversely, retaining at least one physical incidence per logical direction.

This proves the table and the four claims. In particular the first row gives a particular **choice of crossing** after the omission of g. It does not follow just by knowing that some terminal D-path avoids g. None of these tests rules out all-bare seams or forces a large relative gap in general.
