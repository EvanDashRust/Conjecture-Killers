# Four prices force near-total long displacements at almost the full scale

2 January 2027 UTC. A different arithmetic test extends the short-exit part of [the signed modulus theorem](radial_affordable_modulus.md) to every \(B=m^{1-\epsilon}\) and beyond. It uses two differences of prices on the **same** window. Only one genuine price is used at each window. The conclusion is a separation of different differences, without a claim of a common modulus at these larger scales.

## 1. Statement

Use [the physical low-price setting](radial_affordable_modulus.md#1-statement), with X, U, P, m and k as there, the [one reserve](radial_affordable_modulus.md#2-one-reserve-and-a-flank-of-p), and the short wave at \(R=\lceil C_{g_0}s\ln(2n)\rceil\). There is no need for uneven interpolation in this argument. In particular U is full with two actual exterior neighbors and a true bypass. Its set of proper terminal prices through \(2m\) lacks an interval of width k. Take any sufficiently large fixed integer \(g_0\) and integers B satisfying
\[
                   R=o(B),\qquad k B\ln(2m)=o(m).
                                                               \tag{1}
\]
For example \(B=\lfloor m/\big((k+1)\ln^2(2m)\big)\rfloor\) is allowed. This is \(m^{1-o(1)}\) at polynomial m with the subpower inputs there.

There is a consecutive interval I of \(\Omega_{g_0}(m)\) P sites missing both terminals, with the following exceptions.

* Mark \(O(k\ln(2m))\) intervals of at most B edges on P. Call them excluded intervals. The B-collars of their sites and the interval ends cost \(o(m)\) P positions.
* Delete a set Y **entirely off P**, of order \(O(kR\ln(2m))=n^{o(1)}\). One may arrange Y on \(O_{g_0}(k\ln(2m))\) simple paths off P, allowing single vertices. A stronger price test described below does not require this path-count property.

Consider a subinterval J of at most B edges in I missing the excluded intervals. Test lengths of simple replacements of J at cost at most \(2B\) avoiding Y and P outside J. For the path-count version require that the open sites off P used by one replacement lie on at most two excursions of that path between successive P visits, each excursion of length at most R. This includes a single P ear with P flanks, and a reversal using two ears. The unchanged segment is allowed. Write S for the tested list of prices or equivalently for the savings from the original price, with negative savings allowed. Then
\[
               \boxed{\quad u,v\in S-S\quad\Longrightarrow\quad
                         u=v\ \text{or}\ |u-v|>g_0 .\quad}       \tag{2}
\]
Alternatively, allowing \(|Y|=O(R+kB\ln(2m))=o(m)\) and dropping the path-count restriction, one may test all simple replacements with no excursion limit.

In either version we have the following geometric conclusions.

1. For each x of I beyond the B-collars and **any** component W of \(X-(V(P)\cup Y)\) seeing x, there is a path through W from x to a site of Y or a P site of displacement greater than \(\lfloor B/2\rfloor\), of cost at most R and with nonempty open part in W. Nothing bounds the unrestricted through prices inside W.
2. At all but \(O(|I|/g_0)+o(m)\) positions of I there is a short exit of this kind, now allowing also a single chord or direct edge to Y. The constant of the first loss is absolute. The positions have no prescribed separation and their witnesses need not be disjoint. In particular no simultaneous price assertion is made for this entire list.

## 2. Paying for two differences at one of many independent windows

Keep the adjustable reserve of [the earlier proof §2](radial_affordable_modulus.md#2-one-reserve-and-a-flank-of-p) and take I strictly inside the unchanged flank there. Put the open reserve sites off P into Y. There are at most R of them, covered by the open portions of \(g_0+1\) witness paths.

A failure of (2) gives a subinterval of at most B edges and four true price choices on it, allowing repetitions. Write \(u_i,v_i\) for the two corresponding differences of lengths, so
\[
                       1\le |u_i-v_i|\le g_0.
\]
Include the entire original closed interval and all four witness paths in a support of \(O(B)\) sites. Such supports, if mutually vertex-disjoint and away from the initial reserve, are independently usable with that reserve. No witness leaves U, since a terminal would then be visited. On each window choose one path only.

Put \(l=\lceil10\log_2(2m)\rceil\). From l such disjoint supports we can produce a **single pair of choices** whose prices differ by a positive integer at most \(g_0\). The \(2^l\) subset sums of the \(u_i\) are in a range of size at most \(4Bl+1\). Two subsets have the same sum. Subtracting gives a relation
\[
                         \sum_i e_i u_i=0,\qquad
           e_i\in\{-1,0,1\},\qquad e_j\ne0\text{ for some }j.
\]
Instead of \(u_j\), use \(v_j\) in this relation. The new sum has absolute value in \([1,g_0]\). For each nonzero coefficient use the two witnessing choices of that one difference in the indicated order, reversing for a negative coefficient. For a zero coefficient make one fixed choice on both sides. This realizes the two prices on the same group of l disjoint windows. In particular the paths witnessing \(u_j\) and \(v_j\) were never used together.

There cannot be \(kl\) disjoint failures of (2). Split them into k groups as above. Starting with the reserve interval of width \(g_0\), adding either of the two grouped prices always gives overlapping intervals, extending the width by at least one. All choices are simultaneously usable on one proper terminal path. Its cost is at most \(m+R+2Bkl<2m\) by (1). This contradicts the denial.

Take a maximal packing of disjoint failures. Include their intervals in the excluded list and all their off-P sites in Y. This proves the bounds and the surviving statement (2). For the small-Y variant, each discarded support contributes at most eight complete paths off P by the two-excursion restriction. Each has at most R vertices. Thus the off-P cost of a support is \(O(R)\) even for a window of length comparable to B. Within one support they can intersect, but supports from different packing members are disjoint. Only the bounded original reserve is extra.

## 3. Exits from a whole component without a common modulus

Use a clean window C of radius \(\lfloor B/2\rfloor\) at x. Every proper W ear of cost at most R between two C sites gives a tested price on the **whole** window by adjoining both P flanks. Its saving is the tip displacement less the ear price. The resulting cost is at most \(B+R\le2B\). Thus two unit-separated ear prices at the same tips contradict (2), by taking one difference equal to zero.

Use the [open wave](radial_affordable_modulus.md#4-every-incident-component-gives-an-exit) with all P and Y sites as labels. If no required exit exists, all its used labels through budget \(R/2\) lie in C since each can be reached from x through W. We check the only change needed in the tripod step. Suppose three of those labels have feet in one ordinary ball of radius \(2l_0\), where \(8l_0+4<g_0\) and \(l_0\) is the fixed constant used for the local network argument. Append the three incidences to a shortest-path tree as there, taking the labels a,b,c in P order. The three pairwise prices \(p_{ab},p_{bc},p_{ac}\) in that tree cost at most \(4l_0+2\) and have their open portions in W. For their savings \(d_{ij}\) on C,
\[
                d_{ac}-d_{bc}-d_{ab}
                     =p_{ab}+p_{bc}-p_{ac}\in [1,8l_0+4].
\]
This is twice the positive middle leg. But \(d_{ac}-d_{bc}\) and \(d_{ab}-0\) are both in \(S-S\), violating (2). The same argument applies to the whole tree at small saturation by choosing \(g_0\) above twice the fixed small order there.

Consequently the same label bound \(2+2v/l_0\) holds at v open sites, using the disjoint \(l_0\)-balls. The round growth and strict-order comparisons in the cited wave are unchanged. A bounded private network in that wave gives a unit change at fixed tips. Small saturation gives a two-contact full W with a unit change by the strict comparison. Either contradicts (2). This proves the first exit assertion.

## 4. Counting chords from the separation of differences

Take any J under (2) of b edges. Every chord \((x,y)\), \(x<y\), gives the saving \(p=y-x-1\in S\). In particular \(p>g_0\). For interlacing chords \((a,c),(a',c')\) with \(a<a'<c<c'\), let
\[
     p=c-a-1,\qquad p'=c'-a'-1,\qquad
                        w=(a'-a)+(c'-c)-2.
\]
All three are in S. For w use the first chord, the reversed P portion from c to \(a'\), and the second chord, with the unchanged flanks. It costs at most b. We have
\[
                       w-p'+p=2(a'-a-1).                       \tag{3}
\]
In particular for two such left tips at distance between 2 and \(1+g_0/2\), this contradicts (2) applied to \(w-p'\) and \(0-p\).

Count **distinct** left tips by choosing one representative chord from each. Separate the two parities of the left tips and work within one parity. Subdivide J into consecutive bins of \(\lfloor g_0/2\rfloor\) sites. Within a bin the chosen chords are nested in order of increasing left tip. Indeed each length exceeds the bin width and (3) excludes any interlacing. The right tips are weakly decreasing.

Suppose two such chords of one bin interlace the same earlier chord, in both cases with this earlier chord first. Subtract (3) at these two crossings. With \(p_1,p_2\) the savings of the later two chords and \(w_1,w_2\) the corresponding reversal savings, their left tips \(x_1<x_2\) satisfy
\[
                  (w_2-w_1)-(p_2-p_1)=2(x_2-x_1).
\]
The right hand side lies in \([1,g_0]\), contrary to (2). But **any** chord in that bin except its first, if interlaced by an earlier chord, would have exactly such a common predecessor with the first one. The earlier chord must start outside the bin by noninterlacing inside it. Its right tip lies strictly between the two tips of the tested chord, hence also strictly between the two tips of the first chord.

Delete the first chord of each bin in this parity. All remaining representatives are noninterlacing. Their intervals of P edges form a laminar forest. Leaves have length greater than \(g_0\), and a unary parent has more than \(g_0\) edges outside its child, by applying (2) to the two distinct single-chord savings and zero. This costs disjoint edges, with fewer branching intervals than leaves. Thus at most \(2b/g_0\) representatives remain. Including the first chord per bin and both parities proves \(O(1+b/g_0)\) distinct left tips. Reflecting the argument gives the same count of right tips. When b is smaller than \(g_0\) there is no chord.

As in [the last covering step](radial_affordable_modulus.md#5-the-number-of-short-chords), take unions of two successive groups of \(\lfloor B/2\rfloor\) sites in I. These cover every chord of displacement at most \(\lfloor B/2\rfloor\) with both tips on I. Unions hitting any excluded interval cost \(O(klB)=o(m)\) sites in total. Elsewhere the tip bound just proved costs \(O(|I|/g_0)\) affected sites. Every remaining station has a third incidence by fullness. It is a longer chord, a direct edge to Y or an incidence of a component covered in §3. This proves the second exit assertion.

## 5. Scope

The long displacement is obtained for short genuine witnesses at almost all positions **inside one macroscopic flank**. A chord or a path to a remote position is one possible exit. The alternative of an exit to Y remains, even at \(B=m^{1-o(1)}\). The actual labels themselves are only \(n^{o(1)}\) in number in the small-Y version. Thus this alternative allows a genuinely concentrated collection of short approaches to a small set at a displacement test of nearly full scale. No permission to identify the labels of one such path or traverse it several times has been used.

[The four-price regression](radial_four_check.py) and [receipt](radial_four_check.txt) test grouped normalized interpolation, isolated signed deviations, tripod identities, chord reversals and laminar representatives. They check finite steps only.
