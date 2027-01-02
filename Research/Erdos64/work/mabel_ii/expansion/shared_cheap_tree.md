# Centroid charging and short powered ears at a bounded price cap

2 January 2027 UTC. These two estimates replace the third and fourth powers in [the bounded-price tree count](cheap_tree_count.md) by second powers. They are finite and use neither a global degree bound nor the density of a full terminal menu. They imply a larger exponent in [the geodesic price test](cheap_geodesics.md).

## 1. A capped count for a tree

Fix a simple path P and a tree meeting P only at its leaves. Count N designated leaves, all on P. Prune unneeded leaves first. For an integer s use the set \(D_s\) of possible changes of length on P by at most s substitutions of tree paths between designated leaves. Require the tree paths to be vertex-disjoint and their closed spans on P to be pairwise disjoint. Zero is available. We claim
\[
            \boxed{\quad |D_k|\le k,\ k\ge1
                              \quad\Longrightarrow\quad N\le56k^2 .\quad}     \tag{1}
\]
All price sets in the proof include the choice of an untouched P. If each tree path has length at most L then the only outside cost necessary to use (1) is at most \(kL\), regardless of the order of the tree.

Let r be the largest nonnegative integer for which \(|D_s|\ge s+1\) for **every** \(0\le s\le r\). The integer exists by finiteness, and \(|D_{r+1}|\le r+1\). At \(r=0\) there are at most two leaves. Otherwise a<b<c in P order would satisfy equality of tree distances and path spans for all three pairs. In the tree the sum of the distances through b exceeds the a,c distance by twice its positive branch, impossible.

We show \(N\le56r^2\) for \(r\ge1\) by induction on the number of leaves. For \(N\le2\) there is nothing to show. Choose a vertex o of the tree such that each branch at o contains at most \(N/2\) leaves, by the ordinary leaf-weight centroid. One can follow a neighbor into any branch above half and never traverse an edge backwards. The chosen vertex is not a leaf when \(N\ge3\). Write \(x\) for a leaf's P coordinate and \(d_x\) for its distance to o. If \(x<y\) are in different branches then the length change \(d_x+x+d_y-y\) belongs to \(D_1\). Thus among leaves between two fixed leaves of other branches, there are at most \((r+1)^2\) possibilities. Indeed the two changes respectively determine \(d_x+x,d_x-x\) up to fixed translations, and hence determine x.

Let U,V be the branches containing the first and last leaves on P. If they are the same, at least \(N/2\) leaves are between these two leaves and outside their branch, so \(N\le2(r+1)^2\). Otherwise the leaves outside both branches cost at most \((r+1)^2\). The leaves of U after the first leaf outside U are between that one leaf and the last leaf, so cost at most the same. Similarly the leaves of V before the last leaf outside V cost at most \((r+1)^2\).

All remaining leaves belong to an initial run in U or a final run in V, each with at most \(N/2\) leaves. Use their separate minimal subtrees in U and V and their disjoint P intervals. For the two associated parameters \(r_1,r_2\) we have \(r_1+r_2\le r\). Indeed for every \(s\le r_1+r_2\), allocate \(s=s_1+s_2,\ 0\le s_i\le r_i\), and concatenate the two lists of substitutions. The sum of the two price sets has size at least \(s+1\) by integer addition. Thus all sizes up to that sum work in the definition of r. This use of all the smaller budgets avoids multiplying the allowed number of tree paths during the induction.

One of the two runs has \(r_i\le r/2\), so has at most \(56r^2/4+2\) leaves by induction and the zero case. The other has at most \(N/2\). Consequently
\[
             N\le N/2+14r^2+2+3(r+1)^2\le N/2+28r^2
\]
for \(r\ge1\), as claimed. The hypothesis of (1) gives \(r<k\). This proves (1).

## 2. All short records at one power

Use the base B, terminals u,v and threshold of [the bounded-price count §1](cheap_tree_count.md#1-a-fixed-amount-of-paid-material). Namely B is one u,v path of length at most \(201r\) with at most h successive ears of length at most \(4r\), for fixed h. The terminals of any added ear are distinct old sites and the interior is new. Every site of B belongs to one of at most \(h+1\) simple u,v paths in B. To see this, adjoin a formal marker between u,v for connectivity only, and use one cycle through that marker and an edge of each new ear immediately after it is added. At that stage the entire ear is used. Remove the marker in each case.

Suppose there are at most k actual simple u,v prices at total costs through \(C_h r,\ C_h=10^6(h+1)^2\), with \(kt\le r\). Take any list of extra paths of a **common** power price \(p\le2t\), allowing 1,2. Each has different ends in B, with private open interior outside B, and the paths use different edges off B. A unit path must be an actual extra edge absent from B. In a simple dyadic-free host, we have
\[
                 \boxed{\#\text{records at }p=O_h(k^2).}         \tag{2}
\]
Only edges of B and at most \(2k+1\) of these extra paths are used in a price test, giving cost at most \((201+4h)r+(2k+1)2t<C_h r\). In particular no extra access assumption is needed for (2). Repeated tips are allowed but an unordered pair of ends cannot repeat at p, by the doubled price or simplicity.

Choose a covering path R containing at least one endpoint, assigning each record once. First take records with both ends on R. Their spans s along R have at most k possible values, since \(p-s\) is a change on R. None is zero as a change, by doubling a power, or by simplicity at one edge. At a fixed span take pairs \([x,x+s]\). All left endpoints are different. Greedily take the least remaining left endpoint a and group all remaining starts in \([a,a+s]\), then repeat.

In a group of j starts the excess number of local prices (cardinality minus one) obtainable with at most **two** records is at least \(j/3\). A single record gives a nonzero change. For each later start \(a+b\), \(0<b\le s\), take the record at a, go backwards on R by \(s-b\), then take the later record and continue from the endpoint at \(a+b+s\). This gives the \(j-1\) distinct changes \(2p-2b\), including the touching case \(b=s\). Thus the excess is at least \(\max(1,j-2)\). All uses stay in the group's actual footprint of tips with the intervening R portion and the chosen private records.

Odd-numbered groups have pairwise disjoint footprints, and likewise even-numbered groups. Each footprint lies in \([a,a+2s]\) and successive first coordinates are separated by more than s. If the summed excess on either sublist were at least k, keep a shortest initial part reaching it. This uses at most k groups, so at most \(2k\) records per path. All prices add with fixed intervening R portions, giving at least \(k+1\) different feasible prices, impossible. Hence there are \(O(k)\) starts per span, giving (2) for these records.

## 3. The other tip off the chosen covering path

Split B into elementary paths by taking as junctions u,v and all endpoints of added ears. Split each older path at each such later endpoint. There are at most \(3h+1\) pieces with internal degree two in B. The open interior of a piece is either traversed by R or entirely off it. Thus at cost \(O_h(1)\) classes the off-R endpoint y lies either at a single fixed junction or on the open chain of one such piece.

The component of \(B-V(R)\) containing a given class has at least two different R neighbors, by 2-connectivity after adjoining the u,v marker. For each of two such z take a path from z in that component to the class, stopping at its first site on the class. With this fixed approach we can extend along the class in either direction. Thus the class can be covered by at most two simple rails from z, each missing R after z. For a given record choose one of the two z different from its tip x on R. Fix z, one of the two rails, and the side of z on R on which x lies. Only a bounded number of choices per covering path are needed.

Orient R so x precedes z. Let i be the coordinate of x along R from its initial end, and j the coordinate of y on the fixed off-R rail measured from z. One extra path followed by the latter rail backwards to z and then R to its final end gives cost \(i+j+p\) plus one fixed suffix. Thus there are at most k values of \(i+j\).

At a fixed value \(i+j=D\), all first coordinates are distinct and the second coordinates strictly decrease with increasing first coordinates. Indeed a tie in either would repeat the unordered tip pair within this list. Choose any odd number l of the records in that order. Starting along R, take the first extra path, go backwards on the second rail to the next one, take it back to R, go forward on R to the next, and continue. After the last use the second rail back to z and the fixed suffix. This is a simple path because the traversed intervals on each rail are disjoint, the interiors of the extra paths are private, and R beyond z is untouched until the end. Its length before the suffix is
\[
                  \sum_{b=1}^l(-1)^{b+1}(i_b+j_b)+lp=D+lp .
\]
At \(2k+1\) records the odd choices \(1,3,\ldots,2k+1\) would give \(k+1\) different prices within the cap, impossible. This proves (2) also for the off-R classes. All price queries fit the neighborhood of the parent test if B and these records are there.

## 4. A larger geodesic exponent

In [the branching argument §2](cheap_branches.md#2-charging-one-round) each greedy choice of the separated sublists now costs only \(O(k^2)\) starts, by (1) on the corresponding breadth-first tree. Its diameter bound \(1000(h+1)t\) fits even k actual replacements. Apply (2) summed over powers through \(2t\) at each node, including the records from case 4 whose two actual tips may **both** be on older levels. Their unions meet the hypotheses because the selected open parts are disjoint off B and the genuine extra edges are different, after dropping a factor two for a chord charged at both ends. Thus the estimate there improves to
\[
             b_j t/k^2\ll_h b_{j+1}+b_j k^2\ln(2t)
                                         +b_j+z+\tau_t+1.        \tag{3}
\]
None of the changes concerns the separation of the nodes, the selected-row rank calculation, or the first geodesic step. In particular we still use the factor-two counting of that first step, independently of k.

Keep \(h=5\) and \(t=\lfloor r/(10^6(h+1)k)\rfloor\) from [the price test](cheap_geodesics.md), setting \(k=\lfloor r^\theta\rfloor\) with
\[
                                   0<\theta<1/(q+3),
                     \qquad 2\le q\le 7/3 .                     \tag{4}
\]
We have \(k^4\ln(2t)=o(t)\) and \(a=k^2/t=o(1)\), so the same first step and (3) give
\[
                  b_0 r\ll z+1+\tau_r+a\tau_t+n a^{h-1}/t.
\]
The rank error satisfies \(a(r/t)^q=O(k^{q+3}/r)=o(1)\), which also works at exponent one. Moreover
\[
        a^{h-1}/t\ll r^{-(1-\theta)-(h-1)(1-3\theta)}
                                    \ll r^{-q},
\]
since even at \(\theta=1/5\) the exponent in the denominator is \(12/5>7/3\). This proves (2) of [the geodesic test](cheap_geodesics.md#1-a-family-of-geodesics) in the larger range (4), including the version with protected exterior and the original cap. The proof of (2) here uses no outside paths beyond those already available to that test.

Consequently [the cheap seed theorem](cheap_seed.md) and, under its extra weighted input, [the amplified interval](shared_weighted_spheres.md#8-retaining-more-of-the-strict-slope) work at
\[
          T_\theta(n)=n^{(2-\theta)/(q+2-\theta)}
                  \ln^{(2q-1)(2-\theta)/(q+2-\theta)}(2n)
\]
throughout (4). The two later changes of threshold are unaffected since \((2-\theta)/(q+2-\theta)>1/(q+1)\) for \(\theta<1\). At \(q=2\) one may take **any fixed power above \(9/19\)** in the distance threshold by absorbing the logarithm. There is no endpoint assertion.

[Finite controls](shared_cheap_check.py) and [receipt](shared_cheap_check.txt) cover 23,338 simple forest paths, 4,092 diagonal paths, 4,470 reversed equal-span pairs and 59,850 comparisons on the sparse tree example. They are separate from the asymptotic branching proof.
