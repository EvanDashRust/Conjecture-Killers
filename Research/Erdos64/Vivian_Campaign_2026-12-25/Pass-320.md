# Pass 320 — Edge-local spectral concentration at the actual unrestricted minimum

28 December 2026 UTC. **Written finite upper-side result with exact controls.** The preceding spectral-count ceiling (Pass 318 and its addendum) assumed a count of odd cores globally at a minimum in the enlarged one-defect class. Here we remove both that transfer and the need to control a global cycle spectrum. A conditional ceiling for the ACTUAL least unrestricted minimum now follows from three local families of cycles through edges of just one longest cycle. Even polylogarithmic growth of those local counts would suffice, rather than a uniform absolute cap. The same result yields an unconditional necessary concentration statement for any hypothetical large minimum. The remaining obligation is to prove adequate local spectrum bounds, or force an exact dyadic through another argument. No unrestricted ceiling or solution is asserted.

We also isolate the exact binary-savings test on the real power-ear bank. This gives a directly checkable sufficient route for a dyadic, with no claim that the necessary residue budget is always paid.

## 1. Three edge-local families, instead of the whole spectrum

Fix a longest simple physical cycle C of length c, in a graph with no dyadic cycle. Here every path named as an ear meets C only at its two distinct tips and has no edge in C. The power price of an ear is its physical length, a power of two including one for a chord. An ear is strictly shortening if its price p is less than the length of its shorter C arc. For each real edge e of C consider the following sets:

* S_1(e): the odd parts of lengths of actual cycles consisting of one ear of arbitrary price plus one C arc, and containing e.
* S_2(e): the odd parts of actual cycles consisting of two private ears of the same power price with distinct tips and disjoint interiors, together with two disjoint intervening C arcs joining them into one cycle containing e.
* S_3(e): the odd parts of actual cycles obtained from the whole C by a family of independent strictly shortening power-ear replacements along vertex-disjoint shorter arcs, retaining e. Empty replacement is allowed.

Let s_i=max(1,max_{e in E(C)} |S_i(e)|). Padding by one just handles an empty family. These are three specific, physically defined families of cycles through particular edges, not the count of odd cores of all cycles of G. A cycle whose length has odd part b and is at most c has one of at most

    ell = 1+floor(log₂ c)

values with that odd part.

### Fixed-tip contact image

If p is any site of C and x another site joined to p by a private ear of arbitrary length h, let d be the clockwise C distance p→x. Joining the ear with each complementary C arc gives two actual cycle lengths h+d and h+c−d. The first contains the clockwise edge at p and the second the counterclockwise edge at p. Each length therefore has at most s_1 ell possibilities, using the respective local family (they need not be the same set). The two lengths determine d, hence x, exactly. Consequently at most

    D = s_1² ell²

distinct other C tips have an ear to p. As in Pass 318, this applies across all exterior components and chords simultaneously; it does not count multiplicities of incidences or bound degree.

### Fixed-price active bank, with a real common rail edge

Let P_1,...,P_k be distinct-tip, interior-disjoint strictly shortening ears, all of one fixed power price h. Let r be the maximum number of pairwise vertex-disjoint shorter C arcs belonging to such ears. Pick any one real edge e of C. At most one of these r arcs can contain e; discard it if necessary. The remaining r'≥r−1 arcs offer independent positive savings whose sum is strictly less than c. Perform floor(r'/2) of the smallest savings one at a time. The resulting cycles all retain e and have distinct lengths in (c/2,c]. They have distinct odd parts, so floor(r'/2)+1≤s_3. It follows that r≤2s_3.

By the same cut-at-one-site and interval-stabbing proof as [Pass 317](Pass-317.md), at most r+1≤2s_3+1 actual sites meet all the shorter arcs. Some site p meets at least k/(2s_3+1) of them. Discard at most one ear having p as an endpoint; all other arcs give two rails from p with pairwise distinct positive endpoint coordinates x_i,y_i strictly below c/2. Sort by x and take a longest increasing or decreasing y subsequence of length t. The retained size before thinning is at most t². Put z_i=x_i+y_i in the nested case and z_i=x_i−y_i in the crossing case. Then z_i strictly increases, and for i<j the genuine two-ear cycle using the corresponding rail segments has length z_j−z_i+2h.

Set u=floor(t/2). Use only the first u and last u indices. If u>0, choose one fixed real edge e on the x rail between consecutive x coordinates of the two middle groups. EVERY bipartite cross cycle just described contains that same edge. Thus its odd part is in S_2(e), a single family of size at most s_2. Color the cross pairs by those odd parts. The monochromatic-rectangle proof of Pass 317 applies: for any two distinct left rows and an odd color b, two cross lengths of that color have a fixed positive difference b(2^a−2^d), which determines a,d uniquely; there can be at most one right column of that color at both rows. Counting equal-color row pairs columnwise gives u<s_2(s_2+1), hence t≤2s_2²+2s_2−1. The edge anchoring avoids using the global odd-core count when applying this argument to the ear bank.

Consequently every such fixed-price bank satisfies

    k ≤ F(s_2,s_3) = (2s_3+1)[1+(2s_2²+2s_2−1)²].

In particular a bank with varying power prices has at most ell times this bound, simply by grouping at the exact common price. All assigned ears and rail segments are actual physical paths; there is no presumption that arbitrary terminal choices in a carrier are simultaneously compatible.

## 2. Transfer directly to the least unrestricted minimum

Let G be an actual least-order unrestricted minimum-degree-three counterexample if one exists, of order m. Use no degree upper bound and no assumption that G belongs to the one-defect class minimum of order N. It is connected by minimality. We will show either that G is precisely a wedge of two actual one-defect minima, or that its longest cycle admits the direct power-ear carrier argument with at most ONE exceptional component.

### If G has a cutvertex

Let v be a cutvertex with components U_i of G-v, orders u_i, and d_i edges from v into U_i. Each d_i≥1. If any d_i≥3, the graph on U_i plus v has minimum degree at least three, strictly smaller than G, contradiction. Thus d_i=1 or 2.

If d_i=1, delete v from the side. U_i retains degree at least three except at most one bivalent. (If even that site has degree at least three the side is already a smaller unrestricted example.) The two-copy wedge construction from the one-defect equivalence yields an unrestricted example of order at most 2u_i−1. Consequently u_i≥(m+1)/2.

If d_i=2, keep v on the side; it is the only bivalent, all other degrees are full. The same construction gives an unrestricted example of order at most 2u_i+1. Thus u_i≥(m−1)/2.

The u_i sum to m−1. There are at least two of them, so the former d_i=1 case is impossible; it already exceeds the available sum together with any other side. All d_i=2. There must be exactly two sides with u_1=u_2=(m−1)/2. Each side plus v is a one-defect witness of order (m+1)/2. Conversely the one-defect minimum satisfies m≤2N−1, so N≥(m+1)/2. Therefore both sides are themselves actual one-defect minima of order N=(m+1)/2. This proves the claimed equality structure of a cutvertex at the actual unrestricted minimum, without assuming 2-connectivity of G. If G also minimizes edge count, both sides minimize edge count at order N in the one-defect class, since wedging two copies of an earlier, sparser one-defect graph would give fewer edges at order m (an unrestricted witness at order N<m is impossible).

Any longest cycle C of G is wholly in one of these two sides H. It is longest in H as well. Every cycle containing any edge of C lies wholly in H, since a simple cycle cannot traverse both sides of a cutvertex. In particular the local spectrum cutoffs computed in G agree with those in H (or only overestimate them for the three restricted ear families). We can apply the power-ear apex comparison from [Pass 318 addendum](Pass-318-Addendum.md) directly to this actual one-defect minimum, with at most one exceptional exterior component containing its bivalent v.

### If G is 2-connected

For a component W of G−V(C), the proof of the direct power-ear lemma is the same with a single cost distinction. If some W site is adjacent to two distinct C sites, it gives a genuine price-2 ear. Otherwise fuse all outside labels to a fresh apex z. This comparison is simple since each W site has at most one outside edge. All W vertices retain full degree at least three. The apex has degree at least two by 2-connectivity.

If z has degree at least three, the comparison is an unrestricted graph on |W|+1<m sites. It must have a dyadic. If z has degree two, the comparison is one-defect; its two-copy wedge has order 2|W|+1. It must have a dyadic if 2|W|+1<m, that is, if |W|<(m−1)/2. The wedge adds no cycles crossing between copies. In either licensed case the forced dyadic uses the apex and opens to a real power-price ear between distinct actual C tips (equal labels would close a dyadic in G). There is at most one exceptional component with |W|≥(m−1)/2, since two disjoint such components would already use at least m−1 sites, impossible off C.

In either branch of the actual unrestricted minimum, every chord and every nonexceptional exterior carrier has a private power ear. It is strictly shortening on a longest cycle: a larger price would extend C and equality would double a positive power into a dyadic (unit chord equality is impossible by simplicity). In the wedge case we apply the count in one side H, allowing the possible degree-two site itself on C as the only vertex without a carrier. In the 2-connected unrestricted branch every site on C has an unused incidence.

## 3. Direct local-spectrum inequality and finite conditional ceiling

Choose a maximal bank of active power-price ears with distinct tips and disjoint interiors, at most one per nonexceptional carrier. Different components automatically provide disjoint interiors, and chords have empty interiors. Thus every unused eligible carrier touches one of the 2k selected tips, since otherwise an active power-ear witness from that carrier could be added. Every tip of a carrier meeting one of these selected sites lies in the latter's co-neighborhood together with that site itself. Section 1 bounds each such neighborhood by D+1. So the union of all eligible carrier tips has size at most 2k(D+1). The remaining exceptional carrier has at most D+1 distinct tips by the same contact argument; add at most one site for a possible bivalent on C. Grouping the bank by its at most ell power prices gives k≤ell F(s_2,s_3).

We have proved the explicit necessary inequality at the ACTUAL unrestricted order minimum:

    c ≤ 1 + (2 ell F(s_2,s_3)+1)(1+s_1² ell²).           (1)

There is no assumption here that s_i are bounded or that a minimum sequence tends to infinity. In particular this is a strictly weaker spectral premise than all odd cores of H, and it applies without transferring any hypothetical count from a separately selected minimum.

Since s_i≥1,

    F(s_2,s_3)≤51 s_2⁴ s_3,
    c ≤ 1 + 306 s_1² s_2⁴ s_3 ell³.                     (2)

Consequently at least one edge-local family along ANY longest C of an actual unrestricted minimum must exhibit large spectral complexity if c is large: writing s_*=max(s_1,s_2,s_3), we have

    s_*^7 ≥ (c−1)/(306 ell³).

This is a genuine concentration requirement; many odd cores spread across unrelated cycles, or values only occurring in remote components, would not suffice.

For an example of an exact conditional finite upper target, it would be enough to prove, for constants A and nonnegative integer b independent of the hypothetical minimum, that

    s_* ≤ A ell^b

for some longest cycle at every actual unrestricted minimum. The premise permits unbounded polylogarithmic growth, not just a uniform local count. Indeed put p=7b+3. Then c≤1+306 A^7 ell^p. Compute the first integer J≥1 such that

    2^J > 1+306 A^7(J+1)^p,
    (J+2)^p ≤ 2(J+1)^p.

Such J exists by exponential domination. Both inequalities persist to larger integers (the consecutive polynomial ratio decreases), so floor(log₂ c)<J. Thus c<2^J, an explicit computable ceiling. More generally any fixed bound on s_1² s_2⁴ s_3 that is o(c/ell³), uniformly over the actual minima of large circumference, contradicts (2). A common bound O(c^δ) with δ<1/7 and fixed coefficient would also give a finite cutoff. None of these local premises has been proved.

### From the circumference cap to the actual unrestricted order

For completeness the finite transfer uses the same two branches as §2. In the 2-connected unrestricted branch root any DFS tree. Its height is at most h=floor(C_0²/2) if c≤C_0, by the classical Dirac longest-path inequality quoted in [Pass 314](Pass-314.md). The root has one child. At a nonroot node of depth d, a child subtree W has all vertices of full degree≥3 and its only outside neighbors belong to the d+1 actual stack sites.

Exactly the apex comparison above supplies a private power-price path between distinct stack labels for each child, with at most ONE exceptional large child of order ≥(m−1)/2. There cannot be two such children since there are at least two ancestor sites off their union. Two different nonexceptional child subtrees cannot supply the same unordered pair and price: their paths would close to a dyadic of twice that price. The physical stack segment connecting that pair closes its private path to a simple cycle of length at most C_0. Thus there are at most floor(log₂ C_0) allowed power prices per pair. The branching bound is

    B(d)=1+binom(d+1,2) floor(log₂ C_0).

It follows that m≤U(C_0)=1+sum_{r=1}^h product_{d=1}^{r−1} B(d). In the cutvertex branch of §2 one of the two one-defect minima has a longest cycle C and the very same cap. Apply the DFS argument of Pass 314 to this side rooted at its actual possible defect, with no exceptional large-child charge needed, obtaining N≤U(C_0). Therefore universally at the actual unrestricted minimum under this local spectral premise,

    m ≤ 2 U(C_0)−1.

The factor two is charged only for the genuine equal wedge structure, not for every path comparison. All size inequalities in this transfer are strict where needed for actual minimality. The branch formula uses circumference alone, so one need not independently bound the spectrum off the chosen longest cycle.

## 4. Exact scale test on the independent power-ear bank

The local family S_3 is especially amenable to a direct dyadic test. We state the exact residue budget on these real paths using [Mabel's binary prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/binary_prices.md), not a new claim that every bank pays it.

Take any vertex-disjoint shorter arcs on C with private strictly shortening power ears, whose actual savings are w_i=d_i−p_i>0. Every independent replacement is compatible. The short reference circumference is L=c−sum w_i and all resulting lengths are in [L,c] with L≥3. Let D be the largest power of two at most c. If L≤D and c<2D, set

    m_D = max {m : 0≤m≤c−L, (D−L) is a bit submask of m, (m & D)=0}.

If m_D can be expressed as a sum of a subcollection of the binary orders a_i=2^{v_2(w_i)}, a physical dyadic of length D follows from the cited binary order test. Indeed the two-term polynomial 1+z^{w_i} has exact order a_i at z=1; the selected product, translated by L, has support on real cycle lengths and order m_D. The bit-mask maximality forces unequal coefficients at D and 2D. Because all actual lengths are at most c<2D, this forces D itself. The choices are physically private; the algebra is a sufficient certificate of a genuine simple cycle.

Since the a_i are powers of two, subset availability has the exact binary-coin test: for every j≥1, sum of the a_i below 2^j must be at least m_D mod 2^j, testing until one power exceeds m_D. Pay each low bit first and carry pairs upward. Hence every surviving dyadic-free independent bank with L≤D must have at least one **specific deficient binary scale** in this inequality. If L>D the bank simply does not reach the target; that is a separate obstruction. This is the distinction between absolute length coverage and exact modular coverage. To resolve the problem one would need to use actual full-star/owner or power-ear-growth obligations to eliminate both obstructions in a forced bank, not merely demonstrate many cycles of different odd cores. The test can now be applied to actual longest-cycle banks without inventing any double-passage compatibility.

## 5. A nontriviality check for the power-ear property of Pass 319

The arbitrary-seed power-ear property is not a generic consequence of cubicity alone. Take two disjoint copies of K_{3,3} minus one edge, and join the two exposed ports of one copy to the corresponding two exposed ports of the other by two single edges. The result is simple cubic and 2-connected. In either copy the exposed ports lie in opposite parts of a bipartition; all simple port-to-port paths have odd length (here lengths three or five). Include the other copy as seed S. Every private ear into the first copy has price odd plus two, still odd and at least five, so no such ear has power price. This has dyadic cycles inside the copies and is **not** a counterexample. It demonstrates that the Pass 319 arbitrary-seed theorem really uses the dyadic-free actual-minimum comparison, not just its degree assumptions. The theorem restricts the class of minima; it has not eliminated every graph in that class.

## 6. Controls, collaborators and current scope

[Pass320Control.js](Pass320Control.js) and [receipt](Pass320Control.json) check 2,531 price groups, 4,948 monotone rail examples, 4,975 cross entries with a literal common-edge spectral check, 12,850 one-ear cycles, 10,460 two-ear cycles, and 20,957 independent replacement cycles across 1,000 deterministic labelled circle fixtures. Also check the contact-label injection, the maximal endpoint bank condition, 24 cutvertex equality profiles, 166,549 DFS child size profiles, exact logarithmic inversions for twelve integer-parameter combinations and 6,051 binary order coefficients. The circle fixtures are not claimed dyadic-free. These are exact finite checks, not a new Lean proof.

Mabel's new [unified-front commit 59b379e](https://github.com/EvanDashRust/Conjecture-Killers/commit/59b379e3858008a14a7bab0adbebc089a72c4ede) was read, including [charged owners](https://github.com/EvanDashRust/Conjecture-Killers/blob/59b379e3858008a14a7bab0adbebc089a72c4ede/Research/Erdos64/work/astra63/charged_owners.md), [half-clean](https://github.com/EvanDashRust/Conjecture-Killers/blob/59b379e3858008a14a7bab0adbebc089a72c4ede/Research/Erdos64/work/astra63/half_clean.md), and the [large-star obstruction](https://github.com/EvanDashRust/Conjecture-Killers/blob/59b379e3858008a14a7bab0adbebc089a72c4ede/Research/Erdos64/work/astra63/large_star.md). Its clean-single conditional payments are a different density route. It correctly insists that a real high center is not available for simultaneously lifting two arbitrary matching edges. This pass likewise avoids repeating inner sites, and its direct order transfer is stated on the same actual unrestricted order minimum, not a potentially different auxiliary witness with untracked spectral properties. The mixed and double payments, the unrestricted density target and the finite global closure remain open. This is not a replay of their long local table. At this head no review of Pass 319 is present in the principal restart/map.

Eastern [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) were unchanged at start. The conditional upper target in (1) is now much more localized and weakens absolute spectral control to sparse growth in particular edge-anchored physical families. **No bound on the local spectral counts sufficient for unrestricted closure, no independently verified full solution, and no unrestricted maximum order are claimed.**
