# Pass 318 — Degree-independent circumference closure from the number of odd cores

28 December 2026 UTC. **Written finite theorem, with independent arithmetic and finite physical controls.** This closes the exact equal-price exterior-ear alternative left in [Pass 317](Pass-317.md) at the actual one-defect order minimum, not just in the cubic branch. The resulting circumference bound uses only the **number** of distinct odd cores of actual simple-cycle lengths, with no bound on their magnitudes, vertex degrees, or on the lengths of individual exterior paths. Combining it with the finite minimum DFS comparison gives a computable conditional order ceiling for the unrestricted problem, if a uniform count bound on that minimum can be proved. The count bound itself is not established.

Write o(l)=l/2^{v_2(l)} for the odd part of a positive length. Let S be the set of odd cores of all actual simple cycles of a graph, and s=|S|. All ordinary integer lengths below count **physical** edges. Define

    M(s)=3s²+2,
    T(s)=2 M(s)(s²+s−1)+1,
    K(s)=2s[1+T(s)²].

Here s≥1. The function K(s) is a polynomial of degree nine.

## 1. Fixed difference, different scales

For a fixed nonzero integer δ, there are at most 3s² ordered pairs of positive integers (A,B) with A−B=δ and o(A),o(B) in S. Indeed for fixed odd b_1,b_2 from S write

    b_1 2^a − b_2 2^b = δ,    a,b≥0.

If a<b then a=v_2(|δ|) and the other term is uniquely determined. If b<a the same argument determines b. If a=b, the equation is (b_1−b_2)2^a=δ, giving at most one solution (none if b_1=b_2). This proves the bound, including either sign of δ and without a magnitude bound on b_1,b_2.

A useful rectangular version of [Pass 317, §1](Pass-317.md) follows. Suppose distinct integer row parameters u_i and distinct integer column parameters v_j give positive sums u_i+v_j, all with odd parts in S. If we have q rows and q columns then

    q < s(s+1).

Indeed color a cross edge by its odd part. For each pair of rows and one color b there is at most one column with both cross edges of that color, because their nonzero difference fixes the smaller exponent in the difference of two powers of two times the SAME b. For every column at least (q²/s−q)/2 row pairs have equal color, by Cauchy–Schwarz. Counting by row pairs and colors gives q(q²/s−q)/2≤s q(q−1)/2, yielding the assertion. The row and column parameters need not be positive or sorted, only their sums positive and the parameters distinct within each side.

## 2. Remove the uniform-price restriction on active ears

Take a simple cycle C of length c. A private ear is a simple path between two different sites of C, meeting C only at those sites and using no C edges. Chords are private ears of length one. Let P_1,...,P_k be ears with pairwise distinct boundary tips and pairwise vertex-disjoint interiors. For each ear choose its shorter C arc (breaking any tie), of length d_i. Call the ear strictly shortening or **active** if its physical length h_i<d_i. The lengths h_i may be arbitrarily unequal.

**Theorem.** If all k ears in the family are active, then k≤K(s).

As in Pass 317, let r be the maximum number of their chosen shorter closed arcs that are vertex-disjoint. The corresponding strict replacements on C are independent. The sum of the positive savings d_i−h_i over these r arcs is strictly below c. Performing floor(r/2) of the smallest savings one at a time produces floor(r/2)+1 distinct actual cycle lengths in (c/2,c], hence that many different odd cores. Therefore r≤2s−1. Cut the circle at any one site and use the earliest-right-endpoint greedy rule on the arcs not containing that site. At most r+1≤2s actual stabbing sites meet all the shorter arcs.

One stabbing site p meets at least k/(2s) arcs. Discard the one possible ear having p as an endpoint. All remaining arcs in this class have p strictly inside them, so their endpoints lie on the two rails going in opposite directions from p, at positive, distinct rail coordinates x_i and y_i, each strictly below c/2, with

    d_i=x_i+y_i≤c/2.

Sort by increasing x_i, and select a longest monotone subsequence of the y coordinates, of length t. By Erdős–Szekeres, the number of retained ears before this thinning is at most t². On the selected subsequence set

    z_i = x_i+y_i       if y is increasing (nested),
          x_i−y_i       if y is decreasing (crossing),
    u_i=h_i−z_i,   v_i=h_i+z_i.

In both cases z_i strictly increases. For i<j the two private ears together with the two disjoint rail segments between their ends give an actual simple cycle of length

    A_ij = u_i+v_j.

No virtual edge or repeated cycle vertex is used here. If y decreases, the four tips alternate on C: the complementary two C arcs also link the two ears in one simple cycle. This second length is

    B_ij = c+v_i+u_j.

If y increases, we instead use the two cycles consisting of one ear and its shorter or longer C arc, of lengths v_i and c+u_i. Crucially strict activity implies u_i<0 and v_i<c in this nested case.

We now show that each value of u or v is repeated at most M(s) times, even though the ear prices vary.

* **Nested, u fixed:** choose the earliest index i with that row value. For every later j with the same u, both v_j and u+v_j are cycle lengths, having the fixed nonzero difference u. Their v_j values are distinct because z_j strictly increases within a repeated-u group. Section 1 gives at most 3s² such later indices. Nested repeated v is analogous: use its latest index j, and compare c+u_i with v+u_i for each earlier i of the group. Their difference c−v is positive, and the u_i are distinct.
* **Crossing, u fixed:** each index j that is neither first nor last in its group gives cycle lengths u+v_j and c+v_j+u, by A from an earlier member and B to a later member. Their difference is c and the v_j are distinct. Hence the group has at most 3s²+2 sites. For a repeated v group, use a later member in A and an earlier member in B to get u_i+v and c+v+u_i at each intermediate member. Again the u_i are distinct.

The maximum repetition is therefore M(s) in both cases. Use the first and last floor(t/2) indices; thin the former to distinct u_i rows and the latter to distinct v_j columns. There are at least ceil(floor(t/2)/M(s)) parameters on each side. Every cross sum is an actual length A_ij. By the rectangular assertion in §1, floor(t/2)≤M(s)(s²+s−1), so t≤T(s). Returning to the stabbed arc class gives k/(2s)−1≤t²≤T(s)², establishing k≤K(s).

This removes the bounded-price alphabet in Pass 317 completely: any bank of disjoint **strictly shortening** ears has this count bound, even with enormous or distinct h_i. Equal-price ears were not counted. In particular all chords are active in a simple graph, since their endpoints cannot be consecutive on C. The next two sections deal with the possible rigid equal-price exterior components without assuming that a rigid ear itself can be changed.

## 3. Every exterior component away from the genuine defect contains an active ear

Assume the least order N of a graph with minimum degree at least two and at most one bivalent vertex, but no dyadic simple cycle, is finite. Let H be an actual order minimum. Use the [one-defect reduction and terminal comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/terminal_comparison.md). H is connected and 2-vertex-connected, and if a bivalent vertex q exists it is unique. These properties follow at the order minimum by taking a component on the side of a cutvertex avoiding q, pruning the cutvertex if it is a leaf in the retained graph. Let C be a longest cycle of H, length c. It has c≥5: a longest triangle in a 2-connected graph with additional vertices has an exterior ear of length at least two between two tips, producing a cycle of length at least four; a triangle alone has three bivalents. Squares are already excluded.

For a component U of H−V(C), write A=N_H(U)∩V(C) for its DISTINCT boundary tips. In a 2-connected graph |A|≥2. For each pair of tips use a simple path through the connected U as an ear. By longest-cycle maximality every such ear has length at most their shorter C distance. The claim is that if U does not contain q (or H has no q), at least one of its ears is strictly shortening. We prove this by the number of tips, not by the number of boundary edges.

### At least four distinct tips

Choose any four different tips, attach them as four leaves by one real edge each to a tree in U connecting their inner ends, pruning unused tree leaves. Among four sites on a circle some three lie in a closed semicircle: split at any one of them and the opposite position; at least two others lie in one half. Name those three a,b,d in their order along that semicircle. Then

    dist_C(a,d) = dist_C(a,b)+dist_C(b,d),

where dist_C denotes shorter-arc distance. The tree metric on the three distinct leaves has a strict triangle inequality in exactly the opposite direction: its a-d path avoids the third leaf b, so the sum of a-b and b-d tree distances exceeds its a-d distance. All three tree paths are genuine ears with lengths at most their C distances. If all were equal to those distances we would have a contradiction. Thus at least one is active. This argument has no bound on the degree of the tree and tolerates shared inner tips of the real contact edges.

### Two distinct tips

We use a smaller-order terminal comparison in a slightly reusable form. Take a connected nonempty physical set W off two distinct terminals x,y, with all sites of W of full host degree at least three and all its host neighbors outside W in {x,y}. Assume both terminals contact W, and no possible bivalent q is in W. Retain all edges inside W and to x,y, omitting an x-y edge if one exists. Suppose |W|+3<N; this is certainly true whenever W⊆U as above, because c≥5.

If a terminal has only one edge into W, trim that single lead, recording its length one and using its inward end as terminal. The two new terminals remain distinct. The only possible coalescence would be that both original terminals are leaves with one common inward end w. In this case W−w is nonempty since the lone w cannot have full degree at least three from just x,y. Deleting w would separate W−w from the rest of H, contrary to 2-connectivity. In the trimmed graph both terminals have degree at least two, all other sites have degree at least three, and it is dyadic-free as a physical subgraph of H. It is connected: trimming a leaf cannot disconnect the remaining piece.

If its terminals are nonadjacent, add a direct edge between them. This yields a smaller minimum-degree-three graph (both terminals received one degree, all others already have full degree), and so by actual order minimality it has a dyadic. That cycle uses the added edge, giving an original odd terminal path length D−1. If the terminals are adjacent, use their existing unit edge as an odd path. In either case adding instead one fresh bivalent connected to both terminals produces a smaller one-defect graph. Its dyadic must use the new site, so gives an original even terminal path length E−2. Both comparisons are smaller than N by the size inequality above; we do not rely on any conjectural detour margin. The two original paths have different parity; restore both recorded leads at fixed cost. Both are real x-y passages through W, with unequal lengths. The arguments require full degrees in W and that its exterior contacts are ONLY x,y; we never apply them to a damaged or partial body.

For |A|=2 apply this result with W=U and x,y its two boundary tips. Both resulting paths are ears of C, so both lengths are at most the shorter C distance. Their unequal lengths imply that one is strictly shorter. This works even when U attaches by several edges at either x or y, and regardless of internal degrees.

### Three distinct tips: actual virtual-triangle comparison

Let A={a,b,d}. Put J on U and the three tips, with all interior edges and all real contact edges. Omit edges between the tips (we are finding ears avoiding C interiors); complete these tips to a virtual triangle to obtain J^+. These three virtual edges are used only in connectivity and are never counted as physical passage lengths.

J^+ is 2-vertex-connected. After deleting any one site, any remaining component in U must have an actual connection to a surviving tip, since H minus that site is connected and all exits from U go through A. The surviving tips are connected by the virtual triangle. This gives the one-deletion criterion. There are at least four sites in J^+.

If J^+ is not 3-vertex-connected, take a separating pair x,y. The surviving tips are nonempty and lie in the same component by the triangle edges. Choose another component W. It is entirely in U, and all its H neighbors outside W are among x,y, since it avoids all surviving A. Each of x,y contacts W, by 2-connectivity of J^+. Now use the just-proved smaller-order terminal comparison on W with x,y. It produces unequal simple passage lengths through W.

There are two vertex-disjoint links from {x,y} to two distinct sites of A in J^+, by 2-connectivity and set-to-set vertex Menger (allow a trivial link for an overlap of the sets; in the one-overlap case delete that common vertex and link the other source to a remaining tip). The links can be taken to stop at their first tip. They cannot enter W: the only two exits are x,y, one is occupied by the other link and the other would repeat their own starting site. They use no virtual triangle edge because those edges only join tips. Thus they are fixed real links with interiors in U, disjoint from the variable passages. Append them to either of the unequal x-y paths, making two unequal real ears between the actual distinct tips of C. The shorter is active. This is a genuine smaller comparison inside a separator, not an assumption that all pairwise path menus are independent.

Suppose instead that J^+ is 3-vertex-connected. If there is a cycle D in J meeting A in at most one site, use three vertex-disjoint paths from D to the three distinct tips A in J^+, with different contact vertices on D. If the unique overlap point a exists, take its trivial link and use 2-connectivity after deleting a for the other two disjoint links. Otherwise use 3-connectivity directly. Trim at the last contact with D and the first contact with A; no virtual edge remains and all links have their interiors in U−V(D). Among three distinct contact vertices on D one can choose two with unequal cyclic arc lengths. If D contains a tip a, require one of the two contacts to be a; at most one other vertex is antipodal to a. Joining those two actual links by each of the arcs of D gives two ears between distinct actual C tips, avoiding every other C tip in their interiors, and their lengths differ. Consequently one is active.

Such a D exists if U has a cycle. If U is a tree and some tip has two or more distinct neighbors in U, the tree path between two of them and the two contact edges give D with exactly that one tip. If neither condition holds, U is a tree with exactly three boundary edges, each from a different tip. Write w=|U|. Its full host degree sum is 2(w−1)+3=2w+1≥3w, so w=1. (This uses only minimum degree three in U, not that the host is cubic.) The single exterior vertex has three distinct C neighbors and gives a two-edge ear between any two. In a longest cycle their shorter C distance is ≥2. Equality would make a square on two C edges and the ear, impossible in H. Thus each such pair gives an active ear.

This completes the proof for three boundary tips. Notice that the possible genuine defect q was excluded only in the one component being tested. The proof requires neither cubicity nor 3-connectivity of H itself. It closes the precise rigid-ear loophole at exterior components with any prescribed finite or unbounded number of real contact incidences.

## 4. Bound the number of distinct contacts without a degree cap

There is a short arithmetic way to control how many different C tips can be connected through one fixed tip, even if the host has high vertices or many exterior components touching the same tip. Let L(C) denote the set of distinct lengths of all actual simple cycles of H (their maximum is c), and set

    ell = 1+floor(log₂ c),
    D_c = s² ell².

Every odd core can occur at no more than ell different lengths up to c, so |L(C)|≤s ell.

Fix a tip p on C, and consider every other real C vertex q joined to p by any private ear, across any exterior component or chord. Orient the circle and let t in [1,c−1] be the forward distance p→q. Choose one such ear of length h. Appending its two complementary C arcs separately gives actual simple-cycle lengths A=h+t and B=h+c−t. Then

    t=(c+A−B)/2.

Every ordered pair (A,B) from L(C) determines at most one q (one forward distance), even at the antipodal site A=B. Thus at most |L(C)|²≤D_c different q can co-occur with p on any such private ear. This is an upper bound on distinct tips, not on incidences, paths, edge degrees, or the number of components with the same label.

Call a carrier either a chord with its two boundary tips, or a whole connected component U of H−V(C) with its set of distinct boundary tips. Every two tips of the same carrier admit a private ear: the chord itself or a path through U. Hence every individual carrier has at most D_c+1 distinct tips. Moreover all tips of all carriers touching a given p lie in a set of at most D_c+1 sites, by the fixed-p bound. Crucially this is true **simultaneously** across all components and even arbitrary shared high sites.

Choose a maximal collection of **active** carriers with pairwise disjoint boundary tip sets; each active carrier admits a strictly shortening ear. Each chord is active. Different whole components have disjoint interiors. Picking one active ear in each chosen carrier supplies a disjoint family with distinct tips as in §2, so the collection has size at most K(s).

Every other active carrier has some tip in a chosen carrier, by maximality. The chosen tip sets have total size at most K(s)(D_c+1), and every other active tip is one of at most D_c+1 co-neighbors of one of these chosen tips. Therefore all active carrier tips together number at most

    K(s)(D_c+1)².

This charges contacts by DISTINCT labels, rather than multiplying by the maximum degree. It bypasses the problem of many outside components with a shared high tip. By §3 every outside component not containing q is active; there is at most one exceptional component containing q, with at most D_c+1 tips. Every vertex of C except possibly q itself has an unused incidence in the host, since its degree is at least three. Such an incidence is either a chord or belongs to a whole exterior component. Hence

    c ≤ 1 + K(s)(D_c+1)² + (D_c+1)
      ≤ 1 + (K(s)+1)(1+s² ell²)².                       (1)

This is already an effective scalar inequality depending only on s. In particular it is not necessary to prove separate high-degree control or to replace the actual graph by a cubic quotient.

For clarity give a coarse closed-form polynomial. For integers j≥0, j+1≤6·2^(j/8). Check j≤15 directly (equivalently (j+1)^8≤6^8·2^j); thereafter (j+2)/(j+1)≤17/16<2^(1/8) yields induction. Thus ell≤6c^(1/8). Since c,s≥1,

    1+s² ell²≤1+36s² c^(1/4)≤37s² c^(1/4).

Insert this into (1), and use 1≤sqrt(c). We obtain the explicit conditional circumference ceiling

    C_s = [1+1369 s⁴(K(s)+1)]²,
    c ≤ C_s.

The degree of this polynomial in s is 26. The displayed scalar inequality (1), which only costs a polylogarithmic factor times a polynomial of degree thirteen in s, is considerably sharper and can be tested exactly whenever s is known. No uniform s is claimed. Unlike the diameter-based count ceiling in Pass 315, the bound applies to the actual one-defect minimum of **arbitrary degree and connectivity two**, and it eliminates the rigid-geodesic exception by actual finite comparisons.

## 5. Conditional unrestricted vertex ceiling from the count, with exact DFS branching

Keep H the actual one-defect order minimum, N=|H|. Combine the preceding circumference cap C_s with the [Dirac longest-path inequality and DFS transfer in Pass 314](Pass-314.md). In a 2-connected graph of circumference c the height of any DFS tree is at most h=floor(C_s²/2), by the classical c≥sqrt(2p) inequality in terms of longest path order p (using a weaker edge-length version also suffices). Root the DFS at q if present, otherwise at any vertex. The root has one child by 2-connectivity.

For a child subtree W of a nonroot vertex, all its sites have full degree at least three and its only outside neighbors are on the proper ancestor stack. There are at least two ancestor-label sites. Either a single W site is incident to two distinct stack sites, giving a length-two path between them, or each W site has at most one stack incidence. In the latter case there must be at least two crossing incidences, since otherwise W alone is a smaller graph with at most one bivalent. Fuse the stack ends of those incidences to one fresh apex while retaining W. The comparison is simple, smaller than N, and has at most one bivalent (the apex if its degree is two). It yields a dyadic via the apex, which opens to a physical path of length a power of two between two distinct actual stack sites. If the two sites agreed, the opened path would already close to a physical dyadic in H. Consequently each child supplies an ancestor pair together with a physical power price 2^j. Two distinct children cannot supply the same pair and price, as the two private paths would close at twice that price. The ancestor tree segment between the pair, of length t≥1, closes one of the private paths to an actual cycle of length t+2^j.

For any fixed t and any allowed odd core b there are at most three possible powers 2^j with o(t+2^j)=b, by the fixed-difference statement of §1 applied to b2^k−2^j=t (the second odd part is one, so fix that value in the arithmetic proof; it need not belong to S). Thus for a given unordered ancestor pair there are at most 3s such prices. At depth d≥1 the stack has d+1 labels, so the number of child subtrees satisfies the explicit count

    B_s(d)=3s·binom(d+1,2).

This no longer depends on the magnitude of the spectrum and is sharper than counting all powers up to the huge cap C_s if the spectrum count is small. Therefore

    N ≤ 1 + sum_{r=1}^h product_{d=1}^{r−1} B_s(d).

Empty product is one. Equivalently each level-r product is (3s/2)^(r−1)(r−1)! r!, an integer. A simpler bound uses B_s(h) at every level. The original least unrestricted counterexample size m satisfies m≤2N−1 by identifying the bivalent sites in two copies of H when needed; if no defect already m≤N. We thus obtain a computable **conditional unrestricted order ceiling depending only on the number s of odd cores at a corresponding actual one-defect minimum**. The order proof tracks the actual graph, not a sequence of hypothetical ever larger minima. If H is cubic 3-connected, the Liu–Yu–Zhang long-cycle theorem gives the much better conditional n≤floor(C_s^(5/4)).

No fixed universal value of s has been proved. Establishing any absolute count bound, even without a magnitude bound, would suffice for a finite search by this route. Conversely the argument yields new necessary conditions on any hypothetical growing family at the actual minima, not a finite unconditional ceiling.

## 6. Controls and scope

[Pass318Control.js](Pass318Control.js) and [receipt](Pass318Control.json) check:
* 245,520 fixed-difference power pairs with odd multipliers through 31 and exponents through 30, including both signs and equal odd multipliers.
* 3,798 monotone-variable-price matrix fixtures, 676,040 pair-cycle length identities, 2,507 repeated row/column groups (with deliberately forced equal row/column cases), and 592 rectangle nonrepetition checks.
* 496 literal cycle/exterior fixtures passing their longest-cycle filter, 73 actual ear lifts, and 2,628 contact image checks, including both active and inactive components. These fixtures need not have full degrees or dyadic exclusion; they test physical geometry and coverage, not the minimum-comparison claim.
* Four explicit two-terminal bodies with leaf-trim variants, and one three-contact network with a two-vertex separator and real unequal passage transfer.
* The 3,001 integer logarithmic-bound checks, 12,000 DFS one-color price checks, and example polynomial caps in exact integers.

The structural proofs are written mathematics with the cited physical minimum dependency, not a new Lean replay. All fields in the receipt are finite controls; they do not claim an unconditional spectral bound or a solution. Watch for the distinction between **one component containing the actual possible defect**, which is charged once in (1), and boundary vertices that lose degree in a subgraph, which are handled by the explicit added-edge/added-bivalent comparisons.

This pass removes the largest previously open ambiguity in the spectral approach: we no longer need bounded odd-core magnitudes, bounded ambient degree, a cubic host, a chord-rich longest cycle, or to assume strict shortcuts for all external ears. The actual one-defect minimum and its two-/three-contact comparison supply active carriers. The remaining central obligation is a uniform control on the number of different odd cores or a different argument forcing a dyadic before the count can grow. We do not promote this conditional result into an unrestricted ceiling.

Collaborator heads at start: [Mabel 69297e8](https://github.com/EvanDashRust/Conjecture-Killers/commit/69297e84f5cc786c83a8a959975ac6d35f89bef2), [Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). No different branch result inferred. Unrestricted Erdős #64 remains open.
