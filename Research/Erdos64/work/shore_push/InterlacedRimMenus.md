# Physical terminal paths from interlaced rim switches

Let `P` be a simple terminal path from `s` to `t`, and let `R` be the cycle obtained by adjoining the marked edge `e=ts`. Let `Z_1,...,Z_n` be mutually vertex-disjoint simple cycles avoiding `e`. Suppose each `Z_i` meets `R` in exactly two vertex-disjoint nontrivial path components. The edge-intersection description suffices in a cubic graph. At a shared vertex two pairs of incident edges chosen from three necessarily have a common edge. Write `d` and `b` for the shortest and longest physical terminal path lengths in the original graph without `e`, and `W=b−d`.

## The circuit count and the progression

Read the two shared arcs per rim as two encounters on the oriented circle `R`. Their four endpoints are distinct. The two remaining arcs of that rim reconnect these endpoints. Toggling the rim means deleting the two shared arcs and inserting those two remaining arcs. For a toggle set `S` the resulting edge set has total length

    |R| + Σ_{i∈S} δ_i,     δ_i = |Z_i| − 2|E(R)∩E(Z_i)|.

Every used physical vertex has degree two. Thus every component is a simple physical cycle, and exactly one contains `e`. The encounter circle may have consecutive encounters of the same rim. The intervening physical portion of `R` still contains at least one edge.

Form a symmetric binary matrix on `S`. An off-diagonal entry is one exactly when the two pairs of encounters alternate around `R`. A diagonal entry is zero if toggling that rim alone splits `R` and one if its individual toggle preserves one circuit. The number of components after toggling `S` is one plus the binary nullity of this matrix. Here is a direct verification of the circuit-nullity formula in this setting. Give every reconnected circuit one arbitrary bit. On the original encounter circle each visit has an incoming and an outgoing edge bit. At rim `i` the changes in bit at its first and second visits agree, since the transition pairs both incoming/outgoing incidences of one visit with those of the other. Call the change `x_i`. If `p` is the first incoming bit, the second incoming bit is `p+x_i+σ_i`, where `σ_i` sums `x_j` over interlacing `j`. Occurrences strictly between the visits contribute in pairs unless the other rim interlaces. A splitting transition joins the first outgoing bit to the second incoming bit, so `σ_i=0`. A nonsplitting transition joins the first incoming bit to the second incoming bit, so `σ_i+x_i=0`. These are precisely the kernel equations. Conversely, a kernel vector and a starting bit determine every edge bit consistently by changing the bit by `x_i` at each visit. The total change around the circle is zero and every reconnection joins equal bits. Thus the number of freely chosen bits is both the number of circuits and one plus the nullity. This is a special case of [Traldi's extended Cohn–Lempel equality](https://arxiv.org/abs/0903.4405).

If all individual toggles split, the full matrix is alternating. For rank `r`, there are nested nonsingular principal submatrices of all sizes `0,2,...,r`. Indeed, pivot on two indices with off-diagonal entry one. Their 2-by-2 block is nonsingular and its Schur complement is alternating of rank `r−2`. Lift the chain of nonsingular principal blocks from that complement, adjoining the two pivot indices. The block determinant formula gives nonsingularity at every lift. For common charge `δ` this gives actual terminal path lengths

    |P| + 2jδ,      0 ≤ j ≤ r/2.

In particular the path length uses `|P|`, since the marked edge is removed. `δ=0` can give repeated lengths. The charges add to the full physical cycle containing `e` only when the chosen matrix is nonsingular.

## Exact path and internal cycle spectra at rank zero

Rank zero means all individual toggles split and no two pairs of encounters alternate. Along `P` let `a,b,c,d'` be the four successive endpoints of one rim's shared arcs. Its two complementary physical paths are `a` to `d'` and `b` to `c`. Indeed these are the pairings closing the two separate components of `R` that remain after both shared arcs are cut. For each such path `Q` let `I` be its closed rail interval between its endpoints and let `g_I=|Q|−|I|`, where interval length counts edges. The full collection of `2n` intervals is laminar and has distinct endpoints. The inner interval `[b,c]` lies inside the outer interval `[a,d']`. If another rim is nested between the two visits, all four of its endpoints lie between `b` and `c`.

In the union of the physical rail `P` and these rims, the exact terminal spectrum is

    { |P| + Σ_{I∈A} g_I : A any antichain of the 2n intervals }.

An antichain consists of disjoint intervals, so all its replacements are independently traversable. Conversely, each maximal interval is a physical block attached to the rest of the rail only at its ends. A terminal path traverses these blocks in series. In each block it takes the complementary path connecting the ends, or uses the internal rail with its maximal strictly smaller blocks. Recursion proves the formula, including the cases when an endpoint equals a terminal. In particular it is legitimate to use the inner detour without the outer one.

In this same union, every physical cycle avoiding `e` uses one inclusion-maximal detour `I` and an alternate path between its ends. Thus the exact internal cycle spectrum is the union, over all `I`, of the sets

    { |I| + |Q_I| + Σ_{J∈A} g_J : A any antichain strictly inside I }.

This follows from the same series decomposition. A simple cycle visiting two disjoint series blocks would have to repeat an articulation. Inside an outer block a simple cycle either uses its detour or lies inside one smaller block. These internal lengths are directly constrained in a physically dyadic-free shore.

For a single rim put `h=|P[b,c]|` and let `u,v` be its outer and inner detour lengths. Then `g_outer=δ−(h+v)`, and `δ=g_outer+g_inner+2h`. Thus an odd rim has opposite-parity gains and at least one nonzero gain. This holds irrespective of whether `P` is extremal.

Comparing the outer and the inner splice directly gives a bounded difference `η=g_outer−g_inner=δ−2v`: the two routes within the footprint are the two arcs of the actual rim between `a,d'`. For an odd rim, `|η|` is a positive odd integer at most `K−2`. In any antichain of `w` complete rim footprints, independently take the shorter or longer of the two arcs. After grouping by absolute difference this gives an arithmetic progression with at least `1+ceil(w/floor((K−1)/2))` terms and odd common difference at most `K−2`. Interlacement outside the chosen antichain is immaterial.

Suppose the rank-zero rims are odd and have length at most `K`. For the maximal outer interval of each laminar component let `m` be the number of its rims including its root. Its rail length is at least `4m−1`, since it contains `2m` nontrivial shared arcs with a separating edge between consecutive arcs. The outer detour has length at most `K−3`. Among the three options consisting of the unchanged rail and the root's individual outer and inner detours, the difference between the longest and shortest is at least `max(1,4m−K+2)`. Options for distinct maximal intervals combine independently. Therefore

    W ≥ Σ_components max(1,4m−K+2) ≥ 4n/(K−1).

For the last inequality, `max(1,4m−K+2)≥4m/(K−1)` follows on the two sides of `4m=K−1`. The same bound holds whenever the unchanged rail and the two alternatives have unequal lengths in each maximal region, including when every charge is nonpositive.

There is also a lower bound on the **number of distinct terminal path lengths**, without using the numerical spread. Put `h=ceil((K−1)/4)`. Regard the complete rim footprints as the nodes of their containment forest, and mark the largest depth class modulo `h`. This marks at least `ceil(n/h)` nodes. From a marked node to any nearest marked descendant the original depth difference is exactly `h`, because an ancestor at every intermediate depth exists. Disallow detours of unmarked nodes. At a marked node allow either of its two complete physical rim arcs between its extreme feet, or, when it has marked descendants, an expanded route along the rail that traverses every nearest marked descendant block with independent choices there.

The two short routes have different lengths by oddness and each has length at most `K−1`. Every expanded route has length at least `4h+1`. To see this, fix one of the nearest marked descendants `j`, and follow its chain of `h` strict ancestors up to the current marked node. The left and right shared arcs of these `h` ancestors survive on every expanded route, since none of the other nearest marked descendant footprints contains an endpoint of one of those arcs. On the left there is also a nonempty connecting path from the end of each shared arc to the start of the next left shared arc (finally to `j`'s left terminal). On the right the same holds with the order reversed. Each shared arc and connecting path has at least one edge. Finally, the actual route between the two terminals of `j` is nonempty. Thus both short alternatives are shorter than all expanded routes.

For finite nonempty integer sets, `|A+B|≥|A|+|B|−1`, as seen by increasing the first summand through its ordered set and then the second. Apply this in series to the nearest marked descendants. If such descendants have menus `S_j`, their expansion contributes at least `1+Σ_j(|S_j|−1)` lengths; the marked node itself contributes two additional shorter lengths. A marked leaf contributes its two distinct arc lengths. Combining the maximal marked nodes in series gives

    |S(H)| ≥ 1 + ceil(n / ceil((K−1)/4)).

More precisely one can exhibit one pair of lengths per marked node, such that their endpoints belong to `S(H)`, their positive difference is odd and at most `K−2`, and the open intervals between those endpoint pairs are mutually disjoint. Each leaf supplies its two arc lengths. At an internal node place its new pair below every expanded value. In a series composition, translate the pairs from each consecutive block by fixing the earlier blocks at their maximum and the later blocks at their minimum. The translated ranges have disjoint interiors. This proof uses only laminarity of the complete footprints and the presence of two nontrivial extreme shared arcs, so it also applies to such footprint families with individually nonsplitting transitions.

Oddness matters for this positive width conclusion. Take a rail with shared arcs `ab,cd'` of length one and intervening rail segment `bc` of length three. Supply independent outer and inner complementary paths of lengths five and three. The resulting rim has length ten, its toggle splits with charge six, and both rail detours have gain zero. Its local internal simple cycles have lengths six and ten. Arbitrarily many disjoint copies in series still give only one terminal path length in the union. This example concerns what the switch geometry alone forces.

## Width control for general contacts

The following argument allows interlacing, either singleton transition, and any number of contacts. Let `n` vertex-disjoint odd cycles of length at most `K` each meet `P` in at least two distinct vertices. Split each cycle into pieces at consecutive contacts with `P`. Some piece differs in parity of length from the rail distance between its endpoints. Otherwise summing all parity equalities would say the cycle is even, since each endpoint coordinate occurs twice. The selected piece is a physical detour `Q_i` internally disjoint from `P`. Its length is at most `K−1`, or at most `K−3` in the two-nontrivial-arc setting above. All `2n` endpoints are distinct. Write `L` for either applicable bound, `I_i` for its rail interval and `w_i=||Q_i|−|I_i||≥1` for its absolute gain.

For every set of mutually disjoint intervals the sum of their weights is at most `W`. Indeed, using all positive-gain detours gives one terminal path and using all negative-gain detours gives another. Their difference is exactly the sum of absolute gains. Also each interval contains at most `L+w_i+1≤(L+2)w_i` integer sites. Take an inclusion-minimal subfamily of closed intervals covering their whole union on the real line. It has multiplicity at most two. If three of its members shared a point, discard a contained interval or sort by left endpoint. In the latter order the right endpoints also increase, and the two outermost intervals cover the middle one. Therefore the cover intervals color with two disjoint subfamilies, for instance by greedy coloring in left-endpoint order. The cover contains all `2n` endpoints, so

    2n ≤ Σ_cover (|I_i|+1) ≤ (L+2) Σ_cover w_i ≤ 2(L+2)W.

This proves `n≤(K+1)W` for general contacts and `n≤(K−1)W` for the two-arc case. For a geodesic `P` one has `|I_i|≤|Q_i|≤L`. At most `L` such intervals can cover any one point: their left endpoints are distinct integral sites, and all endpoints are distinct, so any common intersection with at least two members contains an open segment. Coloring into `L` disjoint subfamilies gives `n≤LW`. Only the contact count concerns the selected `P`. Short rims missing that path have not entered the estimate.

The extreme-foot argument improves the constants. For each odd contacting rim take its first and last contact on `P`. Let `J_i` be the closed interval between these contacts and `a_i` the smaller of the lengths of the rim's two arcs between them. Either whole arc can replace the rail span. Although its interior may revisit sites of `P[J_i]`, all of those sites were omitted from the route. Let `w_i` be the spread of these two arc lengths and `|J_i|`. The rim is odd, so `w_i≥1`. Also `|J_i|≤w_i+a_i≤w_i+floor(K/2)`. On every disjoint span subfamily the sum of the `w_i` is at most `W`, by independent choices of the longest and shortest local options. The same minimal-cover argument now bounds the total number `A=Σ_i |V(P)∩V(Z_i)|` of contact sites, counted once each by disjointness, by

    A ≤ 2(floor(K/2)+2) W.

Consequently in the two-nontrivial-arc case `4n≤2(floor(K/2)+2)W` holds for all interlacements and both singleton transition types. The rank-zero estimate improves this constant. For arbitrary contacts we still have `2n≤A`.

## Distinct-length bound for general interlacement

Return to two nontrivial shared arcs per odd rim and put `m=|S(H)|`. Let `G` be the circle graph of alternating encounter pairs. Its independence number satisfies `α≤ceil((K−1)/4)(m−1)`, since the footprints in an independent set are laminar and the marked-depth proof applies with either singleton transition type.

In a clique of order `k`, choose one off-rail complementary arc of length `u_i≤K−3` per rim. The order of their rail endpoints is `p_1<...<p_k<q_1<...<q_k` in integer coordinates along `P`. Indeed the encounter intervals cross pairwise and the chosen endpoints lie in their respective encounters. For `i<j`, travel along `P` to `p_i`, take ear `i`, use `P` backwards to `p_j`, take ear `j`, then follow `P` from `q_j` to `t`. This simple path has length

    |P| + u_i + u_j + (p_i+q_i) − (p_j+q_j).

With `i=1` fixed, the integers `p_j+q_j` increase by at least two with `j`. For any fixed observed path length they must lie in an interval of at most `K−3` integer values, since `1≤u_j≤K−3`. Thus no observed length appears for more than `ceil((K−3)/2)` choices of `j`, and `ω≤1+ceil((K−3)/2)m`.

For splitting singleton transitions only, the clique bound improves to `ω≤2m`. Every even principal submatrix of a clique is nonsingular over the binary field: its matrix is `I+J` where `J` is all ones, and its square is the identity. Separate positive and negative charges, which are all nonzero by oddness. Choose nested even sets separately of each sign. The resulting `floor(n_+/2)+floor(n_-/2)+1` lengths are distinct, hence `ω≤2m`.

Finally `n≤αχ(G)`, and the chromatic number of a circle graph is `O(ω log(ω+1))` by [James Davies, Improved bounds for colouring circle graphs](https://arxiv.org/abs/2107.03585). Combining gives `n=O(K²m² log(Km))` for arbitrary singleton types and `n=O(Km² log(m+1))` for splitting singleton transitions. These conclusions use the number of distinct terminal lengths even when their numerical range has arbitrarily large gaps.

The independent finite check `python work/shore_push/interlaced_rim_check.py` compares edge-component unions against binary row reduction for every ordered encounter pairing and every choice of the three reconnections through five rims. All 238,575 cases agreed.
