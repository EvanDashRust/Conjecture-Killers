# The strict-window classification through rounded demand four

31 December 2026 UTC. Written extension of [the four-bivalent result](shared_closure.md), with additional local enumeration. The degree parameter here is [the rounded demand](rounded_demand.md). No bound on the actual maximum degree or number of bivalents is imposed.

## 1. Result

Let G be a finite connected simple graph of minimum degree at least two with
\[
                      c(G)=\sum_x\bigl(2-\lceil d_G(x)/2\rceil\bigr)\le4 .
\]
Suppose G has neither a dyadic cycle nor a cycle with length strictly between \(D/2\) and \(2D/3\) for a power of two D. Then G is a triangle, two disjoint triangles joined by a bridge edge, or two triangles sharing a single site. Conversely these graphs meet all the conditions. The result includes sites of degree five in the analysis. It does not prove a lower bound of three for c on general dyadic-free graphs, where the strict window is permitted.

The proof uses [Vivian 651](https://github.com/EvanDashRust/Conjecture-Killers/blob/680fef98/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-651.md) and the [two-parent argument](shared_closure.md). The main modifications are a possible matching incidence even at a common site, and checking the new coincidences on both parents. The small profiles are computed by [the checker](check_rounded_four.py) with [receipt](check_rounded_four.txt).

## 2. Score and easy reductions

Write \(M=\sum_x\lfloor d_G(x)/2\rfloor\) and r for the cycle rank. Here \(2r= M+2-c(G)\). Use [rounded packing](dyadic_slack_rank.md) with the next powers \(D_i\) and cycle lengths \(m_i\). Put \(\Delta=M-\sum m_i\). By the exclusions each \(3m_i-2D_i\ge1\) and
\[
                      \Delta+\sum_i(3m_i-2D_i)\le c(G)-2\le2.
\]
There is at least one member since \(r>0\). All cases with at most four bivalents are already covered by [the four-bivalent theorem](shared_closure.md).

With just one cycle, either it is spanning with maximum degree three, omits one site with maximum degree three in G, or it is spanning and precisely one site has degree four or five while every other degree is at most three. Thus the only new case has a single site of degree five, \(c=4\), and five bivalents. The length is \(m=4a-1\), \(D=6a-2\) as in the earlier proof, with \(a=1,3,11,43,\ldots\). There are \((m-3)/2\) chords. Omitting two at the degree-five site gives a matching of size \((m-7)/2\), too many for \(m\ge43\) by [Pass 651 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/680fef98/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-651.md). At \(m=11\) every chord has shorter span five so at most two can be at the site; at three the degree is impossible.

With two parents A,B, both gaps equal one and \(c=4\). Each parent has order of the same form \(4a-1\), possibly at different scales. Every site belongs to one or both parents. The common sites have degree four or five, and each private site has degree two or three. Unused edges still form a matching, now allowed on common sites. If h sites have degree five there are \(4+h\) bivalents.

Call the unused edges with both ends on A its extra chords, of number \(l_A\). Define \(l_B\) similarly. A chord between two common sites is counted twice; let \(h_0\) count these. Every other unused edge is a seam between private sites or is counted exactly once. Each common site is a contact on each parent, and each private seam end is a contact on its own parent. Mapping contacts by identity or seam gives a bijection. Write \(u_A,u_B\) for noncontact counts. Then
\[
                 u_A+u_B=4+2l_A+2l_B-2h_0.                       \tag{1}
\]
Indeed the total noncontacts count the bivalents plus all **private** tips of the extra chords. There are \(2(l_A+l_B-h_0)-h\) such tips.

### Unequal lengths

Let the larger parent A have length \(m=4a-1\), the other \(n'\le(m+1)/4\). At most \(n'\) A sites are contacts and \(h\le n'\). Hence
\[
                          2l_A\ge m-2n'-4.
\]
For \(a\ge43\) this contradicts the chord estimate as follows. Every ordinary span lies in \([a+2,(3a-5)/2]\), on \(w=(a-7)/2\) values, and the sole other possible span is \(2a-1\). In each window of \(a+3\) doubled centers [the local rule](shared_closure.md#3-doubled-centers-and-clusters) forces all these matching chords to nest, since two interlacing price-one chords with total gaps two make a square. No two long spans can occur. At \(a=43\) the eighteen-value nested bound of Pass 651 §3 is four. Thus \(l_A\le 5(2m)/(a+3)<38\), short of \((m-2n'-4)/2\ge40.5\). At \(a\ge171\) use the same proof's thirty-two-value bound four. Then \(l_A<8(4\lceil w/32\rceil+1)\le w+40<(m-2n'-4)/2\).

At \(a=11\), \(m=43\), the full circular matching calculation in [shared closure §7](shared_closure.md#7-scope-and-replay-of-the-finite-checks) gives \(2l_A\le8\) using just A and its matching chords, again insufficient. For \(m=11,n'=3\) the disjoint case is in Pass 651. Two or more common sites would force one pair on the 11-cycle to have **both** a chord and a two-edge return through the third triangle site. At two shared sites these are proper and require shorter spans five and one respectively, impossible. At three shared sites all three chords would require pairwise span five, impossible as well. With one common site and any seam, the two triangle arcs and this seam give proper ears of prices two and three on the same pair, requiring spans one and three respectively. Without seams (1) requires four extra chords on the 11-cycle, which carries at most three. This finishes the unequal sizes.

### The smallest equal lengths

Equal disjoint parents are already covered. Intersecting triangles have no possible additional edge at their shared site since all other sites are already adjacent there. On two intersecting 11-cycles the common number \(u=u_A=u_B\) satisfies \(2\le u\le8\), since \(u=2+l_A+l_B-h_0\) and each parent carries at most three matching chords. The direct search of [shared closure §7](shared_closure.md#7-scope-and-replay-of-the-finite-checks) through closure of the two parents and seams, **before** any extra chords, is unchanged. None of those closures with \(2\le u\le8\) survives the forbidden-cycle tests. The assertion is checked explicitly in the new script. No placement rule for the further chords is needed there.

## 3. Equal parents at 43 or more, allowing coincident tips

Use \(m=4a-1,\ a\ge11\). The contact test of [shared closure §2](shared_closure.md#2-consecutive-contacts-on-one-parent) applies without modification to the underlying cycles and seams. For a pair of adjacent contacts on A consider its proper B-ear of length \(p\in\{1,2,3\}\), using the seams at private ends. The shorter B span d is either near, with \((p,d)=(2,1),(3,3)\), or far with
\[
             a+p+1\le d\le (3a-3)/2-p
                    \quad\text{or}\quad
             2a-p\le d\le2a-1 .                                 \tag{2}
\]
Call these far ranges ordinary and long. The extra chords of B also satisfy the far condition at \(p=1\). No two near edges of A meet at a private site, hence a run has length at most two. A two-edge near run is private, shared, private in its three positions.

Take a maximum matching of the far edges of A of size \(v_A\). Put
\[
                             s_A=4u_A+4v_A-m .
\]
Then \(s_A\ge0\) by that same proof. Repeat the test separately in the other direction. On B let \(U_B=2l_B+v_A\) be the weight of the B system, giving each extra chord weight two and every chosen far ear weight one, **even for a price-one ear**. Then
\[
                  s_A+s_B=16+4(U_A+U_B)-8h_0-2m.               \tag{3}
\]

Within either kind (extra chords, or matched ears), all tips are disjoint. A common tip between the two kinds is possible only at a common vertex of the parents. Hence a coincidence costs one chord and one ear of price one or two. Two records cannot have the **same two** tips. For two actual edges this follows by simplicity, and a price-two ear has a private seam tip, which cannot meet an extra chord. No open interiors meet each other or the parent.

Use doubled centers \(c_i=2x_i+d_i\bmod 2m\) from the starts on the shorter arcs. In a pair let h be the shorter center gap, \(b=|d_i-d_j|,\ s=d_i+d_j,\ P=p_i+p_j\). Use the same pair formulas as [shared closure §3](shared_closure.md#3-doubled-centers-and-clusters). In the equality \(h=b>0\) the nested gap test \(b+P\) still applies, using the common tip once. In the equality \(h=s\), use the disjoint test \(m-s+P\) by the same convention. There is no other coincidence. In particular a window of diameter \(a+2\) has the pair rule
\[
         h\le b\text{ or }h\le P,\qquad
                     \max(h,b)+P\text{ not forbidden},          \tag{4}
\]
allowing \(h=b\) only for the mixed coincidence just specified. For \(h>a+2\) the same gap classification and separated-pair implications (5) of the cited proof still hold.

For \(a\ge43\) the ordinary clusters and long clusters defined separately by center distance \(\le a+2\) are therefore again well-defined, with at most six of each. The ordinary diameters are at most \(\max(6,w-1)\) where \(w=(a-7)/2\); the long ones are at most six. Write \(u_i=\min(d-p)\) in ordinary cluster i and \(w_i=(3a-5)/2-u_i\). Its spans use at most \(w_i\le w\) consecutive values. For any two nonconsecutive ordinary clusters, take representatives attaining these minima. Their shorter center gap is at least \(2a+6\), hence
\[
                               w_i+w_j\le(a-11)/2 .              \tag{5}
\]
In the new argument, already among any three clusters some two representatives have gap at least \(2a+6\), unless all three pairwise distances are at most \(2a+5\). This last possibility is impossible since \(3(2a+5)<2m\) and an arc of length \(2a+5\) cannot hold three sites at mutual distance at least \(a+3\).

## 4. Large range and the slack-one rule

For any interval of t span values in one cluster, the weight is at most \(5t/9+4\). The finite calculation checks \(1\le t\le18\), obtaining at most ten at eighteen. Split longer intervals into groups of eighteen and a possible remainder. For a long cluster, all d lie among \(2a-3,2a-2,2a-1\) and the lifted centers have diameter at most six, so the raw three-value bound five applies. Even if a chord meets an ear at one tip, the same pair rule (4) holds there. Thus all long records contribute at most 30.

When \(a\ge683\), for k ordinary clusters with \(4\le k\le6\), summing (5) gives \(\sum w_i\le k(a-11)/4\). At three clusters one pair obeys (5) by §3 and the remaining width is at most w. With at most two clusters use w twice. In all these cases
\[
            U_B\le 30+\max\{\, 5(a-7)/9+12,\
                                         5(a-11)/6+24\,\}
                              < a-9/4 .
\]
This and its reverse contradict (3) since \(m=4a-1\).

At \(a=171,\ m=683\) the six-cluster case needs a separate estimate. With at most five ordinary clusters the same width sums give \(\sum w_i\le200\), so \(U_B\le30+5\cdot200/9+20<162\). Suppose there are six. Choose one representative per cluster. Consecutive gaps have length at least 174 on the circle of circumference 1366. Each two successive gaps total between 348 and 670, hence at least 430 by the separated-pair implication of §3. A gap of at least 336 would raise two of those bounds to 510, giving a sum at least \(2\cdot510+4\cdot430>2732\). Thus every gap is primary, namely between \(172+P\) and \(255-P\) for combined price P of its records, by the pair formulas. This works for **every** choice of representatives.

For three successive representatives and \(h=c_3-c_1\) in circular order, the same three-ear circuit used in (8) below has length
\[
                      \max(h,d_1+d_3)-d_2+p_1+p_2+p_3 .
\]
Indeed the two adjacent pairs interlace, since \(d_i+d_j\ge344+P>255-P\). The three intervals fit in a lift inside one turn since \(h\le506\) and \(d_1+d_3\le508\). A coincidence of the first and third intervals uses the zero gap as below. The length is at most \(2\cdot255-172=338\), since \(d_i+p_i\le255\) and \(d_2-p_2\ge172\). All lengths from 256 through 341 are forbidden, so
\[
                      \max(h,d_1+d_3)+p_1+p_3\le255+d_2-p_2 .
\]
Put \(z_i=\max(d+p),\ \sigma_i=z_i-u_i,\ R_i=\max(c+p)-\min(c-p)\) in one lift of each cluster. Summing separately at the two outside center extremes and at the two outside span maxima with the middle minimum yields
\[
             2732+\sum R_i\le6\cdot255+\sum u_i,\qquad
                     2\sum z_i\le6\cdot255+\sum u_i .
\]
Hence \(2\sum\sigma_i+\sum R_i\le328\). As \(R_i\ge2\), the actual span interval widths in integer values have sum at most \(\sum(\sigma_i-1)\le152\). Indeed every d lies between \(u_i+1\) and \(z_i-1\). Therefore \(U_B\le30+5\cdot152/9+24<139\). Using the worse bound 162 in both directions contradicts (3), since \(16+8\cdot162<1366\).

The following refinement will be used at \(m=43,171\). Suppose for both parents all choices of maximum matching satisfy \(U\le(m-7)/4\). Equivalently the bounds here are respectively **nine and 41**. Then (3) forces \(h_0=0\), \(s_A=s_B=1\), since both slacks are nonnegative integers congruent to one modulo four. In particular both weights must equal the upper bound.

One may now choose both maximum matchings without **any** edge joining two shared vertices. Indeed \(u_A=u_B=2+l_A+l_B-h_0\ge2\). In a gap of L successive contacts between noncontacts, let v be its far-edge matching count. The contribution \(4v+3-L\) to slack is three at \(L=0\). Otherwise let \(q_i\) be the lengths of the successive far runs. Include the near runs of lengths \(n_i\) between, before and after them, using zero if absent at either end. The contribution is
\[
             \sum_i(4\lceil q_i/2\rceil-q_i-2)
                            +\sum_i(2-n_i).
\]
Each term is nonnegative. With total one, every far run has length two except possibly one run of length one. In the latter case both its adjacent near runs have length two, so both ends of that single far edge are private. Each run of two far edges has at least one of its adjacent near runs of length two. Choose the far edge next to that near run. It has a private endpoint. These selections are independent because the runs are separated. This proves the refinement on both parents.

## 5. Ordinary clusters at \(m=171\)

Here \(a=43\). We show that the ordinary records have weight at most 30. Write
\[
 z_i=\max(d+p),\quad \sigma_i=z_i-u_i,\quad
 R_i=\max(c+p)-\min(c-p),\qquad w_i=62-u_i .
\]
The centers use one short lift of each cluster. Denote its weight by \(q_i\). By enumerating (4), \(q_i\le10\), and for each \(1\le q_i\le10\) the lower bound on \(\sigma_i\) is the corresponding entry of
\[
                       (2,2,3,6,6,6,11,11,11,15).                \tag{6}
\]
In particular \(q_i\le\sigma_i\le w_i+1\). With at most three clusters this suffices directly. With four, the opposite pairs have \(w_i+w_j\le16\), so total weight at most fifteen per pair by (6).

Use P,C,F for the three possible gaps between consecutive ordinary clusters. For representatives with prices p and \(p'\), the successive gap g is in one of
\[
 \begin{array}{ll}
 {\rm P}: &44+p+p'\le g\le63-p-p',\\
 {\rm C}: &86-p-p'\le g\le85+p+p',\\
 {\rm F}: &108+p+p'\le g .
 \end{array}                                                    \tag{7}
\]
Indeed for five or six clusters each successive gap is below 171 and the pair formula applies. The type does not change with the representatives, because changing one at a time moves the gap by at most seventeen, while crossing from one of the possible ranges to the next requires at least nineteen.

For two successive P gaps between three representatives 1,2,3 let \(h=c_3-c_1\) in order. As in [shared closure §5](shared_closure.md#5-the-range-a43-ordinary-weight-at-most-30),
\[
             \max(h,d_1+d_3)+p_1+p_3\le63+d_2-p_2.             \tag{8}
\]
Only the two outside intervals in that proof could touch at an endpoint. In this case \(h=d_1+d_3\); the indicated pairing uses the zero gap between the coincident tips and gives one simple cycle using the common vertex once. Thus (8) is unchanged. With six clusters all gaps are P by the same two-gap sum test. Apply (8) twice summed around the circle, once using the extreme centers with prices and once the extreme spans with prices. This gives \(2\sum\sigma_i+\sum R_i\le72\). Each \(R_i\ge2\), so \(\sum q_i\le30\).

### Five clusters

The following short integer check is used only here. In each cluster include also the statistics
\[
 \begin{split}
 \delta_i&=\max(c-p)-\min(c+p),\\
 V_i&=\max(d-p)-\min(d+p),\\
 T_i&=\min\{\operatorname{range}(c-p),\operatorname{range}(c+p)\}.
 \end{split}
\]
Ranges mean maximum minus minimum. The table in the receipt supplies lower bounds for \((\sigma_i,\delta_i,V_i,R_i,T_i)\) at fixed weight. It is enough to use the row with width allowance 18 always, except that a cluster of weight six with \(w_i\le6\) may use the row with width allowance six.

For a P gap next to a C gap (in either order), use the same triple in cyclic order as in (8). Both adjacent pairs interlace, since \(g\le85+p+p'<d+d'\). The two-gap sum h is in \([126,152]\), above \(d_1+d_3\). Thus the six endpoints have order \(x_1,x_2,y_1,x_3,y_2,y_3\), writing \(x_i,y_i\) for start and end. All fit in the unwrapping since \(h+d_1+d_3<342\). Each of the two consecutive pairings makes a single simple cycle. Their lengths are \(h-d_2+\sum p_i\) and \(171-h+d_2+\sum p_i\), both between 67 and 116. Since 64 through 85 are forbidden, we have
\[
                       86-\sum p_i\le h-d_2\le85+\sum p_i .
\]
Use the extrema separately for both inequalities, then subtract. For this triple
\[
                              \delta_1+V_2+\delta_3\le-1.       \tag{9}
\]
Likewise a C gap alone requires \(\delta_1+\delta_2\le-1\). An F gap requires \(w_1+w_2\le16\) by (5)'s proof.

For a PP triple the outside clusters satisfy \(w_1+w_3\le16\). Use (8) at the two span maxima. Also compare its extreme center upper bound to the separated-pair lower bound \(h-p_1-p_3\ge108\). The latter two center extremes differ by \(R_1+R_3\). Hence
\[
 \begin{split}
          w_1+w_3 &\ge \sigma_1+\sigma_3-1+w_2,\\
          w_2 &\le17-\max\{\sigma_1+\sigma_3,\ R_1+R_3\}.      \tag{10}
 \end{split}
\]

Finally sum the five gap lower bounds of (7), using the strongest bound over the available representatives for each gap separately. For the sum of upper bounds allow \(g+p+p'\le342\) at F. Define \(L_0\) as the sum of the constants \(44,86,108\) corresponding to the gap types in order and \(H_0\) similarly with \(63,85,342\). At a cluster i let \(e_i\) be \(\delta_i\) if both neighboring gaps are C, \(T_i\) if exactly one is C, and \(R_i\) if neither is C. Then
\[
                         L_0+\sum e_i\le342\le H_0-\sum e_i.  \tag{11}
\]
For instance on a lower P bound the left representative contributes \(\max(c+p)\) and the right one uses \(\min(c-p)\) when rearranging the gap inequalities. A C bound exchanges the signs. At a transition between C and the other types, the two terms at the shared cluster differ by a range bounded below by \(T_i\). The corresponding upper-bound calculation uses the reverse choices and the same lower estimates.

Enumerate the five cyclic weights in \([1,10]\) of sum at least 31 up to rotation and reversal, and all gap types. Initialize lower width bounds by (6) minus one and upper bounds by (5) on both nonneighbors. The check eliminates all 5,805 initial combinations remaining after just these bounds and the crude gap-sum test. It uses (9), (10), the single C and F rules, (11), and propagation of (5). In (10) a lower bound on one outside width uses the upper bound on the other. Only lower bounds on the five tabulated statistics are substituted throughout. A width contradiction or failed numerical requirement suffices to eliminate a candidate. Six rounds are used, with an assertion against any possible unresolved result; no claim about convergence of a solver is required. This proves \(\sum q_i\le30\).

## 6. Closing the two small angular cases

The circular checks give
\[
\begin{array}{c|r|r}
 \text{records} &\text{upper weight}
                &\text{without price-one matched ears}\\ \hline
 m=43,\ \text{all}&9&8\\
 m=171,\ \text{long only}&11&10 .
\end{array}
\]
They use the actual tip coincidences described in §3. At 171 add the ordinary bound 30. Thus both cases meet the premise of the slack-one rule in §4. Choose the maximum matching without shared-shared ears, in either direction. The last column now lowers the total weight by one below the required equality, a contradiction. This proves §1.

## 7. Reproduction and scope

Run [check_rounded_four.py](check_rounded_four.py) with [check_shared_window.py](check_shared_window.py) beside it, Python 3.10 or later and assertions enabled.

~~~sh
python -B check_rounded_four.py
~~~

* The raw table on t consecutive integer spans uses the [least-span normalization](shared_closure.md#7-scope-and-replay-of-the-finite-checks), with the modified pair test (4). Prices one distinguish a chord from a matched ear.
* The profile enumeration for \(w=6,18\) uses \(62-w+p\le d\le63-p\) and \(c\equiv d\bmod 2\). Rotate the first center in the short cluster interval to zero or one. In this width range its diameter is at most \(\max(6,w-1)\). Take all pair-compatible subsets with the indicated first record, pruning nothing from the statistic calculation except incompatibilities or a violation of earlier index order. Taking lower bounds separately over 904,570 lists at the larger width and 708 at the smaller one does not require those minima to coexist. The unused 100 entries in the smaller table are sentinels for absent weights; only its row of weight six is used.
* The circular calculation is the [alternating arc test](shared_closure.md#7-scope-and-replay-of-the-finite-checks). When two records share a tip the putative circuit using both must pair the two occurrences consecutively by the zero-length gap there. Only this pairing is used and any occurrence of a tip more than twice is excluded. The same construction verifies the separate pair formula at every pair up to rotation. Remaining searches prune by exact pair-clique upper bounds. The reported tests without price-one **matched ears** still allow all unused chords.
* The eleven-site final check extends A through the fixed rim B starting at a common site, testing all prospective insertions by ordinary simple-path traversal as before. The five possible closures, before adding the extra chords, all have at least nine noncontacts per parent, as the code asserts.

The [receipt](check_rounded_four.txt) records counts and bounds. A [separate replay](rounded_four_audit.py) with [output](rounded_four_audit.txt) uses endpoint coordinates, Z3 for the five-cluster inequalities, and a coloring bound with a direct parity-and-connectivity test on the two circular cases. The earlier disjoint-tip case has a further [separate implementation](shared_independent.py) with [output](shared_independent.txt). The initial estimate using all six ordinary clusters together at \(a=171\) would have given only \(187+1/3\), insufficient for (3). Section 4 handles this case by summing over triples. The small-case and profile calculations are computer-assisted. There is no formal verification claim.

## 8. Simultaneous deletions at the rounded minimum

Use only the [least failure P of the rounded bound](rounded_demand.md), not a transfer to the order or edge minimum in a different class. The graph G has \(c(G)=2\), and no two even sites are adjacent. Form the graph L on the **odd** sites with one edge joining the two neighbors of each bivalent vertex of G, that vertex being the edge's label. It is simple by square exclusion. If S is any subset of these edges, let \(H_S\) be G with the corresponding bivalent vertices deleted. Then exactly
\[
                   c(H_S)=2+\tfrac12|\{v:d_S(v)\text{ odd}\}| .    \tag{12}
\]
Indeed each deleted site removes one unit, and a site losing k of its original odd degree contributes \(\lceil k/2\rceil\) additional units there. In particular L is a forest: deleting the labels of a cycle would leave at least its three odd vertices and retain demand two, contrary to minimality. Hence deleting **all** bivalent labels still leaves at least \((P+1)/2\) vertices.

Any graph of order strictly below P and at least eleven with \(c\le4\) inside this dyadic-free comparison must contain a window cycle. To see this, a forest of that order has \(c\ge n/2+1\). A component of order at least three costs at least three, and every other component at least two, so the graph must be connected. Prune leaves, never increasing c, and apply §1 if there is no window cycle. To rebuild from the core, each added leaf costs zero at an even site and one at an odd site, flipping the parity of its attachment and itself starting odd. The triangle therefore permits at most three initial zero costs, one positive cost and at most one further zero cost, hence at most eight vertices. The two larger possibilities have c equal to four and permit at most one leaf per original even site, hence at most ten vertices.

Thus for \(P\ge20\), **no union of two edge-disjoint paths in L**, even with a vertex in common, can hit all window cycles by its bivalent labels, since (12) costs at most four. More generally the same holds on deletion of any nonempty S with at most four odd sites. With one nonempty path, we may in addition delete any one edge with at least one even end in \(H_S\). This raises c by at most one. These conclusions concern a single surviving simple cycle for each specified deletion, with no inference that one cycle works for every deletion. At \(P\ge11\) a single arbitrary edge of G can be omitted for a window cycle. Indeed G is 2-connected, so its edge deletion is connected and has c at most four. The same pruning proof then works directly without an order comparison on the edge deletion.
