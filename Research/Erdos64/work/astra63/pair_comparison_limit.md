# A sharp limitation on comparisons using only pairs of folded donors

This is a finite converse to [the two-tree test](terminal_trees.md). It addresses one proposed use of [many repeated label pairs](folded_density.md). Even arbitrarily many copies of the donors and extra helper vertices cannot guarantee a comparison of the following kind on separated positions. Alternative methods can use additional physical paths, particular restrictions on the menus, or more complicated cycles.

## The class tested

Let N be the [one-defect minimum](terminal_comparison.md), possibly infinite. Take a finite graph J of ordinary edges and formal donor edges. It has no loops but may have parallel edges. For each donor edge substitute a connected finite simple dyadic-free piece whose two distinct terminals have degree at least two, with all other degrees at least three. Identify the terminals with the two ends of that edge. Use private interiors and disjoint physical edges. Assume the realized graph is nonempty, simple, of order below N, and of minimum degree at least three except for at most one bivalent. Assume also that the graph of just the ordinary edges is dyadic-free. No assumption of dyadic avoidance in the **whole** comparison is made.

Give each donor occurrence a name. Repetitions of a name are permitted. Require every simple circuit in J containing a donor to use **exactly two donor edges of different names**. A digon counts as a circuit. The uncharged part of its length, g, is the number of ordinary edges in it. Thus the entire length is g plus two independent terminal prices.

The first result concerns a specification \(g_{ij}\) for each pair of names. Every such circuit for i,j must use exactly this uncharged length. The second result permits a whole range of lengths and arbitrary path-dependent choices.

## Exact converse

There must be a set of \(k\ge2\) **distinct** names, every two occurring together on a circuit, with the following property.

* For \(k=2\) their \(g_{ij}\) is at most three.
* For \(k\ge3\) the numbers \(g_{ij}\) are distances on a tree with these k named leaves and with every internal vertex of degree at least three. Its nonnegative integer edge lengths \(\lambda_e\), including the lengths at the leaves, satisfy
  \[
                       \sum_e(\lambda_e-2)_+\le1 .                  \tag{1}
  \]

With one ordinary donor at each leaf, (1) is exactly the [two-tree budget](terminal_trees.md#input) for the indicated distances, before checking physical simplicity, the price-two case and the order of that construction.

In particular suppose names are placed at distinct coordinates \(x_i\) on a line, with arbitrary fixed nonnegative integer access costs \(a_i\), and
\[
                       g_{ij}=a_i+|x_i-x_j|+a_j .                   \tag{2}
\]
No comparison of this class exists if successive positions have gaps at least four. The same conclusion holds for \(a_i\le1\) whenever all prescribed \(g_{ij}\ge4\). One can instead use disjoint lines and permit only same-line pairs.

Indeed the two-name case is immediate. With three or more, number the names in the supplied subset from left to right. The length at the first leaf of any representing tree is
\[
     \min_{1<j<l\le k}\frac{g_{1j}+g_{1l}-g_{jl}}2
                   =a_1+x_2-x_1 .
\]
The minimum formula follows by choosing two leaves in different forward branches of the first branching site. Under either hypothesis this length is at least three. The last leaf also costs at least three. Together these exceed (1). Thus if the only available extra prices are (2) with access zero or one, the pair-through-three test is already optimal in this class even when larger joint comparisons are permitted.

## Selecting a block

In each donor both terminals are bivalent by N. Work in one component of J. A component with no donor would itself contradict N. If there are cutvertices choose an end block whose sites off its cutvertex contain no exceptional bivalent of the realized graph. This is possible because there are at least two end blocks. With one block use that block. A singleton component is impossible. An end bridge would leave a free end of physical degree one for an ordinary bridge and two for a donor bridge. In the one-block case a single donor would leave two bivalents. Thus the chosen block K has at least a circuit, allowing a digon.

Retain the physical pieces of this block alone. Every site has degree at least three with at most one bivalent, since a site of the block has at least two formal incidences and only the cutvertex could lose any. In the one-block case use the original degree requirement. It follows by N that there is a donor in K. Any two different edges of a 2-connected block lie on a common circuit, by subdivision and the common-cycle theorem, also directly for a digon. Consequently the donor names in K are distinct, and there are at least two of them.

Erase the donor edges in K. Each such edge must have ends in different remaining components, or a single-donor circuit results. Each pair of donor edges has the same two component ends because a common circuit uses just this pair. Connectivity leaves exactly those two components, denoted by R and S. Call them rails. They can be single vertices. For any i,j the circuit lengths g include **all** sums of a simple path between their ends on R and one on S, with the trivial path at coincident ends. Conversely each such sum gives a circuit. This gives the exact independence needed below.

## Why a rail with fixed lengths is a tree

A contact in a cyclic block B of a rail is either the end of a donor or a site with an off-block route to such an end. Equivalently count all cutvertices of the rail belonging to B as well as the donor ends in B. Indeed every part off B at a cutvertex must lead to a donor end, or that vertex would separate K. There are at least two different contacts, again because K has no cutvertex. For any two of them the simple path lengths between them inside B are fixed. Extend at the ends towards donor ends along the two separate branches, using a trivial extension at a donor end. A change would change the length in the rail and thus in the corresponding circuit.

Three different contacts are impossible. The following more general observation also serves for varying prices.

**Three contacts with width C.** If in a finite 2-connected graph there are three different sites \(x,y,z\) such that for each of the three pairs the maximum simple path length exceeds the minimum by at most C, then every cycle through x,y has length at most \(3C\).

To see this take such a cycle of length n. Its shorter x,y arc has length at least \((n-C)/2\). If z is on the cycle the same holds on the two other pairs. The three shorter distances sum to at most n, giving the bound. Otherwise take a two-fan from z to the cycle, meeting it first at two distinct ends. If an end w differs from x,y, the two ways around from w to each of x,y after using its fan link show exactly the same bound with w replacing z on the cycle. In the remaining case the two ends are x,y. If their link lengths are a,b and the longer x,y arc has length H, the tests \(a+H\le b+C\) and \(b+H\le a+C\) give \(n\le2H\le2C\).

Here \(C=0\), so B can have only two contacts. Away from those contacts, all degrees in B are at least three except possibly one bivalent by the choice of K. All those sites have their entire K stars in B. The [one-spare theorem](spare_unit.md) at the two contacts contradicts fixed lengths. This proves the claim for both rails.

## The simultaneous tree and the count

In each rail all leaves have a donor end by 2-connectivity of K. With only two names the rail is therefore a path, possibly trivial. A path of d edges contributes at least \((d-1)_+\) interior bivalents, so the two lengths sum to at most three.

For \(k\ge3\), append a distinct named leaf with a zero-length edge at each donor end of each rail, then suppress degree-two sites, adding their lengths. The resulting two trees have the same named leaves. Each internal site has degree at least three. A tree edge of length d costs at least \((d-1)_+\) bivalents in the corresponding original rail with its donors installed. For a positive pendant length only the last site before its named leaf could have acquired a donor incidence along the suppressed portion. For an internal edge no site inside the suppressed portion has such an incidence. Thus the sum of these costs over both trees is at most one.

An edge of either tree splits the names into two parts. The splits in the two trees are compatible. Otherwise choose names in the four intersections of the parts of a crossing pair of splits. On each rail join the two names on one side of its split and the two on the other side. The paths of each pairing are vertex-disjoint, and the pairings are different. Thus the four donor edges and those paths form a four-donor circuit. Trivial turns and zero pendant edges do not spoil disjointness because an edge giving a split with four nonempty intersections cannot be pendant.

To see the common tree explicitly, fix one name r and take from each split the side not containing r. These sides form a nested-or-disjoint family, containing every singleton other than r and the whole complement of r. Use the inclusion tree of the distinct sides with edges to their smallest strict supersets, and append r to the top. Every internal site has degree at least three. Give each edge the sum of the lengths realizing its split in the two trees, using zero for absence. The distances are the sums of the rail distances, precisely the \(g_{ij}\). Finally
\[
                     (u+v-2)_+\le (u-1)_++(v-1)_+
\]
on each split gives (1).

## Robustness to varying prices

Keep the same class of comparisons and the same line rule, but allow any circuit on i,j to have ordinary length in
\[
     a_i+|x_i-x_j|+a_j\ \le g\le\
                          a_i+|x_i-x_j|+a_j+C                    \tag{3}
\]
for an integer \(C\ge0\). The choices can depend arbitrarily on the circuit. There must still be two different names on one line at separation bounded **solely by C**. In particular the individual offsets \(a_i\) need no common upper bound.

One explicit bound on the separation is \(2Q(C)+7C\), with
\[
 Q(C)=\max\{d\in\mathbb N_{\ge1}:\
           d\le 4+(C+2)[3+(C+1)^3(1+\lfloor\log_2d\rfloor)]\}.
\]
This number is finite. By [terminal length count](terminal_length_count.md), any connected dyadic-free graph of order below N with at most three sites of degree below three and width at most C between two specified distinct ends has terminal maximum at most \(Q(C)\). Here width is the largest minus the smallest simple terminal length.

Use the same selected block K and the same two rails, now possibly cyclic. For every two donor ends on a rail, the lengths between them have width at most C by independence from the opposite rail. If there are only two names, each rail away from its two donor ends has at most one bivalent and no other low site, so each distance is at most \(Q(C)\), or zero for coincident ends.

For at least three names fix the leftmost i among them. In one rail form the incidence tree of all sites and blocks, using a block node also for each bridge. Append one leaf for each donor name at its end on that rail. Take the minimal subtree spanning those leaves. Starting at leaf i, go to the first branching node, where the remaining names belong to a partition into at least two nonempty forward classes.

* If this node is a site w, take the chain of whole rail blocks from the end of i through w.
* If this node is a block B, take the chain only through its entering site w. The branching block necessarily has at least three different contacts and is not a bridge.

This initial chain may be trivial. Otherwise in its union of whole blocks all sites other than the two ends have their entire K stars, and none is a donor end. Indeed a missing branch at such a site leads to another donor end by 2-connectivity of K, contradicting first branching. This includes sites within a used block off the direct incidence-tree path. Therefore the chain has at most three low sites. Its width is at most C by continuing to any one of the other names. Write q for its shortest through distance. Thus \(q\le Q(C)\), using zero at a trivial chain.

Write \(d_{ij}\) for rail distances. For any j,l in two different forward classes,
\[
       \tfrac12(d_{ij}+d_{il}-d_{jl})\le Q(C)+3C .
\]
For branching at a site the left side equals q. For branching in B the extra half difference uses the distances between the three corresponding contacts in B. Their pair widths in B are at most C by the same independent extensions to ends in separate incidence-tree branches. Each pair lies on a common cycle of length at most \(3C\) by the three-contact observation. The displayed allowance follows.

The two partitions of the remaining names on the two rails separate some common pair j,l. If not, all pairs from different classes of the first partition would lie in single classes of the second, forcing its partition to be trivial. Use this j,l in both displays. The sums of the two rail distances for each pair obey (3). Hence
\[
    a_i+\min(x_j,x_l)-x_i-C/2\le2Q(C)+6C .
\]
This proves the stated separation bound.

## Reading the obstruction at repeated labels

The selected [density records](folded_density.md) include disjoint approaches from distinct path sites. If using a single path segment between positions and one fixed approach per arm, their lengths have precisely the form (2). If at each arm one uses a narrow range of approaches, take their minima as \(a_i\) and the sum of two width bounds as C. Physical path gaps between logical sites are at least their logical gaps. In either case the result rules out a proof based solely on forcing a pair through a comparison of this class after the indicated fixed spacing is imposed.

For any **fixed** spacing G and target multiplicity d one can request multiplicity \(2Gd\) in density, keep a largest phase of source coordinates modulo G within each path, and drop groups now below d. The phase choice keeps at least \(1/G\) of the records, and dropping the smaller groups loses at most \(1/(2G)\) of the original total. This gives positive density with both conditions. G must be fixed **before** requesting the stronger multiplicity. The argument does not permit G to depend on the resulting upper order bound.

This is an obstruction for the bare-length requirement on **every** donor circuit. A comparison allowed to exploit particular price exclusions even on circuits with the wrong bare length, or the availability of other label-to-label routes in the exterior, has further information. No graph avoiding the unrestricted conjecture is constructed here.

## Finite checks

Run `python -B check_pair_comparison_limit.py` and compare the [receipt](check_pair_comparison_limit.txt). The [control](check_pair_comparison_limit.py) checks the three-contact inequality on all 2-connected labelled simple graphs through order five. It also builds distinct metric tables of small rail trees with three through five donor names, checking the equivalence between incompatible splits and a four-donor circuit, the combined length budget and the leaf formula. The rail examples concern the combinatorics of the trees and do not assert the existence of dyadic-free donors.
