# A finite obstruction to cutting any long circuit into low-loss pieces

29 December 2026 UTC. Written argument independent of a stationary-line hypothesis. Use an actual opening \(G\) in the [least weak singleton failure](bounded_gap_singleton.md), with the [three-neighbor condition](general_pole_geometry.md#physical-bodies-and-decomposition) off the two marker ends. Take \(M\) to be the largest opened logical circumference throughout the derivation. Write \(L=\lceil\log_2(2M)\rceil\). All edges and their full private supports are retained at their actual prices, including all identifications.

## The cut inequality

Let \(C\) be **any** simple logical cycle in \(G\), of length \(r\). Choose edge-disjoint nonempty proper subarcs \(I_i\), with \(t_i=|E(I_i)|\le B\), \(B\ge1\), leaving \(v=r-\sum t_i\) uncovered edges. Each arc lies in a connected subgraph \(X_i\) meeting \(C\) exactly along that arc, and the \(X_i\)'s are edge-disjoint and vertex-disjoint except for common consecutive endpoints. Chords within the arcs are permitted. Count \(z_i\) sites of \(X_i\) that are endpoints of the arc, original marker ends or missing any incident edge of \(G\). Then for an absolute \(C_0\),
\[
                  \boxed{r\le C_0\left(v+\sum_i z_i+B L^2\right).}       \tag{1}
\]
There is no upper bound on \(|X_i|\), the degrees of any sites or the true prices in a piece. An omitted incidence is charged at its retained site, once per piece. The pieces can be chosen after looking at the entire graph. The constant is unevaluated, using earlier written and computer-assisted inputs.

For example one can use \(B=\lfloor r/L^3\rfloor\) when \(r/L^3\to\infty\). For consecutive arcs covering \(C\), a positive fraction on the \(r\) scale of sites must be charged, even if the circuit is much shorter than \(M\). An arm into a common omitted vertex can cost many such sites. No bound on the number of different omitted labels follows directly.

## Individual pieces

Restore all slots of \(X_i\) in full. Let \(A_i\) be the exact menu of simple through prices between its arc ends, with extrema \(d_i,b_i\). The connected [damaged detour margin](damaged_margin.md) and the [deficit convention](site_deficit.md) give absolute \(\alpha>0,K\) with
\[
                      b_i-2d_i\ge\alpha b_i-Kz_i .                    \tag{2}
\]
Indeed only charged sites can lose degree and each costs at most three in the physical deficit. Rearrange \(b_i\ge (2+\delta)d_i-O(z_i)\). The graph is a genuine connected subgraph below \(N\), even if the two-terminal block chain has hanging parts. We have \(b_i\ge t_i\) by the original arc. Further \(b_i\le P=2^{139}M^{77}\). Each replacement route projects to a simple logical route. Using the complementary original arc gives a simple cycle of at most \(M\) logical steps and [absolute pricing](absolute_prices.md) applies to each. If the complement is one edge it was not put in the piece. No twice-used edge is being counted.

There exists an absolute \(J_0\) such that when \(b_i>J_0z_i\), each of the following holds for \(\xi=\min(1/2,\alpha/2)\).
\[
 b_i-2d_i\ge\xi b_i,\qquad
 A_i\text{ has a unit step},\qquad
        |3A_i-A_i|-1\ge b_i/(200000\,\ell(b_i)),                   \tag{3}
\]
where \(\ell(x)=1+\lceil\log_2(x+1)\rceil\).

For the middle statement take the union of all simple paths between the two arc ends **in the logical piece**. It is the chain of blocks between the ends, including bridges. Every omitted component hangs at just one joint. Each contains some charged site, since otherwise it would retain all its original stars behind just one joint, forbidden by the three-neighbor condition. The two arc ends and at least one vertex of the complementary cycle portion or another arc site are outside such a component. If no nonbare edge lies in the chain, it is a genuine bare graph. Mark the original charged sites in it and the joints of the omitted components. Its unmarked sets have the required outside neighbors since every unmarked site keeps its entire original star. Thus [bare embedded loss](embedded_loss.md) bounds its order by \(O(1+2z_i)=O(z_i)\). All through paths would be bare and \(b_i=O(z_i)\). Otherwise a through route using a nonbare edge gives a unit step from that edge's weak interval. The last bound of (3) uses [the signed count](linear_signed_count.md) with at most \(z_i\) physical sites of degree below three. Increasing \(J_0\) absorbs \(5z_i+1\) and also ensures the first bound by (2).

## Arithmetic with full menus

Call pieces satisfying \(b_i>J_0z_i\) good. For **any** subset \(I\) of good pieces with \(b_i\le H\), the independent sum of the \(A_i\) on \(I\) contains an integer interval with total endpoint loss at most
\[
                              2^{38}H\ell(H) .                       \tag{4}
\]
Use [the explicit interval loss proof](route_trim.md#an-explicit-interval-loss). The inputs used there after translation are an adjacent pair, \(w_i=b_i-d_i\le H\), and \(|3A_i-A_i|-1\ge w_i/(2^{20}\ell(H))\), all supplied by (3). In particular the packet proof does not require an ordinary unbroken two-terminal body. An empty sum contributes zero.

On every original edge outside the arcs indexed by \(I\) use its weak interval or bare unit. This costs at most one in signed cost per edge, **including the arcs of all pieces not selected for this test**. A choice of one route in each selected piece with those remaining steps is a simple physical cycle. The tile supports are disjoint except at the prescribed endpoints. In the two-route case sharing both ends, simplicity and the disjoint edge requirement exclude duplicated direct edges. Thus the actual sum interval, of lower at least three, must have strictly negative excess. Equation (4) loses at most twice its right-hand side in excess. Hence
\[
                \sum_{i\in I}(t_i+\xi b_i)
                    \le r+2^{39}H\ell(H).                         \tag{5}
\]
This uses price choices on one circuit at a time. In particular taking many different subsets does not assume that their extrema coexist.

## Summing the exceptional scales

Put \(T=\lceil16B/\xi^2\rceil,\ L_1=\ell(2P)=O(L)\). For the good pieces with \(b_i\le T\), use (5) with \(H=\min(T,P)\), obtaining
\[
                    \sum t_i\le\frac{r+2^{39}T L_1}{1+\xi}.
\]
For \(U=T,2T,4T,\ldots<P\), apply (5) at \(H=2U\) to the good pieces with \(U<b_i\le2U\). There are at most \((r/U+2^{40}L_1)/\xi\) in each shell. The total of \(t_i\) over all these shells is at most
\[
               \frac{2Br}{\xi T}+\frac{2^{40}B L_1^2}{\xi}
                  \le \xi r/8+O_\xi(BL^2).
\]
The remaining bad pieces have \(t_i\le b_i\le J_0 z_i\). Adding \(v\) gives
\[
               r\le \left(\frac1{1+\xi}+\frac{\xi}{8}\right)r
                       +v+J_0\sum z_i+O_\xi(BL^2).
\]
The coefficient of \(r\) on the right is strictly below one, proving (1). This is a finite obstruction independent of whether a limit has a unique visible line.

## Forced long spans at many distinct sites

Let \(S\) be any set outside \(C\), with external neighborhood \(\partial S\) in \(G\). For \(a\ge1\), let \(F_a(S)\) be the sites of \(C\) that start an actual ear in \(G-S\) to a different site of \(C\) at cyclic distance at least \(a\), using no edge of \(C\) and with interior off \(C\). Chords are included. For \(1\le a\le B<r\),
\[
   r\le C_2\bigl(|F_a(S)|+|\partial S|+(a+1)\lceil r/B\rceil+B L^2\bigr).  \tag{6}
\]
To see this partition \(C\) into \(\lceil r/B\rceil\) nonempty arcs of at most \(B\) edges. Retain all chords and components of \(G-S-C\) touching the rim whose contacts are confined to just one arc, adding their attachments to that arc. At a shared endpoint choose only one incident arc for any component contacting just that endpoint. Ignore parts with no contact. A charged interior site outside \(C\), other than a marker, must touch \(S\). A charged rim site not touching \(S\), away from the markers and at least \(a\) steps from the nearest break, must see a chord or an omitted component having a contact outside its arc. The omitted component provides a simple route to that other contact, whose cyclic distance from this site is at least \(a\). These sites are in \(F_a(S)\). The endpoint strips cost at most \(2(a+1)\) per arc. Each off-rim site is used at most once. Apply (1).

For instance if \(r/L^2\to\infty\), take \(B=\lfloor\rho r/L^2\rfloor\) and \(a=\lfloor\rho B\rfloor\) with sufficiently small fixed \(\rho>0\). Then either the deleted set has \(\Omega(r)\) distinct exterior neighbors or \(\Omega(r)\) different rim sites can start ears of cyclic span \(\Omega(r/L^2)\). The partners and interiors may still coincide. A long span does not require a long ear.

## A cut between separated arc interiors

There is a second version with disjoint routing. Partition the rim into \(p\ge3\) nonempty arcs of at most \(B\) edges as above. Temporarily omit the rim edges. Let \(J\) be any vertex set meeting every path between the **interiors of different arcs**. Include all arc endpoints in \(J\). Then
\[
                     r\le C_3\left(p+|J\cup\partial J|+BL^2\right).       \tag{7}
\]
Here neighborhoods are in the original \(G\). Every surviving component off the rim has surviving contacts in at most one arc interior. Assign it there with its surviving incidences, discarding components without such contacts. Add surviving same-arc chords. Then restore the original rim segments including the sites of \(J\) on them, using no other incidence at a removed site. All nonmarker losses are at \(J\), its neighbors or the arc endpoints, which proves (7). The same proof works when the path test uses only the central portions of the arcs and the omitted endpoint strips are put into \(J\).

## Unconditional simultaneous edge routing

Partition the rim's **vertices** in cyclic order into \(p\ge3\) nonempty consecutive classes of at most \(B\) vertices, \(B\ge2\). In \(G-E(C)\) call a path a crossing if both ends are on the rim in different classes, and its open interior is off the rim. For a maximum **edge-disjoint** packing of \(a\) crossings,
\[
                         r\le C_4(p+a+B L^2).                        \tag{8}
\]
High vertices may be shared, so this is strictly an edge count. The path set has no routing condition between different paths except edge disjointness.

First let \(J\) be a set of **edges** outside \(C\) meeting all crossings. Delete just \(J\). Each component off \(C\) still touching the rim now has its contacts in a single class. Keep it in that class with its surviving attachments. Surviving chords stay in a single class as well. Use the arcs induced by the consecutive vertex intervals, ignoring singletons and leaving the \(p\) between-class edges as fallback. The total site charge is at most \(2p+2+2|J|\). Consequently (1) gives \(r\le O(p+|J|+B L^2)\).

Here is an edge hitting set of size at most \(2a\). Make an auxiliary graph with one vertex per edge outside \(C\), adjacent when the original edges share a site off \(C\). Attach a private leaf for each rim incidence, including two leaves at the vertex of a chord. Let \(A\) be all the leaves. Label each edge from a leaf toward the rest by the integer naming its rim class and all internal edges by zero. Nonzero \(A\)-paths for the additive group of integers are exactly the paths between leaves of different classes. Any disjoint family in this graph gives edge-disjoint crossings. Indeed the internal chain of each path supplies a connected subgraph of original edges between the indicated contacts, connected away from the rim. Choose an actual simple path, using a single chord in the two-leaf case. Conversely every crossing gives an auxiliary path. Apply [Chudnovsky, Geelen, Gerards, Goddyn, Lohman and Seymour, Theorem 1.1](https://www.math.uwaterloo.ca/~jfgeelen/Publications/paths.pdf#page=2) at \(a+1\). A hitting vertex that is a leaf can be replaced by its adjacent edge-vertex. This proves (8).

If the maximum degree is at most \(\Delta\), a stronger variant follows from (7). Take \(p=\lceil r/B\rceil\) arcs as evenly as possible. Put into \(J\) all sites within \(a\) rim steps of their ends. Apply the same nonzero-path theorem directly to \(G-E(C)-J\), making every remaining rim site a terminal with its arc as color. This time assign a potential equal to its color to each terminal and zero elsewhere, labeling each oriented edge by the difference of the endpoint potentials. A walk telescopes. If intermediate terminals are allowed, trim at consecutive terminal hits of different colors. The maximum number \(b'\) of vertex-disjoint crossings then pays for a further hitting set of size at most \(2b'\), so
\[
                    r\le C_5\bigl((1+\Delta)((a+1)p+b')+B L^2\bigr).
\]
The neighborhood term includes edges of \(C\). One may remove the entire rim from the interior of each selected path, and each crossing has cyclic span at least \(a\). In particular for fixed \(\Delta\), \(r/L^2\to\infty\) and suitably small choices \(B\asymp r/L^2,\ a\asymp B\), this gives \(\Omega_\Delta(r)\) vertex-disjoint long-span ears. By averaging over at most \(p^2\) pairs of arcs, one pair supports \(\Omega_\Delta(r/L^4)\) private crossings. Neither uniqueness of their order nor cheap physical lengths is assured.

For arbitrary degrees (8) gives \(\Omega(r)\) edge-disjoint crossings at the same \(B\), and a similar concentration on one pair of classes. It does **not** give the endpoint spacing, vertex disjointness or independent turns of the bounded-degree variant. A central hub can lie on many of these paths. The [direct-contact theorem](parent_residue_tail.md) requires a different type of simultaneous support and cannot be applied to these paths on that basis alone.

## Checks

[Finite Python checks](check_circuit_tile_cut.py) compare original vertex and edge packings, auxiliary paths and minimum hitting sets on 2,000 small cases. They include 1,225 instances in which the edge packing was larger. The independent sum and simple assembly checks cover 14,376 tile families at small sizes. [Receipt](check_circuit_tile_cut.txt). These tests do not verify the detour, additive or asymptotic inputs.
