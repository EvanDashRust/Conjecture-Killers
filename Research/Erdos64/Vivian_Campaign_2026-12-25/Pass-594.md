# Pass 594 — Rooted chorded switches and variable-price mesh

30 December 2026 UTC. Integrates Mabel's new [physical chorded packing](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c9ba77af2e998f4fec2d19655908979aeeedcea/Research/Erdos64/work/astra63/physical_chord_packing.md), [packing-scale rank](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c9ba77af2e998f4fec2d19655908979aeeedcea/Research/Erdos64/work/astra63/chord_packing_scale.md), [short chorded cycles](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c9ba77af2e998f4fec2d19655908979aeeedcea/Research/Erdos64/work/astra63/short_chorded.md), and [signed chord chain](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c9ba77af2e998f4fec2d19655908979aeeedcea/Research/Erdos64/work/astra63/signed_chord_chain.md). Results below use their written comparison inputs, not a complete formal replay.

## 1. Packing-scale physical transversal

The physical theorem gives \(n\le C(d+|K|)\) if K meets every chorded cycle of length at most \(A\log_2(2n)\) in a dyadic-free graph of order \(n\le N\), with d low sites. Extend its cutoff to \(A'\log_2(2+q)\), where q bounds the ordinary vertex-disjoint cycle packing in the ORIGINAL graph.

In the physical proof choose the same fixed small \(\epsilon=1/k\), but use the cutoff \(L=\lceil600\epsilon^{-1}\log_2((2+q)/\epsilon)\rceil\) of the packing-scale rank theorem. The rank left after removing one edge from each successive short cycle in original \(Y=G-K\) is at most \(\epsilon n\), so the split graph X retains rank as before. The other rank application in §4 is to the induced high-degree subgraph \(F_i\) of one split component \(X_i\). Project **its original edges** to the graph \(J_i\) with their original endpoints. Any short cycle there lifts on exactly those edges to \(F_i\), contrary to the physical ear argument. Identifying copies cannot decrease rank, and \(|J_i|\le|X_i|\). Its ORIGINAL packing is bounded by q. Hence \(r(F_i)\le r(J_i)\le\epsilon|X_i|\). This is precisely the estimate used in the physical theorem's component-weight computation. Its cleaning, injective short-path projection, local configurations and fixed-radius comparison do not change. Enlarge L by an absolute constant if necessary for its fixed local cutoffs, and absorb epsilon as in that proof. Thus
\[
 n\le C(d+|K|)\quad\text{if K meets all chorded cycles of length }\le A'\log_2(2+q).
\]
Do not use the packing of the split graph, which need not be bounded by q.

## 2. Many rooted chorded supports from a large actual hub neighborhood

Let H be the actual genuine minimum or a physical comparison graph as above. Let K be h actual hubs, g>0 their distinct physical neighbors outside K, d original low sites. Put
\[
 Q=\lceil A'\log_2(2+q)\rceil,\quad
 R=2+\left\lceil\frac{\log(2n/g)}{\log(1/(1-1/(2C)))}\right\rceil
\]
with \(C\ge2\). The original order logarithm also suffices for Q. A rooted support consists of a chorded cycle of length at most Q and a true path of length at most R from a hub to its first cycle hit, with all other vertices outside K and the original low sites. Pack these supports privately outside K. An inclusion-maximal family of t such supports satisfies
\[
                  g\le(4C+2)[h+d+(Q+R)t].                     \tag{1}
\]

Indeed mark K, all original low sites and all nonhub sites of the used supports, a set \(K'\) of size at most \(h+d+(Q+R)t\). Let \(U_i\) be the unmarked vertices reachable by an actual path of length at most i from an original hub, avoiding every other \(K'\) site. Then \(u_1\ge g-|K'|\). No induced graph on \(U_i\), \(i\le R\), has a chorded cycle of length at most Q: stop a witnessing path at its first cycle hit to obtain another disjoint support. Apply the physical transversal theorem on \(H[K'\cup U_i]\). Every site of \(U_{i-1}\) has its full actual star in this graph, since a neighbor is marked or can be reached in one more step. Thus
\[
 |K'|+u_i\le C(2|K'|+u_i-u_{i-1}).
\]
If \(g>(4C+2)|K'|\), then \(u_1>4C|K'|\) and \(u_1>g/2\). Each subsequent layer obeys \(u_i-u_{i-1}\ge u_i/(2C)\). By choice of R this exceeds n, contradiction. This proves (1) with no maximum-degree hypothesis.

Hence one obtains \(\Omega(g/(Q+R))\) genuinely private rooted chorded supports in the regime \(h+d=o(g)\), \(g/(Q+R)\to\infty\). This connects Pass 593's high-hub frontier to actual short adjustable structures. We do not infer the latter growth condition solely from \(g/h\to\infty\).

## 3. Signed switch at any actual first contact

A rooted connector may first hit its chorded cycle at ANY vertex w. We can choose a distinct free exit z and four real hub-to-z paths with lengths \(a,b,c,d\le Q+R\), \(a+b-c-d=2\).

If w lies in an open arc delimited by a chord, choose z in the opposite open arc and use the four original through options of the short-chorded theorem §5. If w is a chord endpoint, choose an arc of length \(\ell\ge2\) from w to the other endpoint and z at distance \(i=\lfloor\ell/2\rfloor\) on it. The direct arc price i and the chord-plus-remainder price \(\ell-i+1\) differ by one if ell is even, two if odd. In the former case repeat each option twice in the signed identity; in the latter use the difference two and an identical cancelling term. Repeated options are allowed: only one through path of the chosen module is ever traversed. The original connector meets the cycle only at w, which is used once, and its fixed cost cancels.

Thus private hubs have actual signed-switch arm menus with prices at most \(Q'=Q+R\). For two such arms i,j of identical signed value \(a_i-c_i=a_j-c_j\), the two independent choices \((c_i,d_j)\) and \((a_i,b_j)\) differ in total by two. Choose a fixed power \(D\ge4Q'\), e.g. first such power. A clean exit-to-exit connector of either length \(D-c_i-d_j\) or \(D-a_i-b_j\), both positive, gives a real dyadic if the hubs agree. For different hubs it gives a private length-D link if the connector avoids all hub/arm interiors apart from the designated exits. A maximal disjoint selection of such connectors (over every signed class jointly) has at most 2h members by Pass 592's fixed-power projection. Removing at most \(2h(D+1)\) sites and at most \(4h\) used exit modules eliminates all these price-dependent connectors (take connector interiors off the whole bank, not through other exit sites). At a singleton hub no such connector is possible even before deletion. If the modules instead have genuine unit pairs \(\ell_i,\ell_i+1\), all three connector prices \(D-\ell_i-\ell_j-\{0,1,2\}\), when positive, close a dyadic with the available choices. This holds in particular for Mabel's exceptional top star of active ordinary slots at one receiver. No connector is guaranteed to exist yet.

## 4. General mesh absorption on one actual circuit

Mabel's signed circuit statement bounds every menu in [1,Q]. Extend it to arbitrary large other menus. Suppose a genuine simple physical circuit has independently variable private through menus \(A_e\) and fixed outside cost s; write \(D_0=s+\sum\min A_e,\ P_0=s+\sum\max A_e\). Let \(G\ge Q\) be an integer bound on the largest consecutive gap of every menu. Suppose at least \(2G+2Q+2\) distinct short witness menus lie in [1,Q] and satisfy the signed four-price identity. An even total is attainable.

Reserve a mixed-parity menu if one exists before pairing the witnesses. Group the remaining short witnesses by the signed value \(w=a-c\in[-Q,Q]\). Equal-w pairing gives at least G disjoint pairs. Their lower/higher independent selections produce a step-two interval of width \(2G\). The endpoint loss relative to the original hull is at most \(E_0\), the sum of the diameters of the \(2G\) chosen seed menus (at most \(2G(Q-1)\)).

If all original menus are monochromatic, adding the remaining full menus preserves the entire step-two interval by overlap since every consecutive gap is at most G. It lies in the attainable even parity. Otherwise reserve the mixed menu of least diameter if possible, and choose two consecutive members of opposite parity, with gap at most G. Their two translates of the seed occupy complementary parities, filling the full common numerical interval of width at least G. Adding the other whole menus by overlapping translates fills the whole resulting integer interval. If \(W_*\) is the reserved menu diameter (zero in the monochromatic case), the only further endpoint loss is at most \(W_*\). Every even integer in
\[
                           [D_0+E,P_0-E],\quad E=E_0+W_*        \tag{2}
\]
is attained. In particular a dyadic-free such circuit satisfies \(P_0-2D_0<3E\). The price of the other slots may be huge; their internal gap rather than their maximum enters the seed requirement. The entire reserved pivot diameter is charged, not merely its gap.

There is a variant without the pivot diameter debit: suppose each menu has within-parity gaps at most G, and every mixed menu has its two parity minima within G and its two parity maxima within G. Keep the reserved mixed menu wholly available. For any parity assignment on the remaining menus yielding an even total, adding to the seed yields a complete step-two interval with the corresponding parity extrema, by same-parity overlap. Any two assignments differing by two parity flips have both sums of corresponding minima and sums of maxima within 2G, and each interval has width at least 2G; therefore their intervals overlap on the same lattice. Such double flips connect all assignments of the required total parity. The union is the full step-two interval between attainable parity extrema. These differ from unrestricted extrema by at most G, by flipping one mixed menu if necessary. Thus (2) holds with \(E=E_0+G\) under this stronger mesh condition. The ordinary vanishing-gap theorem does not by itself give the parity-specific mesh and endpoint conditions. No routing conclusion follows unless the whole support family is already independently traversable on one physical circuit, including joins avoiding unused interiors.

## 5. Checks and frontier

[Actual rooted-chord geometry](CheckRootedChords594.js) tested 500 synthetic graphs, 1,353 disjoint rooted modules, including 437 first hits at chord endpoints; all 5,412 actual route options satisfied the signed identity and support tests. [Full finite mesh controls](CheckSignedMesh594.js) tested 2,000 families including 224 monochromatic cases; the *restricted* seed choices and remaining menus contained all 498,759 tested even prices in 1,889 nonempty bands. Synthetic geometries may contain dyadics, and the controls do not certify the physical transversal theorem or asymptotic hypotheses. We now have an actual rooted supply of adjustable switches and a mesh-based circuit criterion allowing very large prices. A physical clean connector or suitable single-circuit routing remains essential; no absolute ceiling or unrestricted solution is claimed.
