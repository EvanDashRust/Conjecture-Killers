# The average circumference per terminal is a routing scale

2 January 2027 UTC. A graph lemma using minimum-cost **duality** to choose a count on a different, larger linkage. The price threshold controls short matchings on new terminals. It does not give a bound on the longest arbitrary path between two of them. We use the [weighted skeleton and terminal selection](width_ladder.md#2-one-maximizing-path), [local cycle promotion](cycle_local_groups.md), and [the two-track slab lemma](expander_ladder_slab.md#1-a-local-graph-lemma).

## 1. Result

Let K be a finite simple 2-connected graph of circumference p. Suppose there are h sites with the [retention property](width_cycle.md#1-the-terminal-and-path-assertions) at a fixed coefficient C, where \(h\ge p^\beta\) with fixed \(\beta>0\). For all sufficiently large h there is one set A of \(\Omega_C(h)\) actual sites on a simple cycle, such that for every fixed \(\epsilon>0\) and \(c>0\), between any two disjoint lists in A of at least \(c h\) sites each there exist at least
\[
           \boxed{\qquad \lfloor h p^{-\epsilon}\rfloor
                    \text{ vertex-disjoint paths, each of length }
                           \le p^{1+\epsilon}/h .\qquad}          \tag{1}
\]
The required lower threshold on h can depend on all the fixed parameters. In particular take h comparable to the width of K by the [elementary selection](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). The assertion is for unspecified pairing, including ends in disjointness, without restrictions on internal visits to the other terminal names. It is independent of any dyadic-free hypothesis.

Work in the simple 3-connected graph T with maximum integral link weights of [the one-cycle selection](width_cycle.md#2-a-genuine-simple-skeleton), and use the maximizing path P and terminal set A of [the ladder calculation](width_ladder.md#2-one-maximizing-path). Every simple path in T has weight through \(5p/2\), every cycle weight through p, and disjoint paths lift simultaneously. A has constant-loss retention in T. All of A lies on P, whose score is \(O_C(p)\); any replacement within a parent interval of P missing P elsewhere has weight at most that parent's score when it joins the parent ends. Only the final choices in T are lifted. In particular it is immaterial if the paths used in setting prices and the paths used to certify retention meet each other. We may take \(0<\epsilon<\beta/10\).

## 2. Price a small rank and read the large rank in that metric

Fix a demand with sides S and D as in (1). There are \(q\gtrsim_{C,c} h\) disjoint paths \(Q_1,\dots,Q_q\) from S to D in T by retention and Menger. Set \(j=\lfloor h p^{-\epsilon}\rfloor\). Use H for the marginal cost of the minimum total **edge weight** at rank j, with vertex capacities one including the terminals. Every path in an optimal j-family has weight through H by omitting that path. It suffices to contradict
\[
                                H>p^{1+\epsilon}/h .             \tag{2}
\]

By the [gate certificate](shared_rank_three.md#2-a-path-equal-to-its-own-distance), with a common source having arcs into S and sink having arcs from D, there are nonnegative gate costs \(\lambda_v\) with \(\sum_v\lambda_v\le jH\). Every path from S to D has augmented cost at least H. For clarity, use zero-price vertex gates and unlimited-capacity arcs at the stated edge prices, and zero-price source and sink arcs. A shortest residual augmentation after \(j-1\) units has potential difference H between source and sink. The positive gate-potential increases give the costs. They are supported on saturated gates retained in the new optimum, since a reversed gate on the shortest augmentation would have zero potential increase. Used ordinary arcs are tight, and the potential increase at any used gate is nonnegative. Summing on the j paths gives \(jH\) equal to original total price plus all positive gate costs. Nonadjacency of S and D is unnecessary since both ends are gated.

Assign a scalar \(f(v)\in[0,H]\) to every site of T, using shortest augmented arrival distance excluding its own gate, clipped to this interval. At D use H instead. In fact at D the shortest finish costs at least H. We have \(f=0\) on S and
\[
       |f(v)-f(u)|\le w(uv)+\lambda_u+\lambda_v,\qquad
             V(P):=\sum_{uv\in P}|f(v)-f(u)|
                             \le 5p/2+2jH=O(hH p^{-\epsilon}).   \tag{3}
\]
This uses a fact about **the one path P**, while the large demand has q disjoint paths. The latter need not be optimal for any prices.

## 3. Count only record advances

On each \(Q_i\) in order from S to D read f only at visits to P. These visits start at zero and end at H. Assign to each portion between successive visits its **increase of the running maximum**, zero if there is no increase. Positive advances sum to qH overall. Portions along P together contribute at most \(V(P)\). On all portions the advance is at most the weight plus twice the sum of the gate costs on the portion. Discard portions with weight below half the advance. They contribute at most \(8jH\) since each vertex occurs on at most two portions. We retain P ears with positive advances totaling \(\Omega(hH)\), by (2) and (3). This approximation would need a different argument if the two ranks were the same.

Bucket these ears by advance in \([2r,4r)\), over powers of two allowing \(r=1/2\). Costs and potentials are integral and \(H=O(jp)=p^{O(1)}\) because j paths exist with the individual price bound on T. Use a highest-total bucket and take an odd or even sublist along each \(Q_i\), retaining at least half and making the ears disjoint even at their tips. There are at least \(hH p^{-o(1)}/r\) of them, each of weight at least r. Designate the **later tip in the order of \(Q_i\)** as its representative. Any two representatives from the same \(Q_i\) have f-values separated by at least \(2r\), because each is a new record. Hence for any interval I of P the number from one path with representatives there is at most
\[
                                  1+V(I)/(2r).                  \tag{4}
\]

Group by first separating bisection of P, take a common depth and dyadic parent occupancy band, then trim to a common N rungs per parent, as in [the parent selection](expander_ladder_ranges.md#3-choose-parent-occupancy-before-the-score-cutoff). Use another factor two so that the representatives in each parent are all on just one side of its split. Call the number of parents m. We may discard a small fixed fraction twice using the sum of scores and (3), retaining
\[
 \begin{gathered}
          mNr\ge hH p^{-o(1)},\qquad
          L=O_C(p/m)\ \text{bounding each parent score},\\
         L/(Nr)\le p^{-\epsilon+o(1)},\qquad
         V(\text{parent})/(Nr)\le p^{-\epsilon+o(1)}.            \tag{5}
 \end{gathered}
\]
There is at least one rung per parent, so \(r\le L,\ N\ge p^{\epsilon-o(1)}\). The [two-order traversal](../../astra63/almost_linear_rungs.md#1-statement) in a parent gives \(Nr\le p^{1+o(1)}\). Thus \(m\ge p^{\epsilon-o(1)}\). Dropping a single parent for parity is harmless. Write \(F=p^{o(1)}\) for a uniform loss factor in that traversal at all counts through the number of vertices of P.

## 4. Recover a nearly linear list with matching inward orders

Use inward orders on the two rail pieces in each parent. In a box of n' rungs, using their own two rank orders, write \(\pi\) for the permutation. For this section a box records just these rungs and the two subintervals between its extreme tips on the respective rails. At a common depth different boxes have disjoint subintervals, even across the two rail choices. Rung interiors always miss all these subintervals. Put
\[
       b_*=\max_{\alpha,\gamma}
                \big|\,|\alpha-\gamma|-|\pi(\alpha)-\pi(\gamma)|\,\big| .
\]
The indices are ranks starting at one. For \(b_*\ge8\) there is a simple cycle inside this box through at least \(b_*/(3F)\) whole rungs. For a pair realizing this maximum, take the side with larger separation. At least \(b_*\) intervening tips have their other tips outside the closed interval on the second side, by subtraction. At least half of those are to one side of that closed interval. Apply the two-order traversal between the two designated tips on the first side, using only the resulting outside donor interval. Close by the two designated rungs and the intervening interval on the second side. The prescribed return and the donor are disjoint there. This is why **absolute** values of both separations enter the test.

Start the boxes at the m parents. At those roots
\[
                      \max_i|\pi(i)-i|\le 1+LF/r=o(N)
\]
by [the displacement argument](ladder_all_ranks.md#2-two-inward-ranks). In general enter a box only with displacement below \(n'/4\). Hence \(\pi(1)<\pi(n')\) for large \(n'\). Applying the definition of \(b_*\) to 1 and \(n'\) shows \(\pi(1)-1,\ n'-\pi(n')\le b_*\). Comparing any i with 1 gives \(|\pi(i)-i|\le 3b_*\): if \(\pi(i)<\pi(1)\) then \(i-1\le 2 b_*\), and the other order gives the claim immediately.

Take \(\delta=\epsilon/20\). Stop a box at size through \(p^{6\delta}\), preserving it for the final selection. Otherwise discard the box as a whole if \(b_*>n'/1000\). In all other boxes bisect both orders at \(\lfloor n'/2\rfloor\). Keep only rungs lying in corresponding halves and recurse in the two resulting boxes. At most \(6b_*\) rungs are lost, since only indices within \(3b_*\) of the division can change side. Each child has size at least \(0.48n'\) and its displacement is at most \(3b_*+12b_*<0.48n'/4\): each rank within a half loses at most \(6 b_*\) from omissions, with the same initial offset on both sides. Thus orientation is preserved inductively. The number of levels is \(O(\ln p)\).

At one depth take only boxes above the stopping size. For a box let I be its representative-side interval and \(s_I=\lceil1+V(I)/(2r)\rceil\). The sum of \(s_I\) over these boxes is
\[
               O(mN p^{-6\delta}+V(P)/r)=O(mN p^{-6\delta})
\]
by disjointness, (3) and (5). Boxes with \(b_*\le p^{2\delta}s_I\) therefore cost \(O(mN p^{-4\delta})\) omitted rungs, allowing the entire discard when necessary. Group the other boxes by dyadic ranges of \(s_I\), of which there are \(O(\ln p)\). In one range use their disjoint cycles just constructed. Treat each cycle's selected whole rungs as one list in [local promotion](cycle_local_groups.md#1-statement), with the original disjoint paths \(Q_i\) as groups. Each list has at least \(p^{2\delta}s_I/(3F)\) marks, and each group supplies at most \(s_I\) on that list by (4). Taking the upper dyadic bound as common multiplicity allows local promotion with exponent \(\delta\) and parameter p. The total number of such marks in the range is at most \(16p/r\) by the weight of the resulting cycle in T. Thus the sum of \(b_*\) over this second type at a depth is at most \(p^{1+o(1)}/r\). This is \(mN p^{-\epsilon+o(1)}\) or less. Only the representative-side variation was needed at this step.

Summing the discards and bisection losses over all levels now costs \(o(mN)\) rungs. Keep at least half the parents with at least half their rungs left, and choose one rung per terminal box there. Within a parent the two orders agree on the chosen list: the first separating division puts any two in corresponding halves. Trim to
\[
                           k=\lfloor N/(3p^{6\delta})\rfloor
\]
per retained parent. The resulting ladders still satisfy
\[
               L=o(kr),\qquad
               s_0=\max_{\rm parents}\lceil1+V(\text{parent})/(2r)\rceil
                                  \le k p^{-10\delta}.           \tag{6}
\]
Indeed \(N\ge p^{20\delta-o(1)}\). Each \(Q_i\) supplies at most \(s_0\) representatives in any one ladder. It may supply many more over all the ladders.

## 5. Supplying deep connections even when the original paths repeat

In each ladder retain the representatives of the last quarter in the common inward order. Call their ladder their name. They are real tips (on the same side throughout one ladder) of rank at least \(3k/4\). Put \(t=\lfloor k/(20s_0)\rfloor\), which grows by a fixed power. There are at least \(4t\) different \(Q_i\) at those tips in each ladder.

We claim there are \(\Omega(mt)\) disjoint paths starting at these deep tips and ending at such tips of **other** ladders, using at most t starts per ladder. Say an incidence of a ladder with a path \(Q_i\) is multiple if that path contains deep representatives of more than one ladder.

If at least half the ladders have t multiple incidences each, choose t there. Along each \(Q_i\) read its deep representatives. For each selected incidence choose one consecutive pair of different names involving the indicated name. Use the segment from its representative toward the other one. Each segment can be requested by at most two incidences. Retain just one request per segment, then at least half those segments by parity in path order to separate their ends too. Disjointness across \(Q_i\) is literal. This gives the desired list.

Otherwise at least half the ladders have at least t singly occurring paths each, where single refers to the number of different ladder names. Pick t distinct such paths at each with their deep representatives. They are distinct over all these ladders. Use Menger between two equal halves, ignoring one ladder if needed. The representatives are linked to A with multiplicity one by the \(Q_i\), so the [retention argument](cycle_promotion.md#1-statement) gives \(\Omega(mt)\) disjoint paths, as required.

## 6. A deep departure count, then three surviving prefixes

Use the step analysis in [closing the approaches](ladder_promotion.md#2-closing-the-disjoint-approaches) on these k-rung ladders. In particular take only one first step leaving each source ladder from depth at least \(k/4\), if there is such a step on any of its paths. The coloring does not require a fixed partition of the sources and destinations beforehand. That proof gives disjoint ears on \(P'\) accounting for a fixed positive fraction of the source names, where \(P'\) replaces each ladder by its outer rung. Each ear contains at least \(k/10\) whole original rungs in the contributing source. Close by consecutive pairing on \(P'\).

On each resulting cycle keep for every such ear exactly \(\lfloor k/10\rfloor\) of those whole rungs, as one consecutive **list** of marks. One \(Q_i\) supplies at most \(s_0\) representatives of each list. Therefore [local promotion](cycle_local_groups.md) applies by (6), even if one cycle contains many different lists. The number of departing source names is at most
\[
                               O(p/(kr))=o(m)
\]
by (5) and the value of k. Their paths account for \(o(mt)\) starts. Some source has at least three vertex-disjoint prefixes reaching ranks below \(k/4\) before their first departure from that ladder, since \(t\to\infty\).

Now [three surviving paths across a slab](expander_ladder_slab.md#5-application-to-retained-ladders) gives a single through traversal of weight \(\gtrsim kr\) in that parent. Its inputs are the ordered k-rung ladder, the three disjoint prefixes, the score bound L and \(L=o(kr)\). Between successive ladder hits before departure, the open parts miss P and all selected rungs. All further tests are in T. In particular two formal caps in the slab argument are removed to give two genuine disjoint paths, and the tracks are joined at the original ladder center. Thus the through traversal really does replace the corresponding portion of P. It contradicts the parent score cap. This excludes (2) and proves (1).

[Controls](variation_routing_check.py) and [receipt](variation_routing_check.txt) test the gate coordinates, ordered selections, orientation under repeated splits and the path grouping. The proof does not estimate the price of a prescribed pairing or of all paths from the same endpoints.
