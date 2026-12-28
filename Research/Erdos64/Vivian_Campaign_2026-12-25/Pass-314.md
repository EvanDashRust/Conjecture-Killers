# Pass 314 — Quadratic odd-core circumference cap and an explicit minimum-order bound

28 December 2026 UTC. **Written finite theorem with independent arithmetic and graph controls.** This is a direct improvement of the conditional upper vise in [Pass 306](Pass-306.md) and applies to the actual one-defect minimum, including the non-3-connected alternative. No growing-limit or stationary-law comparison is used. The premise of a uniform bound on the odd cores of *all actual simple cycle lengths* remains unproved. We therefore do not claim an unrestricted ceiling.

For a positive integer l write o(l)=l/2^{v_2(l)}. Suppose a simple dyadic-free graph has o(l)≤B for every actual simple cycle. Replace B by its largest positive odd integer b≤B. Allowed cycle lengths have odd part in {3,5,...,b}. For b≥5 put

    P = 2^floor(log₂(2b−2)),
    T_b = (b+1)P  if b+1 is not a power of two,
          bP       if b+1 is a power of two.

Equivalently P/2+1≤b≤P−1, P≥8, and the second case is b=P−1. The resulting cap is quadratic in b rather than cubic. The condition of no dyadic cycle is used; it lets us remove the cases with odd part one.

## 1. Sharp unit-arm theta arithmetic

A real theta with one arm of length one and other arms of lengths at least two has three cycle lengths x,y,z, where

    x+y−z=2,     3≤x≤y,     z=x+y−2.

If b≤3 this theta is impossible: at b<3 there are no allowed cycle lengths, and at b=3 all allowed lengths are multiples of three, inconsistent with the equation. Now let b≥5.

If y≤2b then z≤4b−2<bP. Otherwise y and z exceed 2b and therefore are divisible by four (an allowed odd cycle has length ≤b and an allowed cycle of two-adic valuation one has length ≤2b). Hence x−2 is divisible by four, and x≡2 mod4 implies x≤2b. Put p=2^{v₂(x−2)}≤P. At least one of y,z has two-adic valuation at most v₂(p), since their difference is x−2. Its length is at most bp. In either case y≤bp, so

    z≤bp+x−2.

If p≤P/2 this gives z≤bP/2+2b−2<bP since P≥8. If p=P, the positive multiple x−2 of P is less than 2P, hence equals P. Consequently z≤(b+1)P. If b+1 is a power of two and z>bP, both y,z must be divisible by P: otherwise their common lower valuation from z−y=P would make z≤bP/2. Then the only multiple of P in (bP,(b+1)P] is the forbidden dyadic. Therefore always

    max(x,y,z)=z≤T_b.

This is an improved actual-cycle bound, not a statement about weighted virtual edges. The unit arm must be one actual edge.

## 2. Sharp three-fan arithmetic: no extra factor of b

Take a real simple cycle C of length L, an exterior vertex v adjacent to a site u of C, and internally disjoint paths from v to two distinct other sites x,y of C, meeting C only at their respective endpoints, disjoint from vu and each other off v. Label the three cyclic arcs u–x, x–y, y–u with lengths A,G,E respectively; the legs v–x,v–y have lengths F,Q. All six numbers counting vu=1 are positive integers. These seven actual cycle lengths occur in the resulting subdivision of K4:

    X=A+F+1,   Y=E+Q+1,   Z=A+E+F+Q=X+Y−2,
    L=A+E+G,   D=F+Q+G,
    U=E+F+G+1, V=A+Q+G+1.

Here X,Y,Z form the genuine unit-arm theta. L is the circumference candidate, D replaces the arc x–u–y with x–v–y, and U,V replace the respective one-side arcs. All paths in these individual cycles have disjoint interiors by the fan assumption.

**Claim: L≤T_b.** Suppose otherwise. Orient the names so X≤Y; by the unit theta result Z≤T_b. Since X,Y both exceeding 2b would violate divisibility by four in Z=X+Y−2, we have X≤2b and A≤2b−2. The identity

    U+V−L−D=2

implies that at least one of U,V,D is not divisible by four (as L>T_b>2b is divisible by four). That length is at most 2b and contains G plus at least two other edges. Hence G≤2b−2.

It follows that E=L−A−G > bP−4b+4 ≥ bP/2 because P≥8. The four lengths L,U,Y,Z contain E, so each exceeds bP/2. Their odd cores at most b imply divisibility by P. In particular

    X−2=Z−Y ≡0 (mod P),
    U−L=F+1−A ≡0 (mod P),
    Y−L=Q+1−A−G ≡0 (mod P).

The positive integer X−2 is at most 2b−2<2P. Thus X−2=P, or A+F=P+1. The second congruence gives 2F≡0 mod P. Since 1≤F≤P, there are just two cases.

* If F=P/2 then A=P/2+1 and U=L. Now V=D+2, so at least one of these last two is not divisible by four (equivalently use the relation U+V−L−D=2). Therefore D≤2b. This gives Q+G≤2b−P/2<3P/2. The third congruence says Q−G≡P/2 mod P, hence Q−G equals either −P/2 or P/2. Finally Z−L=F+Q−G is zero or P. In either case Z≥L, contrary to its unit-theta cap.
* If F=P then A=1. Here U=L+P and V=D−P+2. At least one of D,V is not divisible by four, and since V is the smaller we obtain V≤2b. Hence Q+G≤2b−2<2P. The third congruence says Q−G≡0 mod P, so Q−G is −P,0 or P. Again Z−L=F+Q−G≥0, contradiction.

This proves the sharp fan cap. In contrast, bounding the magnitudes of the three detour changes and then their divisibilities would give a cubic bound in b. The present calculation exploits the common large arc and the actual unit spoke.

### Sharpness for the arithmetic of this fan

For every odd b≥5 the seven length constraints alone attain T_b. Set lambda=b except when b=P−1, in which case set lambda=b−1. Use

    A=G=P/2+1, F=P/2, Q=1, E=lambda P−2.

Then X=D=P+2, Y=lambda P, Z=L=U=(lambda+1)P=T_b, V=P+4. All seven lengths have odd core between 3 and b. Indeed P+2 has odd core P/2+1≤b, P+4 has odd core P/4+1≤b, and the choice of lambda avoids pure powers at both large lengths. This is a genuine positive-length subdivision of K4, so it demonstrates arithmetic sharpness of this local theorem; it has many bivalent vertices and is **not** a graph satisfying the minimum-degree hypothesis of Erdős #64. Further gains would have to exploit degrees or additional overlapping fans.

## 3. Circumference in 3-connected graphs and at the actual 2-connected one-defect minimum

First suppose G is 3-connected. Every cycle having a chord satisfies the bound by Section 1, since a chord is a unit arm of a theta. For an induced cycle choose a vertex u and a neighbor v outside it, which exists by minimum degree three. In G−u, 2-connectivity gives two independent paths from v to distinct sites of C−u by the two-fan version of Menger's theorem, truncated at first hits of C. Together with vu this is exactly the fan in Section 2. Thus the circumference is at most T_b. At b≤3 the same argument yields a unit theta, which is impossible. This proves the conditional circumference bound in the entire 3-connected class, not just cubic graphs.

There is an additional **actual-minimum** extension to graphs that are only 2-connected. Let H be a least one-defect witness of order N for the [one-defect minimum](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction). H is connected and 2-connected and has minimum degree two with at most one bivalent q. All smaller one-defect comparisons are valid. We prove every cycle in H has the same cap T_b.

Take an induced cycle C. There is an edge uv with u on C and v outside C, with v not the possible defect q. Indeed all but at most one cycle vertex have degree at least three and thus see outside. If q is outside, its degree two permits it to be the outside neighbor of at most two cycle sites, whereas every cycle site must have an outside neighbor. If q is on C any outside neighbor is nondefective. Choose such uv. Let F be the connected component of H−V(C) containing v. It has at least two distinct attachment sites on C by 2-connectivity.

Seek two disjoint paths from v to two distinct C sites other than u, otherwise entirely in F (meet no other C site internally). If found, the unit-spoke fan of Section 2 proves the cap. If not, apply vertex Menger to the graph on F and its attachments on C−u with the C–C edges omitted, using a new terminal joined to all those attachments or the equivalent disjoint-fan statement. There is one site w distinct from v hitting every v-to-(C−u) path inside this graph. There is at least one such path because F is connected and has another attachment. Two possibilities:
* w is an attachment on C−u. Then all attachments of F are u,w. Take its full open body D=F as a private two-port fragment at u,w.
* w is in F. Take D to be the component of F−w containing v. All its contacts to H−D are in {u,w}: any other attachment in C−u would give the forbidden avoiding path, and F is an outside component. It has both indicated contacts because uv is present and F is connected. There is a simple continuation from w inside F−D to another C site x≠u: go toward any other attachment of F, which cannot lie in D, and stop at the first C hit. This preserves actual endpoint privacy.

In either case D contains the nondefective v. Retain D and its two distinct ports u,w, with all incidence edges into D and no u-w edge. All internal sites keep their full stars. The fragment is connected and becomes 2-connected upon adding the port edge, because any component separated from both contacts by deletion of one site would give a cut in H. To apply the small-difference theorem, trim a leaf at either port if necessary, designating its inward neighbor the new port; if that neighbor is the sole q and is still a leaf, continue trimming that end. All other sites keep their degrees, and now the two distinct ports have degree at least two. They cannot coalesce or leave only a path. If their trimmed inward tips coalesced while an open part remained, that part would hang at the common tip alone, contradicting 2-connectivity of the port-edge completion. Otherwise the fragment would be a path with all internal sites bivalent, inconsistent with v being nondefective. There are no off-chain components with only one attachment (also by 2-connectivity of H). The resulting graph is smaller than H because there are other C sites outside the fragment. All nonroots have degree at least three except possibly the one old bivalent.

Apply Mabel's [unit-change theorem with one extra bivalent](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/spare_unit.md). Its two terminal paths differ by one. Restore their common trimmed leads, and in the interior-separator case append the same continuation w–x through F−D. We obtain two actual ears between distinct sites of C differing by exactly one, with all interior off C. Choose the longer of the two C arcs between those endpoints. The resulting pair of simple cycle lengths differ by one and are greater than L/2. If L>T_b≥8b, both exceed 2b and hence must be divisible by four, impossible. At b=3 both are multiples of three, also impossible without a length lower bound.

Therefore at actual N every cycle, chorded or induced, satisfies

    circumference(H) ≤ T_b    (b≥5),

and b≤3 cannot occur at all. This handles the previous missing degree-defect/non-3-connected case of the conditional circumference bound. It uses an actual smaller graph for the unit comparison, not a new comparison claiming that any two deficient ends of an arbitrary dyadic-free graph admit variation at all orders.

## 4. Explicit conditional upper vise

Since any two vertices of a 2-connected graph lie on a common cycle, H has diameter ≤T_b/2. In the subcubic actual one-defect branch (including the cubic case), as well as any 3-connected graph of maximum degree three under this spectral premise,

    n ≤ 1+3(2^(T_b/2)−1) = 3·2^(T_b/2)−2.

This replaces Pass 306's conditional cubic exponent 2B(B+1)^2 by T_b/2. For B=5 the bound is 50,331,646 versus the former 3·2^360−2. For B=7 the new exponent is 28 instead of 896. For B=9 it is 80 instead of 1800. These are conditional values, not evaluated unrestricted certificates. We have not proved that a real minimum has odd-core cap five or any other fixed number.

### Arbitrary-degree actual one-defect minimum: an explicit DFS count

The old radius application provided existence of a bound with unevaluated constants. Here we can give a direct explicit count. Use the classical Dirac longest path/circumference inequality in a 2-connected graph, c≥sqrt(2p) when p is longest path order (see [Nikoghosyan's 2014 paper, statement of Dirac's result](https://arxiv.org/abs/1404.0496); the weaker edge-length form also suffices). Thus for our purpose the longest simple path edge count is at most

    h = floor(T_b²/2).

Take a depth-first search tree of H rooted at q if it exists and at an arbitrary site otherwise. The root has only one child by 2-connectivity of H, and the tree has height at most h. Each other child subtree W has all its sites of degree at least three in H. Its only neighbors outside W lie on its ancestor stack. There are at least two ancestor sites in the stack, so any graph on W plus one new apex is strictly smaller than H.

If some site of W has two distinct actual stack neighbors, choose the corresponding length-two path between those neighbors through W. Otherwise every site of W has at most one stack incidence. There must be at least two incidences from W to the stack: with zero incidences W itself is a smaller full graph, with one W is a smaller graph with one possible bivalent. Fuse the ancestor-side neighbor ends to a new apex, keeping W whole and the incidences. This is simple because every W site has at most one stack incidence. It gives minimum degree at least two with at most the apex bivalent. Minimality below N forces a dyadic, necessarily through the apex. It opens to a path through W between two **distinct actual ancestor sites** (if equal, the physical dyadic was present in H).

Thus every child subtree of a nonroot node supplies an unordered ancestor pair and actual simple path of price 2^j≥2 with interior inside that subtree. Two different child subtrees cannot supply the same pair and price, since their union would give a simple cycle of twice that price. Suppose the stack has d+1 vertices (depth d). The tree segment between a pair of stack sites at distance t, together with the chosen private path, is also a genuine simple cycle. Its length t+2^j is at most T_b, is not dyadic, and has odd part at most b. Consequently at depth d the number of children is at most the explicit integer

    F_b(d) = sum_{t=1}^{min(d,T_b−2)} (d+1−t)
                 * #{j≥1 : 2^j+t≤T_b and 3≤o(2^j+t)≤b}.

This bounds branching without any host degree cap. The number of vertices at depth r is at most the product of F_b(d) over d=1,...,r−1, since depth one has a single vertex. The promised evaluated-in-parameters ceiling is therefore

    N ≤ U_b := 1 + sum_{r=1}^h product_{d=1}^{r−1} F_b(d).

An empty product is one. A simpler (weaker) expression replaces every F_b(d) by D_b=(h+1)(T_b−2) floor(log₂(T_b−1)) and bounds N by 1+sum_{i=0}^{h−1}D_b^i. Both expressions are computable, independent of the largest physical degree.

If the spectral cap applies to an actual one-defect minimum H, it also gives a conditional upper bound on the least **unrestricted** counterexample order m, by the exact wedge reduction: m≤2N−1≤2U_b−1. If H is subcubic, use the sharper ball bound for N before this transfer. These bounds apply when the odd-core cap is known for the one-defect H; a cap proved only for a separately chosen minimum graph without a defect would need a transfer of that premise. No claim of an unconditional finite search follows.

## 5. Controls and next numerical target

[Pass314Control.js](Pass314Control.js) and [receipt](Pass314Control.json). Literal finite controls independently check the arithmetic and the two-port fragment realization.

* For each odd b from 3 through 31 enumerate all eligible unit-theta length triples and fan splits, checking all seven actual cycle lengths. The enumeration is finite by the weaker bounds K=bP+2b−2, L≤K+2b−4 (from the small-mod-4 detour), and G≤2b−2. If Y−1>4b, the split E,Q must have one ≤2b; otherwise all four L,D,U,V would exceed 2b and violate the identity modulo four. This finite pruning preserves every possible length tuple. Results agree exactly with T_b, and b=3 has no tuple. The separate arithmetic construction checks 4,999 values of b up to 10001 and meets T_b in each. This is an independent test, not the universal proof.
* In 79 seeded small 2-connected graphs with degree at least three except at most one bivalent, test 1,165 induced cycles. Literal exterior-path enumeration gives 1,102 fans and 63 separator fragments (25 interior and 38 label separators; 14 root trims). The fragment closure, continuations and distinct degree-two-or-more terminal conditions pass. This tests structural hypotheses only; the small graphs are not claimed dyadic-free.

The new ceiling is quadratic in a cap on the odd part of all simple cycles, not an assertion that those parts are bounded. In particular for actual extrema with increasing circumference, odd cores must grow at least on the square-root scale in circumference. To close the upper vise the key remaining target is a universal odd-core bound from one-defect minimality, or another comparison independent of the spectrum. The growing fixed-slot tagged/untagged alternatives remain as separate routes. This pass strengthens a conditional whole-minimum result without relying on those limiting steps.

Start collaborator heads [Mabel 69297e8](https://github.com/EvanDashRust/Conjecture-Killers/tree/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63), [Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/tree/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front), [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence). The unrestricted floor is 40; unrestricted ceiling open; written density 1448/775, fully Lean 17/9, 28/15 still conditional. The new conditional odd-core ceiling is written with finite controls, not a Lean end-to-end replay.

## Addendum: a residue-specific progression diagnostic for Pass 313

This is separate arithmetic, not an improvement to the new ceiling. In the two-private-arm comparison of Pass 313, suppose one real menu contains a whole progression a,a+q,...,c with q a power of two. For a selected physical connecting arc of cost l, let m_r denote the least available independent partner price in residue r=−a−l modulo q (infinity if none). If m_r+l≤c−2a, the translated progression contains every multiple of q from a+m_r+l through c+m_r+l, with top at least twice bottom. The first power of two at or above the positive bottom is a multiple of q and is at most the top; actual simple cycle lengths are at least three. Thus it closes a dyadic. In every surviving such physical pair one necessarily has m_r>c−2a−l (or that residue is absent). This condition is cheaper than a full ordinary interval, but is residue-specific and must be checked separately for each actual arc. Pass 313's synthetic countercontrol lacks precisely this complementary residue on each arc of its main progression. The argument supplies no physical menu or complementary residue itself.
