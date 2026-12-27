# Eight times the deficit bounds the order

**Written proof, 27 December 2026.** In a hypothetical unrestricted counterexample of minimum order and then minimum edge count,
\[
  n\le8h+4a+3x-\sigma/2,\qquad
  15n-8e\ge x+\sigma/2\ge0.
\]
Consequently \(e\le15n/8\). The notation for the nonnegative slacks \(x,\sigma\) is given below. This eliminates a density interval at the specified minimum only. In particular it does not resolve the cubic case.

The proof uses Alice's packing, the [spoke replacement](../incidence/Spokes.md), the [flexible label count](../review/Flexible.md) and the local estimates of [FlexibleProjection](FlexibleProjection.md). All required arguments are given here. No fixed-size graph search is required.

## 1. A projection principle

Choose a fixed \(D\in\{2,4,8\}\) and fewer than \(n\) terminals. A label is a set of two or three terminals, with a specified simple \(D\)-edge path between each pair, all interiors avoiding the terminal set. The paths for different labels must have disjoint interiors for all choices of pairs. Paths for the same label may intersect. The **weight** of a label is its size minus one. Then
\[
 \sum_L (|L|-1)\ \le\ 2\,|\text{terminals}|.\tag{1}
\]
Give each label-terminal incidence a binary variable. Over \(\mathbf F_2\), impose even parity at each label, and impose
\[
 \sum x_i+\sum_{i<j}x_ix_j=0
\]
on the incident variables at each terminal. This excludes weights one and two there. If (1) fails, the product of one plus each left side has degree strictly below the number of variables. Every monomial misses a variable, hence sums to zero over the binary cube. This product indicates solutions, so there is a nonzero solution besides zero. Each active label selects exactly one pair. Parallel chosen pairs would give a physical cycle of length \(2D\), and every simple dyadic cycle of chosen edges lifts to a simple physical dyadic cycle by multiplying by \(D\). Thus the active terminals and chosen pairs form a nonempty simple graph of minimum degree at least three and smaller order, a contradiction.

In particular, any proposed length-four or length-eight route below with equal ends but otherwise distinct vertices is already a forbidden simple cycle. This proves distinctness of the named terminals in a three-element label whenever the three pair routes have been specified. The length-two paths have distinct ends by construction. Lengths are never mixed in an application of (1).

## 2. Components and ownership

Write \(H\) for the \(h\) vertices of degree at least four. They are independent by edge minimality. The remaining vertices are cubic, with at most two high neighbors by order minimality. Partition those vertices as \(L_i\) according to the number \(i\) of high neighbors. Put
\[
 a=|L_0|,\quad b=|L_2|,\quad x=2h-b,\quad
 q=2n-e=h+(a+x)/2.
\]
The last identity follows by degree counting, and \(x\ge0\) follows from (1) at length two through the \(L_2\) sites on terminals \(H\). Assume \(h>0\), as the density claim for a cubic graph is immediate.

Every component of \(G[L_1\cup L_2]\) is a path (possibly a singleton) or cycle. Call it **clean** when it has no edge to \(L_0\). Each component has order \(s=3k+r\), \(0\le r\le2\), and contains \(b_i\) sites in \(L_2\). A path has \(b_i\) plus its number of links to \(L_0\) equal to two, by summing its shortages from degree two. A cycle has neither. In particular a clean path has two distinct \(L_2\) endpoints. Set \(K=\sum k\).

An **isolated star** consists of a vertex \(z\in L_0\) joined to three paths each having exactly one link to \(L_0\). Each such path is an arm. The three arms are different, and each has one outer \(L_2\) site. A singleton arm is allowed. These stars and all clean components are distinct whole components of \(G-H\).

Assign to each clean component and each isolated star a high witness having at most two neighbors outside that whole component. Otherwise deleting the component would preserve minimum degree at least three in a nonempty graph. Every assigned witness has at least two contacts inside. A repeated witness has precisely two assigned components, degree four, and two contacts in each. Each distinct witness becomes the **owner** of just one of its assigned components. Priority goes first to clean components of positive remainder, next to clean components of remainder zero, finally to stars. At a tie between two positive components, give priority to a remainder-one path on which both contacts are \(L_2\) if the other assignment has two \(L_1\) contacts. All other ties may be resolved arbitrarily.

There are \(m\) owners and \(t=h-m\) free high vertices. Let \(Z\) count owned clean components of remainder zero and \(S\) count owned stars. For \(i=0,1,2\), let \(w_i\) count witnesses assigned **two clean components** of which \(i\) have positive remainder. Mixed star assignments are excluded from these \(w_i\).

## 3. Local resources

As working units, take each clean component, each isolated star, and each remaining path individually. Within a star the following local counts are added over its arms unless otherwise indicated. No triple in the definition of these counts uses the central site. On each path or cycle let
\[
 A=\{\text{sites with a free high neighbor}\},\qquad
 V=\{\text{sites adjacent to this unit's owner}\}.
\]
On unowned units use \(V=\varnothing\). Write \(X\) for the number of sites outside \(A\cup V\), and \(d=|A\cap V|\). A site of \(A\cap V\) will be called dual. On an owned clean path only its ends can be dual; on an arm only its outer site can be dual. Let \(T_i\) count incidences to owners of other units and \(f_{2,i}\) count sites with two free contacts. Counting the \(s+b_i\) high incidences gives
\[
 U=T_i+f_{2,i}=X+b_i-d,\qquad
 \sum U\le2m+2t=2h.\tag{2}
\]
Indeed each owner has at most two exterior contacts and the \(f_{2,i}\) sites give a length-two projection on the free vertices.

A triple is a consecutive three-site interval on a path or cycle. Write \(M(B)\) for the maximum number of disjoint triples with both ends in \(B\), and \(M=M(A\cup V)\). We use \(M\) and \(M(B)\) summed over the arms in a star. A marked triple is one with ends in \(A\cup V\). It is a possible **leg** when one end may be taken in \(V\) and the other in \(A\), giving a four-edge path from the owner to a free vertex. Two ends in \(V\) would give a square. In particular any marked triple using a dual site can serve either as a leg or as a path between free vertices. Let \(p_i\) be the maximum number of disjoint possible legs on the unit.

Define \(f\) as the largest available value below.
1. \(M(A)\).
2. On an owned unit, \(M-2\).
3. For any two dual sites, one plus the maximum number of disjoint triples with ends in \(A\) avoiding both sites.
4. On a clean five-site path with dual ends and middle site in \(A\), two.

Then
\[
 \sum f\le2t.\tag{3}
\]
Choose one maximizing option per unit. The first uses free terminals. In the second, add the owner as a terminal and take the \(M\) routes. The third uses a four-edge route through the two dual sites and the owner, plus the disjoint triples indicated. In the fourth, take a three-terminal label on free contacts at sites \(1,3,5\); the outer pair is joined via the owner. All routes are of length four. With \(c\) second options chosen, the projected weight is \(\sum f+2c\) on \(t+c\) terminals. Owners used as interior vertices are distinct and never terminals. This gives (3) by (1).

For the length-eight count let \(g=\min(2,(p_i-1)_+)\), with the following possible improvement on owned paths only. When \(p_i\ge3\), raise \(g\) from two to three if there is a direct free-to-free route on seven consecutive sites and, using sites disjoint from that interval and possibly the owner, a three-terminal label on free vertices with all pair routes of length eight. The basic value two uses three disjoint legs at the owner. Each pair of their free contacts is joined by an eight-edge path via that owner. Similarly two disjoint legs give weight one. The improvement uses two labels of total weight three. Across units all these interiors are disjoint, hence \(\sum g\le2t\) by (1). We will use a possible *additional* unit of weight across two assignments to one witness, under explicit conditions in Section 6.

The elementary inequalities used below are
\[
 M\ge k-X,\qquad f+g\ge M-1.\tag{4}
\]
Here \(k,X\) are summed over arms for a star. For the first, pack \(k\) triples, then discard triples with unmarked endpoints. For the second, if \(g=0\) at most one triple in a marked packing can be a leg, so \(f\ge M-1\). Otherwise \(f\ge M-2\) on an owned unit. When unowned \(M=f\). If \(d\ge2\) and \(g=0\) we even have \(f\ge M\), by option three since every nonleg marked triple avoids dual sites.

## 4. The local path estimate

We need two packing facts. In \(3k+1\) sites a prescribed site can always be avoided as an endpoint of \(k\) disjoint triples. Number sites from one. For residue one modulo three leave it uncovered. For residue two put the hole last, and for residue zero put it first, making the chosen site a middle. For \(3k+2\) sites put the last hole at the end and apply this rule to the rest. On a cycle of positive remainder any site can be left uncovered by rotation.

In \(3k+2\) sites, two **nonadjacent** sites \(i<j\) may simultaneously be avoided as endpoints. If some \(p\equiv1\bmod3\) satisfies \(i\le p<j\), split after \(p\) and apply the single-site rule to both pieces. Otherwise \(i\equiv2\bmod3,\ j=i+2\). Pack from the first site through \(j-1\), leave \(j\) uncovered and pack the suffix.

For an owned clean path we now prove
\[
 U+f+g\ \ge\ k+\mathbf1_{r=2}.\tag{5}
\]
For \(r=0,1\), (4) and \(U=X+2-d\) suffice unless \(d=2\). In this case \(U=X\). When \(g=0\) we have \(f\ge M\); when \(g\ge2\) we have \(f+g\ge M\). Suppose \(g=1\). If \(r=1\) and \(X>0\), avoiding one unmarked site as an endpoint gives \(M\ge k-X+1\). Otherwise, if a packing of \(k\) triples has a marked end triple, it supplies a leg that can also be used as a free-to-free route. At most one further triple can be a leg. Thus \(f\ge k-X-1\), as needed. Such a packing exists when \(r=1,\ X=0\) and also when \(r=0\) unless both sites \(3,s-2\) are unmarked. In this last case \(s=3\) is impossible because two dual ends at gap two give a square. For \(s=6\), \(X\ge2=k\) suffices. For \(s\ge9\) take triples \(2,3,4\) and \(s-3,s-2,s-1\), and pack the interval between them, obtaining \(k-1\) triples. The two known unmarked sites are middles, so \(M\ge k-1-(X-2)\), again enough.

It remains to handle \(r=2\). The target is \(k+1\).

* If \(d=0\), use (4). If \(d=1\) and \(X>0\), avoid one unmarked endpoint to get \(M\ge k-X+1\). For \(d=1,\ X=0\) we need \(f+g\ge k\). This is immediate for \(k=0\) or \(g\ge2\). Otherwise take a full packing from the dual end. The first triple can be used either as a free-to-free route or a leg. Thus at most \(g\) of the chosen triples lack free ends on both sides.
* Suppose \(d=2,\ X>0\). If \(g=0\) or \(g\ge2\), use \(f+g\ge M\) and \(M\ge k-X+1\). If \(g=1\), we need \(f\ge k-X\). For \(s\le5\) option three suffices. With two nonadjacent unmarked sites the two-site rule gives \(M\ge k-X+2\), sufficient by (4). Otherwise there is just one unmarked site or an adjacent pair. Since \(s\ge8\), one of sites \(3,s-2\) is marked. Take that end triple, which can serve as either a leg or a free-to-free route. In the remaining \(3(k-1)+2\) sites take \(k-1\) triples avoiding one unmarked endpoint if any remain. Discard at most \(X-1\) triples. Of the at least \(k-X+1\) marked triples at most one lacks free contacts at both ends, as required.

### Both ends dual, every site marked

Here \(d=2,\ X=0\). At order two use option three. At order five use option four since the central site cannot contact the owner. At \(s\ge8\), both end triples are possible legs and also free-to-free routes. They can be taken in a packing of \(k\). Thus \(g\ge1\), and if \(g=1\) every triple in this packing has free contacts at both ends, giving \(f\ge k\). For \(g\ge3\) use \(f\ge k-2\). If \(s=8,11\), the two end triples alone give \(f\ge k-1\), sufficient when \(g=2\).

We prove \(f\ge k-1\) also for \(g=2,\ s\ge14\). Both end intervals of seven sites give direct free-to-free eight-edge routes: site 7 is in \(A\) since two owner contacts at gap six would give an octagon, and likewise at the other end. Therefore neither end interval can support a three-terminal label of length eight within itself and the owner. Also, the suffix after the first seven sites cannot contain three disjoint legs, and similarly under reversal. Otherwise the improvement to \(g=3\) would apply.

If the first seven sites contain two disjoint triples with both endpoints in \(A\), pack them and use \(k-2\) triples in the suffix of length \(3(k-2)+1\), starting at the dual end. At most two of the latter are legs, and the end triple can serve both ways. Hence at least \(k-3\) of them have free ends, giving \(f\ge k-1\). The reversed argument applies to the other end.

Suppose neither interval has two such triples. Write \(!\) for a dual site, \(F\) for a site in \(A\) only and \(O\) for one in \(V\) only. The first seven sites must be
\[
          !\,F\,F\,O\,O\,F\,F.
\]
Indeed \(1,3,7\) are in \(A\). To prevent a second free triple at \(5,6,7\), site 5 must be \(O\). One of \(4,6\) must be \(O\) for the same reason and both cannot be \(O\). If 6 were \(O\), sites \(3,4,7\) would support a three-terminal label of length eight. For the pairs \((3,4),(3,7),(4,7)\), run from the first site along the interval to the first listed owner contact, through the owner, and from the second contact to the second site. The ordered contact pairs are respectively \((1,6),(1,5),(1,6)\). The two disjoint rail intervals in each route have total length four, to which the two owner edges and two free contacts add four. Hence 4 is \(O\), forcing 2 to be \(F\). The other end has the reversed pattern.

At \(s=14\), owner contacts 4 and 10 now give an octagon. At \(s\ge17\), the middle interval \(8,\ldots,s-7\) cannot contain a leg: two disjoint legs already occur in the final seven sites, and the first seven give a separate direct eight-edge route. At \(s=17\), sites 8 and 10 are therefore both \(F\). The four triples starting at \(1,6,10,15\) give \(f\ge4=k-1\). For \(s\ge20\) each site in the middle interval has a partner at gap two within it. Thus all are \(F\), as any owner contact would yield a leg. All sites from 6 through \(s-5\) are now in \(A\). They give \(k-3\) triples in addition to the two end triples. This completes (5).

## 5. Remainders and isolated stars

Reserve one uncovered end adjacent to \(L_0\) for every positive-remainder path touching \(L_0\). This is possible in a packing of \(k\) triples. Assign the reserved end to one neighboring site \(z\in L_0\). If \(j_z\) ends are assigned to \(z\), put \(k'_z=(j_z-1)_+\), \(k'=\sum k'_z\). Here and below the assignment of ends is fixed. It need not constrain any other local packing.

For each unit evaluate the expression
\[
 P=\sum_{\text{paths or cycles in unit}}(k+r+b_i-U)-f-g.
\]
On an unowned path or cycle \(P=k+r-X-M(A)\le r\) by (4). If \(r>0\) and \(X>0\), avoiding one unmarked site gives the strict saving \(P\le r-1\). On an owned clean path, (5) gives \(P\le3\), improved to two at remainder zero. On an owned cycle (4) gives \(P\le r+1\), also sufficient.

At a site \(z\) outside any isolated star, the assigned paths therefore contribute at most \(2j_z-2k'_z\le2\) to the sum of \(P\) after deducting \(2k'_z\). Zero-remainder paths outside the stars and not clean contribute at most zero. On an unowned star the same bound \(P-2k'_z\le2\) holds by summing the separate arm bounds, as \(V=\varnothing,\ f=M(A),\ g=0\). Call an unowned star **tight** if equality holds. Every positive-remainder arm in a tight star has remainder two and every site on it is in \(A\). Also there is at least one such arm. Let \(N\) count the unowned stars that are not tight; each saves at least one.

For an owned star we have
\[
 P-2k'_z\le5.\tag{6}
\]
Indeed, with \(d,X,k,r\) added over its three arms, the expression equals \(k+r-X+d-f-g-2k'_z\). Here \(r-2k'_z\le2\), \(d\le3\), and \(f+g\ge k-X-1\). Only \(d=3,\ r-2k'_z=2,\ g\le1\) needs attention. In this case we require \(f+g\ge k-X\). All outer ends are dual. Choose a base packing on each arm starting at the outer end and discard triples with unmarked endpoints. If any marked end triple remains, it can serve as a leg or a free-to-free path. Of the surviving triples at most \(g\) are then unavailable as free-to-free paths. Otherwise none of the retained triples uses an outer site. At most \(g+1\) are unavailable as free-to-free paths, and option three supplies an extra route using two outer sites. This proves (6).

## 6. Repeated witnesses and resource recovery

Let \(w_*\) count witnesses assigned one clean positive-remainder component and one tight star. Consider the \(w_2+w_1+w_*\) witnesses. Call one **exceptional** if one assignment is a remainder-one clean path on which it contacts both \(L_2\) sites, and both contacts on its other assignment belong to \(L_1\). The designated owner choice made in Section 2 ensures it owns the specified path. Let \(c\) count these exceptions.

### First packing and spoke replacement

Use the \(K\) base triples and the reserved ends from Section 5. A site of \(L_0\) receiving two or three ends supports a label on their high contacts, with length-four routes through that site and the respective two ends. Its weight is \(k'_z\). Each base triple also gives a two-terminal label at length four. The label interiors are disjoint. Put
\[
 y=2h-K-k'\ge0,\qquad \sigma=x+2y-2w_2.
\]
For the considered repeated witnesses make the following choices. On a positive clean assignment, protect one \(L_1\) contact from being a triple endpoint if there is any. If both contacts are \(L_2\) and the path has remainder two, leave both ends unused. On a tight star choose free contacts on positive-remainder arms. At \(L_2\) sites avoid the considered repeated witnesses as terminals of the length-four projection. These choices are compatible: each such witness spends all its contacts on its assigned units, each unit is assigned once, and a free vertex is never a repeated witness. In particular no considered repeated witness appears in a three-terminal label.

Let \(d_E,d_F\) be the numbers of two-edge and four-edge labels incident to one such witness, where the two-edge labels are all \(L_2\) paths. If it has \(i\) contacts in \(L_2\) on one assignment, the contribution to \(d_E\) is \(i\). Its contribution to \(d_F\) is at most one for \(i=0\) and zero otherwise on a clean positive assignment. On a clean zero assignment or tight star it is at most \(2-i\). Therefore \(d_E+2d_F\le4\) on the \(w_2\) vertices. Removing these in both projections, then using (1), gives \(b+2(K+k')+2w_2\le6h\), i.e. \(\sigma\ge0\).

We also have
\[
 x+y\ge w_1+2w_2+w_*-c.\tag{7}
\]
In the two-edge projection delete the considered witnesses with \(d_E<2\); this charges at least \(\sum (2-d_E)_+\) to \(x\). In the four-edge projection delete those with \(d_F<2\) and the following additional centers if not already deleted. Whenever one assignment uses both \(L_2\) contacts on a positive-remainder-two clean path and both contacts in the other assignment are \(L_1\), use the repeated witness as a center. It has \(d_F\le2\). Add one four-edge path through that center and its two unused end sites between the other high neighbors of those sites. The new terminals survive deletion, since no other considered repeated witness can meet either assigned path. The interiors are unused and disjoint across centers. Thus \(y\) pays at least \(\sum (2-d_F)_+\) plus one per such center.

For a \(w_2\) vertex the two deficits sum to at least two except possibly when the two \(L_2\) contact counts are 2 and 0, when they give at least one. For a \(w_1\) or \(w_*\) vertex they sum to at least one except possibly when its positive clean assignment has both \(L_2\) contacts and the other has none. In each short case the additional center pays the missing unit unless the witness is exceptional. This proves (7).

### Cost of the exceptions

Each of the \(c\) exceptional witnesses gives one further saving beyond the estimates in Section 5.

* If the partner of the owned path has positive clean remainder, its two witness contacts are \(L_1\) sites outside \(A\). Thus \(X>0\) on that unowned component and the strict saving in Section 5 applies.
* Otherwise the partner is a zero-remainder clean component or a tight star. If it already saves a unit beyond its unowned estimate, use that unit. In the remaining case the two \(L_1\) contacts to the witness are unmarked sites on zero-remainder paths or cycles. In a tight star this follows since every positive arm is entirely in \(A\). On each relevant zero-remainder piece equality means \(M(A)=k-X\). In a packing of \(k\) triples each unmarked site must be an endpoint and no two can be endpoints of the same triple; otherwise more than \(k-X\) triples would have both ends in \(A\). Hence the two contacts supply two disjoint four-edge legs from this witness to free terminals.
* In the latter case use those legs to increase the weight in the **length-eight projection** by one, as follows. On the owned path the only owner contacts are its ends, so its original leg count is at most two. It used at most one unit of length-eight weight. With two additional legs the new set supports weight at least one more, using a two- or three-terminal label via the owner. These additional interiors belong to its unowned partner, which had no length-eight allocation, and are disjoint across the exceptional witnesses.

If savings from larger labels are used, \(\sum g\) for the original choices is smaller than \(2t\) by at least the number of such savings. Each exception is therefore paid for once, either by lower \(P\) or by unused length-eight budget.

## 7. Counting the free vertices and summing

There are exactly \(w_2\) unowned clean components of positive remainder, each costing at most two. All owned units cost at most three per owner, with a saving of one per owned clean zero-remainder component and an allowance of two extra per owned star already included in the \(2a\) budget. Incorporating Section 6's savings, we obtain
\[
 \sum (P+g)-2k'\ \le\ 3m-Z+2a+2w_2-N-c+2t.
\]
By definition of \(P\) and \(n=h+a+\sum(3k+r)\), equations (2) and (3) give
\[
 \begin{aligned}
 n &= h+a+2(K+k')-b+\sum U+\sum f+\sum(P+g)-2k'\\
 &\le 8h+3a+2x+t-Z-\sigma-c-N.\tag{8}
 \end{aligned}
\]
Here \(2(K+k')=6h-b-2w_2-\sigma\) and \(m+t=h\).

Let \(z_1\) count the paths having exactly one link to \(L_0\), and \(B\) count all isolated stars. Counting \(L_2\) sites, the number of clean paths is exactly \(h-x/2-z_1/2\). The total number of clean components is \(m-S+w_0+w_1+w_2\), since under the owner priority rule an unowned clean component requires two clean assignments to its witness. Therefore
\[
 t\le x/2+z_1/2-S+w_0+w_1+w_2.
\]
Use \(w_1+w_2-c\le x+y-w_2-w_*=(x+\sigma)/2-w_*\) from (7) in (8). We get
\[
 n\le 8h+3a+3x-\sigma/2+z_1/2-S-(Z-w_0)-w_*-N.\tag{9}
\]

Every vertex in \(L_0\) has at most two links to paths counted by \(z_1\) unless it is an isolated star center. Thus \(z_1\le 2a+B\). Furthermore
\[
 B\le2S+(Z-w_0)+w_*+N.
\]
Indeed each owned star accounts for itself and at most one other star assigned to that witness. A remaining unowned star is either among the \(N\) nontight ones, or tight with a witness owning a clean component. Positive clean owners of this type are counted by \(w_*\). At most \(Z-w_0\) zero-remainder owners are available, since \(w_0\) of them are already assigned two clean components. This proves the last bound. Substitution into (9) proves
\[
 n\le8h+4a+3x-\sigma/2=8q-x-\sigma/2.
\]
The three projections used throughout have separate terminal sets and packings. No step requires a bound on host order, a defect-minimum comparison, or an unproved claim about cubic graphs.
