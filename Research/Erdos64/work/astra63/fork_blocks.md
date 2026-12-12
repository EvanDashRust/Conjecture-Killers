# A restriction on serial blocks in the equality fork

Use the [one-defect fork](one_defect_fork.md#repeating-one-arm)
and choose an arm lacking \(2m-1\). The following holds
for **each** such arm. Write \(L_i\) for the set of simple
port-to-port lengths within nonbridge block \(i\), with
\[
  C_i=L_i+1,\qquad a_i=\min C_i,\qquad
  \delta_i=\max C_i-2a_i .
\]
The [mandatory edges](one_defect_fork.md#mandatory-edges-from-the-defect-side)
give the arm length set \(1+\sum C_i\). Hence
\[
           \sum a_i=m-1,\qquad \sum\delta_i=3,
                       \qquad \delta_i\ge1
\]
by the [margin](detour_margin.md). Suppose there are two
or three nonbridge blocks.

* Every nonempty proper subcollection of blocks satisfies
  the scale restriction below. In particular \(m\ge32\)
  for two blocks and \(m\ge64\) for three.
* At least one block has \(\delta_i=1\). In **each**
  such block, removal of its two ports leaves a connected
  graph. Its pruned core has disjoint mark sets, is
  2-connected and has an interior separating pair.
  Neither extreme pair admits a rung. In particular
  every maximal pair chain starts and ends with a
  disjoint interval or an active overlap.

These are necessary conditions. They leave the existence
of a block with such an interior chain unresolved.

## Phase of every proper subcollection

A deficit in a length set means the maximum minus the
chosen length. For every subcollection the sum of its
\(C_i\) lacks deficits
\[
                            1,2,3,5,6.                 \tag{1}
\]
Indeed the arm has maximum \(2m+2\) and lacks all the
corresponding lengths by the fork analysis. A deficit
of a partial sum would lift unchanged by taking maximum
choices elsewhere.

Fix a nonempty proper subcollection of \(h\) blocks,
with \(\tau=\sum a_i\), \(\rho=\sum\delta_i\le2\).
Write \(\tau=D+e\) for dyadic \(D\) with \(0\le e<D\).
Each \(a_i+\delta_i\ge9\) by
[spread nine](disjoint_core.md#a-strict-spread-threshold),
so \(D\ge4\). We claim
\[
                 2e+\rho-h\ge7,\qquad \tau\le2D-2 .   \tag{2}
\]

Every offset \(j=-h,\ldots,1\) on \(\sum C_i\) must
yield a dyadic length. Put the blocks on a
[smaller ring](serial_reassembly.md#all-smaller-shifts)
with \(h+j\) physical joining edges. Use identifications
and unit links, allowing one two-edge link through a fresh
bivalent vertex. For a single block this also works since
the port distance is \(a_i-1\ge6\), so identification
produces neither loops nor parallel edges. The same
distance precludes duplicate edges for two blocks.
Further, at least one offset in \(\{2,3\}\) must work.
Use unit links except at one join, where a fresh triangle
receives one edge from each of the two ports at distinct
corners. This gives a three- or four-edge transit through
the join, with one bivalent. These graphs omit at least
the other arm's interior and add at most three vertices.
They have order below the one-defect minimum. A forced
dyadic traverses each selected block once since the blocks
and the triangle are individually dyadic-free.

If \(\tau=2D-1\), the offsets two and three can yield
only \(4D\), at respective deficits \(\rho,\rho+1\).
Both are forbidden. For \(\tau\le2D-2\), all offsets
\(j\in[-h,1]\) with \(j>-e\) must yield \(2D\), at
deficits \(2e+\rho+j\). At \(e=0\) the last deficit
\(\rho+1\) is forbidden. For \(e\ge1\) the required
deficits are consecutive and include at least two values,
so by (1) they start at seven or higher. This excludes
\(e\le h\) since then their first value would be
\(e+\rho+1\le5\). This proves (2).

For a singleton the allowed range is
\([D+4,2D-2]\) for \(\delta_i=1\) and
\([D+3,2D-2]\) for \(\delta_i=2\).
In particular \(a_i\ge12\) and \(a_i\ge11\),
respectively. The bounds on \(m\) follow by adding
and using dyadicity.

## Inside any block of excess one

Fix \(\delta_i=1\). Write \(s,t\) for its ports,
\(d=a_i-1\) and \(b=2d+2\) for its terminal extremes.
Thus \(d\ge11\) is nondyadic. All interior vertices
have degree at least three, both ports have degree
exactly two, and the block is 2-connected. In contrast
to the full fork, we do not assume that closing its
ports by a two-edge path is safe.

If deletion of the two ports disconnects the block,
the [parallel comparison](one_defect_fork.md#two-restrictions-in-the-other-cases)
through its nondyadic case applies. It uses just the two
bridges at the ends of each separate branch, the margin
and room for the smaller tests. All are available here,
so deletion is connected.

Prune to the [core](core_detour.md#core-and-arms).
As at the fork each terminal sends two arms. Every
nonbare arm or private rail of minimum \(a\) and
maximum \(B=2a-1+\sigma\) satisfies \(\sigma\ge1\),
\(a\ge10-\sigma\) by the same margin and spread. A
bare edge has \(\sigma=0\).

The [one-common-mark proof](one_defect_fork.md#one-common-mark-is-impossible)
through its reduction to the triangle applies unchanged.
Up to that point it needs the one-deletion property of
the core, the crossing bound, the two-contact bounds
just given, and the rigid-block result. In the triangle
its notation gives \(p\le1\). The two routes from
\(i\) to \(x\) of lengths one and two give consecutive
terminal lengths using maximum arms. By (1) the larger
is at most \(b-7\). Thus
\(2\le 2p+4-\sigma_i-\tau_x-7\), impossible.

With [two common marks](one_defect_fork.md#two-common-marks)
the same crossing calculation shows that the core is
a single edge. Each side has two bare or two nonbare
arms. A bare side supplies a unit variation at the
maximum, impossible. For four nonbare arms the minima
agree on each side and the surpluses are one or two.
Consequently the four maximum-arm traversals, two
direct and two crossed, have range at most three.
They include a longest path. Thus (1) forces all four
equal, whereas the crossed sum exceeds the direct
sum by two.

## Disjoint marks without a separating pair

Suppose only entire sides separate. By the
[no-interior-pair proof](one_defect_fork.md#two-restrictions-in-the-other-cases)
one side is bare and the other nonbare. Its only
smaller-graph application is the sibling comparison
on two arms of surplus one, for which the two-contact
bounds provide the needed leaf edges and room.
Name the nonbare rows \(i,j\) and put
\[
                 z_i=d-a_i-1,\qquad H_i=2z_i+4-\sigma_i .
\]
Every crossing from row \(i\) to either bare mark
has length in \([z_i,H_i]\) and lacks all deficits
in (1) measured from \(H_i\), by appending the two
maximum arms.

Use [complementary charts](chart_ports.md). A
traversal starting in row \(i\) uses a channel of
length \(u\), then two channels of row \(j\) of
lengths \(v,w\). Both \(u\) and \(u+v+w\) are
crossings in row \(i\). Hence
\[
                   2z_j\le v+w\le z_i+3
\]
and the analogous inequality holds with the rows
reversed. In particular \(z_i,z_j\le3\). Thus
the only possible row lengths are \(H_i,H_i-4\)
and similarly for \(j\). It follows that \(v+w=4\),
and \(v=w=2\) since their difference is zero or four.
The reverse traversal shows the same for both
channels of the opposite row. Every type therefore has
a two-edge route, unique by square exclusion. They are
the channels in the two charts, since the short value
in each row is two. Their four middle sites are
distinct by disjointness within each chart, except
possibly those of the two omitted types. Coincidence
there gives a common neighbor of all four ports and
contradicts uniqueness for the other types. The four
routes therefore form an octagon.

There is thus an interior separating pair. The same
argument excludes a cutvertex by the
[leaf-block selection](critical_chart.md#selection-and-the-cutvertex-case)
since each side has only two marks.

## No rung at a mark pair

Take either extreme pair in a maximal chain. Suppose
a rung is available between its two marks, of length
\(h\). The two adjacent arms have minima \(a_1,a_2\)
and maxima \(B_1\le B_2\), with surplus sum \(\Sigma\).
Use only the opposite side up to the pair, omitting all
resources just at that pair. With \(f_i,F_i,U_i\) the
shortest clean, longest clean and longest unrestricted
paths there from the opposite terminal, put
\[
 Z=f_1+f_2,\qquad I=\max(\max U,1+\max F)+\min F-2Z .
\]
We have \(I\ge-1\) by [core transport](core_budget.md).
Here are the needed hypotheses. There are distinct
first and last steps by the interior pair and the
extreme-pair observation in that proof. Each end has
two marks. Thus the first step from the opposite end
gives at least minus one even if that end has two bare
arms and a unit rung. Each further step preserves
the estimate and the gaps have nonnegative surplus.
This uses just the 2-connected core decomposition, the
local step inequalities and the rail bound, with the
latter supplied by the margin here. It does not use
the upper bound on terminal lengths of a least narrow
graph.

Join a shortest clean route to either the matching
minimum arm or the other minimum arm and the rung.
Thus
\[
  Z\ge2d-a_1-a_2+(|a_1-a_2|-h)_+ ,
\]
where \(x_+=\max(x,0)\). Similarly
\[
 U_i\le b-B_i,\qquad F_i\le b-\max(B_i,B_j+h)
                       \quad(j\ne i).
\]
Each comparison uses a single suffix. Those using the
rung are simple by cleanliness. Therefore
\[
 I\le 2b-B_1-B_2-h-2Z
  \le 6-\Sigma-h-2(|a_1-a_2|-h)_+ .                      \tag{3}
\]
Any nonempty pair component supplies a rung of length
at least eleven by [nested spread](nested_spread.md).
This is impossible. It remains to treat \(h=1\).

Put \(L=B_2-B_1\), \(C=\Sigma+2(|a_1-a_2|-1)_+\).
Each longest clean suffix has **two** closures. The
difference between their lengths is \(L+1\) at mark
one and \(|L-1|\) at mark two. By (1) the larger
length in a pair differing by \(r\) is at most
\(b-g(r)\), where
\[
 g(1)=g(2)=7,\qquad g(3)=g(5)=g(6)=4,
 \qquad g(r)=0\text{ otherwise}.
\]
Thus in (3) we can bound \(\min F\) by
\(b-B_2-\max(1+g(L+1),g(|L-1|))\). Consequently
\[
             C+\max(1+g(L+1),g(|L-1|))\le7.           \tag{4}
\]
With both arms bare \(L=0\), impossible. With one
bare and one nonbare, \(C\ge7\) by
\(a+\sigma\ge10\) for the nonbare arm, impossible
as well. With both nonbare, \(C\ge\max(2,L)\)
since \(\Sigma\ge2+|\sigma_1-\sigma_2|\).
For \(0\le L\le3\) one of the differences is one
or two. For \(4\le L\le6\) one of them is five
or six. Each range contradicts (4), as does
\(L\ge7\). This excludes the rung.

The [extreme-pair observation](core_budget.md#the-steps-and-the-numbers)
now gives the claimed first and last regions.
