# Pass 830 — Broken Chain: a uniform upper-price bound from lower cutoff and remaining headroom

**Status: a new explicit graph-independent terminal-price inequality.** This pass changes from the active cycle to the entire selected upper terminal path. It avoids leaving a fixed-strip-return component outside the accounting. A real powered-ear projection, together with a new contact-window bound and a count of noncrossing powered intervals, gives an absolute upper-price bound in terms of the lower adjacent price a and the total price tail W above the gap. It includes all degrees and all contact multiplicities, and uses vertex minimality and exact geometry only. For an actual top gap the bound simplifies to O(a log a), with no assumption about the common fixed strips. It is not an absolute series-class ceiling, because a and W in the surviving receiver may grow.

## 1. Actual upper path and short contact windows

Let G be an actual physical receiver in the maximal series ring of the true vertex-minimal one-defect dyadic-free graph H, order N. Thus G has order strictly below N, full interior degree except possibly the original q, and only two exterior incidences at its distinct actual ports. Let a<b be adjacent attained terminal prices, g=b-a. As before choose the minimum active cycle size M crossing exchange (and c-minimum for definiteness). Its upper full terminal path Q has actual price B=c+L. Set

\[
 S=B-b,\quad T=P-B,\quad W=S+T=P-b,\quad
 H_0=(M+B-a)/2=L-\Delta/2,\quad h=\lceil H_0\rceil ,
\]
where P is the true maximum terminal price of G and Delta=a-(c+l). In particular S,T,W are nonnegative integers. H_0 is a price threshold, not the host graph.

Index all B+1 actual vertices of Q by their distance in edges from the starting terminal. For a component Z of G-V(Q), its contact set is the distinct actual Q vertices with a neighbor in Z. Every such component has at least two contacts (otherwise one actual vertex disconnects H). A clean passage goes between two distinct contacts with its open interior in Z. If its price is r and its span along Q is s_0, replacement of that actual segment gives a simple terminal path of price B-s_0+r.

If this replacement reaches price at most a, it is a genuine elementary crossing with the original Q. Thus s_0-r≥B-a and s_0+r≥M, forcing s_0≥H_0. For every shorter contact span there is no such crossing, so its price must lie on the upper side of the gap, and the actual maximum P gives

\[
       \boxed{s_0-S\le r\le s_0+T\qquad(s_0<H_0).}             \tag{1}
\]

This applies to the **whole** Q, including the common terminal strips and also the off-Q component which contains the lower active track. No relative isometry of the whole Q is assumed.

## 2. Finite contact count in a short window when the remaining price tail is fixed

Let an interval of Q have span strictly less than H_0, and consider the contacts of **one** fixed component Z in it. If there are at least two, choose its first and last contacts, coordinates i_0,i_1 with span s=i_1-i_0. Choose any actual clean path R between them, length p. By (1), s-S≤p≤s+T.

For each intermediate contact j choose a path from j into Z to its first meeting with R. This can be chosen simple with open interior in Z missing R and the entire Q, and ends at an interior site of R. Write r≥1 for its length, z for the coordinate of its R end measured along R from i_0. The two concatenations to the extreme contact sites are clean actual paths. Apply (1) to their prices r+z and r+p-z. Adding the two upper inequalities and using p≥s-S gives

\[
 r\le R_0:=\lfloor T+S/2\rfloor,\qquad
 -S-r\le z-(j-i_0)\le T-r.                                   \tag{2}
\]

Classify the intermediate contacts by two integers (r,z-(j-i_0)). For fixed r there are at most W+1 colors for the second coordinate. Take one color. If two contacts of that color have coordinate separation exceeding 2r+S, their chosen connectors have disjoint interiors; otherwise the common meeting gives a clean path of price at most 2r, less than their lower bound in (1). Their R ends are distinct and ordered exactly as those contacts along Q, because the offsets are identical.

Select greedily from this color, in increasing contact order, requiring separation strictly greater than 2r+S. Every selected contact accounts for at most 2r+S+1 contact positions. Pair successive selected contacts, and replace their disjoint intervening Q segments by the two connectors and the corresponding R segments. These are genuinely independent detours: connectors are pairwise disjoint with open interiors missing R and Q; their R endpoints are in the same order as the Q contacts; the nonoverlapping R and Q intervals concatenate simply. Each detour increases the full Q path by exactly 2r. Thus if m contacts of this color were selected, 2r floor(m/2)≤T. In particular m≤T+1.

Summing over colors and counting the two extreme contacts proves a universal contact bound for this component in this window:

\[
 \boxed{K_{S,T}=2+(T+1)(W+1)R_0(R_0+S+2).}                 \tag{3}
\]

It is also valid when there are fewer than two contacts. There was no restriction on the component size or its relative metric away from Q. At a genuine top gap S=T=0 it simply gives two contacts per window, recovering the tree rigidity in a different form.

Partition all the Q vertices into chunks of at most h consecutive sites, each with span ≤h-1<H_0. Every off-Q component therefore has at most

\[
                   \boxed{K_B=K_{S,T}\lceil(B+1)/h\rceil}    \tag{4}
\]
distinct Q contacts. This includes the sole possible exceptional component containing q, and the component containing the entire old lower track, if that track has interior sites. This is a finite-headroom contact bound, not a degree bound.

## 3. Every ordinary off-path component supplies a real powered passage

For a component Z containing no original q, fold all its Q contacts into one fresh common center, retaining its actual interiors and their original incidences, and no Q edges. All those interior degrees are full in H (they are internal to G); there are at least two distinct contacts. If there is a duplicate edge on folding, two different actual contacts share an interior neighbor, supplying a clean passage of price two. Otherwise the folded graph is simple, the center has degree at least two, all other degrees at least three, and it has |Z|+1<N sites. By true vertex minimality it has a dyadic cycle. That cycle must traverse the center; opening it lifts to a clean passage between two distinct original Q contacts, since equal original labels would already give the same dyadic cycle in H. Its price is a power of two at least four. Thus in either case the body supplies an actual powered clean passage of price p≥2.

The span s_0 of any such selected passage is not equal to its price p, since equality plus the real Q segment would give a forbidden 2p-cycle. Choose just one powered passage per ordinary component. All choices have private interiors, and every chord of Q will be charged separately. This incorporates the useful equal-price projection idea from the parallel audit, now using the entire upper path.

## 4. Crossing powered passages concentrate in two end zones

If the selected powered passage produces a price at most a upon replacement in Q, the elementary crossing cycle has size s_0+p≥M and saving s_0-p≥B-a. Hence its span is at least H_0. Its endpoints must lie in the two zones at coordinates at most B-H_0 from the two ends of Q. Let Z_0 be the total number of distinct sites in those zones; a safe bound is

\[
          Z_0\le2(\lfloor B-H_0\rfloor+1)
               \le 2a+S .                                    \tag{5}
\]

Indeed M≥g+2, H_0=(M+g+S)/2≥g+1+S/2 and B=a+g+S. Also p≤a, since the replacement gives a real terminal path of price at most a and the rest of the path has nonnegative length. More precisely p≥M-B, but we do not need this refinement.

For each fixed power p≤a, project the chosen crossing passages of price p onto the common real end-zone labels as edges of an ordinary simple graph. Parallel edges would lift to a physical 2p-cycle, impossible. A projection cycle of dyadic edge count lifts to a physical cycle of length that count times p, also dyadic, since the real chosen passages lie in distinct open components and the cycle visits distinct boundary labels. The projection is therefore simple and dyadic-free, and every subgraph has fewer than N sites. By minimality it is 2-degenerate: otherwise a nonempty subgraph of minimum degree at least three gives a smaller no-defect witness. It has at most 2Z_0 edges. Summing over possible powers shows that at most

\[
                           2Z_0\lfloor\log_2 a\rfloor          \tag{6}
\]
ordinary off-Q components can use a crossing powered passage. This does not assume that different passages select the same power.

## 5. Noncrossing powered passages also have a uniform count per price scale

Assume g>S (in the intended large-gap application we shall take g>W). Every other chosen powered passage gives a full terminal price at least b. Its span s lies in [p-T,p+S], and p-s is nonzero. Consider the intervals on Q formed by these selected passages of one fixed power p. Distinct chosen passages with the same endpoints are impossible (they would make a 2p-cycle), so the ordered endpoint pairs at each price are distinct.

First split by the sign of p-s. Any vertex-disjoint family of lengthening intervals has size at most T: replacing all of them gives a real path with an increase of at least one per interval. Any vertex-disjoint family of shortening intervals has size at most S. Indeed if its total savings were greater than S, take an initial subfamily up to first exceeding S. Each saving is at most S, so the total lies in (S,2S]. Since g>S it is strictly less than S+g=B-a; the replacement path's price is then strictly between a and b, impossible. These joint choices use real distinct components, disjoint segments, and no assumed parity or alignment.

Second, for two interleaved intervals i<k<j<q, use the first powered passage i-to-j, the backward Q segment j-to-k, and the second passage k-to-q, all between the original prefix to i and suffix from q. This is an actual simple terminal path. The increase relative to Q is

\[
             (p_1-(j-i))+(p_2-(q-k))+2(j-k)\le T.
\]
Since both deviations are at least -S, their overlap j-k is at most (T+2S)/2≤W. This restriction applies even when the two powers differ, but we use it within a fixed price scale.

For fixed p and sign, spans of intervals differ by at most W. Fix one selected interval [i,j]. Every interval intersecting it is of one of the following types:
* nested in it or containing it: its first coordinate is within W of i, giving at most 2W+1 possibilities, and at most W+1 possible spans;
* crossing to the right (including a mere endpoint touch): its first coordinate is within W of j, giving at most W+1 possibilities and at most W+1 spans;
* crossing to the left: its last coordinate is within W of i, with the same bound.

Equal endpoints or partial equalities are covered by containment or the zero-overlap cases. Because endpoint pairs at a fixed price are distinct, the number of intervals meeting the selected interval is at most (4W+3)(W+1). Take a maximal vertex-disjoint family for each sign. Every other interval meets one of its members, and the size of that family is at most T or S, respectively. Thus the **total** number of noncrossing chosen powered passages per fixed power is at most

\[
                       U_W=W(4W+3)(W+1).                     \tag{7}
\]

This estimate neither counts all powers as one nor assumes a common dyadic for independent modifications. All p are at most P, so the total number of ordinary noncrossing components is at most U_W floor(log_2 P).

## 6. The full upper-path degree bill

Every internal vertex of Q other than the possible q needs either a chord of Q or an incidence to an off-Q component, by its global degree in H (the only receiver exterior incidences are at s,t, its terminal ends).

A chord has price one and span at least two. If its replacement crosses to the lower side at most a, its ends lie in the same end zones by the elementary-cycle bound; all such chords together serve at most Z_0 sites. Otherwise it is a noncrossing shortening, saving at most S, so its span is at most S+1. A vertex-disjoint family of such chords has size at most S by the same joint saving argument (g>S). In a maximal such family, every other chord interval intersects a selected interval; extend each by S+1 in each direction. These cover at most S(3S+4) distinct chord endpoints. This is a site bill, not a bound on chord incidences.

Each off-Q component serves at most K_B distinct sites by (4). All ordinary ones have a chosen crossing or noncrossing power, counted in (6),(7). Overcount the one possible exceptional body and separately one possible q on Q. We obtain the exact inequality

\[
 \boxed{B-1 \le Z_0+S(3S+4)+
 K_B\left(2Z_0\lfloor\log_2 a\rfloor+
             U_W\lfloor\log_2 P\rfloor+1\right)+1.}          \tag{8}
\]

The only non-elementary input is the definition of the true vertex-minimal one-defect graph. No full_third, no_lines, uniform ratio, maximum-degree bound, or quantitative Pass 804 estimate is needed for this bound.

## 7. Two explicit consequences

**Top gap.** Here S=T=W=0, B=P, K_{0,0}=2, U_W=0, Z_0≤2a. If B≥2a+2, then H_0≥B-a+1>(B+1)/2, so K_B≤4. If B<2a+2 the following bound holds trivially. From (8):

\[
              \boxed{P\le 2a(1+8\lfloor\log_2 a\rfloor)+6.}   \tag{9}
\]

This is a genuine absolute upper bound **at fixed lower endpoint a**, including arbitrary fixed strips and arbitrary contact multiplicity. In particular a top gap whose lower endpoint is bounded cannot have arbitrary size. The upper price bound here is not stated as independent of a.

**General bounded tail.** For every adjacent a<b define W=P-b. If g≤W, already P≤a+2W. Otherwise g>W≥S and (8) applies. If B<2(a+W+1), then P≤2(a+W+1)+W. In the remaining case H_0≥B-a+1-S/2>(B+1)/2, so

\[
 K_B\le2K_*,
 \quad K_*=2+2W(W+1)^3,
 \quad Z_*\! =2a+W\ge Z_0 .
\]

Using S(3S+4)+T≤W(3W+5), (8) now gives
\[
 P\le A_0+A_1\log_2 P,
\]
where the explicit constants are
\[
 \begin{split}
 A_0&=Z_*+W(3W+5)+2+2K_*(2Z_*\lfloor\log_2 a\rfloor+1),\\
 A_1&=2K_*U_W .
 \end{split}
\]
Since log_2 P≤2 sqrt(P) for P≥1, an elementary explicit bound is

\[
 \boxed{P\le
  \max\{2(a+W+1)+W,\ 4A_0,\ 16A_1^2\}.}                    \tag{10}
\]

For if P exceeds the last two constants, A_0<P/4 and 2A_1 sqrt(P)<P/2, contradicting the preceding inequality. These are deliberately coarse effective constants. They do not contain N, maximum degree, physical receiver order or any unexplained finite exception.

## 8. Strategic significance and limitation

This passage inequality applies to the actual receivers of Passes 816 and 819. A large-gap receiver with bounded lower price and bounded remaining top-cluster tail is now impossible, even if its common strips and arbitrarily many high-contact bodies were relied on. Moreover for a top gap the entire upper path (not just its middle) forces the stated a-log-a bound. This is a way to pay for long gaps with concrete price quantities rather than just huge vertex order.

The remaining issue is still that both the lower adjacent price a and the tail W can grow in the unabsorbed receivers of the true minimal series ring. Pass 818 bounds their jointly signed top cluster but does not force a or W bounded. Equations (9),(10) are therefore **not** the requested graph-independent series-class ceiling. A next attack should combine the exact subring/shortening witnesses and cheaper substitutions with this price dependence, or strengthen the count so that the lower-price and upper-tail quantities cannot simultaneously pay the absorbed bank surplus.

[Controls](check_pass830.js) enumerate physical gap exchanges, clean passages, contact windows, colored actual connectors, and noncrossing interval banks in synthetic graphs. Ladder fixtures exercise repeated same-color returns, and separate interval families test the exact endpoint-count logic under the overlap restriction. [Receipt](check_pass830.txt). These are physical/arithmetic controls, not a dyadic-free graph census and not a Lean proof of the entire conjecture.
