# Pass 325 — A polynomial serial ceiling and a one-edge spectral target at the actual minimum

28 December 2026 UTC. **Written finite upper-side deductions, with arithmetic and exact sumset controls.** This pass works on the actual one-defect order minimum N, rather than a large-order limiting sequence. It replaces the older exponential serial-chain bound (with bounded block lengths) by a quadratic one using the subsequently established third-edge margin and unit passages. Combining that with Mabel's effective embedded-loss theorem closes the branch where each serial block has 3-connected completion. A separate reduction shows that a bound on the odd parts of just the cycle lengths through ONE edge of the minimum would suffice for a completely explicit order ceiling. It does not bound that spectrum unconditionally or evaluate the effective certificate.

## 1. Set-up at the actual one-defect minimum

Let N be the least order of a dyadic-free finite simple graph of minimum degree at least two and at most one bivalent. If finite, choose H at that order, then minimize edges, preferring a bivalent site on ties. As established in [the serial reassembly theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/serial_reassembly.md), the no-defect branch is 3-connected cubic. The following results chiefly target the genuine-defect branch, which is not covered by that assertion.

Let q be the sole bivalent vertex and remove it. The nonbridge blocks of H−q form a chain B_1,…,B_k from the two neighbors of q. All other vertices of a block besides its two ports have their full original degrees at least three. Both ports have degree two in the block by minimality: a proper block with at most one bivalent would already be a smaller witness. There are only bridge interfaces or identifications of ports; consecutive bridges cannot have an internal cubic junction of degree two. Write f for the number of identifications. The cited reassembly comparison gives f∈{0,1}, with f=0 for k=1.

Let L_i be the simple terminal-path lengths of B_i, d_i=min L_i and b_i=max L_i. Every through-q cycle has length in, and every sum in the following set is attained by a real cycle:
```
T = r0 + L_1 + ... + L_k,       r0=k+1−f.
```
The physical interfaces and q edges are exactly counted by r0. Thus min/max prices are P=r0+sum d_i and Q=r0+sum b_i. We use two previously established written inputs, on blocks of order strictly less than N:

* [The third-edge margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/third_margin.md), a computer-assisted theorem, gives b_i≥2d_i+3 for two-bivalent dyadic-free terminal graphs.
* [The unit passage theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/unit_passage.md) gives two consecutive lengths in every L_i.

Both apply at any proper block of this actual N. We do not independently certify their whole dependency cones in this pass. In particular, the margin-three premise is not assumed for arbitrary larger terminal graphs.

## 2. A much smaller serial-chain ceiling

Put A_i=L_i−d_i, w_i=b_i−d_i, W=max w_i. Each A_i contains zero and its maximum; all w_i≥4. Let G be the largest consecutive gap among all these full menus. In each menu choose its earliest unit pair a_i,a_i+1 (so a_i is measured upward from its minimum, not from an unrelated absolute price). The global margin is
```
Delta = Q−2P = sum_i(b_i−2d_i)−r0 ≥2k−1+f.
```

If G=1, the sum of the menus is already an uninterrupted interval [P,Q]. Since Q≥2P, it contains a power of two at least four, impossible. Thus G≥2.

Suppose k≥G−1. Take any seed set I of G−1 blocks, using one unit pair from each of them. Independent choices give an unbroken interval of width G−1. Now add the **entire** menu from every other actual block, in any order. The gap between successive elements of each menu is at most G, so its translates of the current interval overlap or are adjacent as integer intervals. This maintains the interval and expands its width by the entire span of the added menu. The attained interval of physical through-q lengths is exactly
```
[P+u,Q−v],    u=sum_{i∈I} a_i,    v=sum_{i∈I}(w_i−a_i−1).
```
In a dyadic-free minimum its upper end must be strictly less than twice its lower end. Hence the following necessary condition on **every** seed set of that size:
```
sum_{i∈I}(w_i+a_i−1) = 2u+v > Delta ≥ 2k−1+f.             (1)
```
The strongest test uses the G−1 smallest values of w_i+a_i−1, not necessarily just the smallest blocks. This is an exact heterogeneous obstruction and uses actual paths throughout.

In particular G≤W and each weighted loss w_i+a_i−1≤2(W−1). If k≥(W−1)^2+1, there are enough seeds and (1) is impossible, because Delta≥2(W−1)^2+1. When f=1 it is already impossible for k=(W−1)^2. Therefore
```
                  k ≤ (W−1)^2 − f.                        (2)
```
If k<G−1 the same bound is immediate; k=1 is harmless.

This is a quadratic, rather than exponential, bound in the largest block span. In terms of the older maximum-price parameter M=1+max b_i, one can use W≤M−2 (d_i≥1), giving k≤(M−3)^2. It supersedes the exponential dependence of the older [serial alignment bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/serial_alignment.md) when the later margin-three and unit-passage theorems are admitted. Unlike the old proof there are no critical equal-price blocks to delete at a lower dyadic scale: the strict linear margin pays the two absolute interval losses directly. This is not an unconditional uniform bound on k, because W is as yet unbounded.

## 3. Effective ceiling for genuine-defect graphs with controlled block separators

Let A=A_*≥1 be the returned (not evaluated) constant from Mabel's [effective embedded-loss comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/effective_embedded_loss.md), under its stated written inputs. For a dyadic-free graph X of order n≤N, that theorem bounds n≤A(1+|Z|) if every nonempty set disjoint from Z with at least three other vertices in X has at least three distinct exterior neighbors in X. We invoke it only on the actual physical B_i, never on a completion that may introduce dyadic cycles.

For each block define z_i to be the smallest size of a set Z_i containing its two ports with the stated three-neighbor property off Z_i; trivially the whole block is a permitted choice. Set z=max_i z_i. Then
```
|B_i|≤A(1+z_i)≤A(1+z),    W≤A(1+z)−2,
N=1+sum_i |B_i|−f ≤ 1 + A(1+z)[A(1+z)−3]^2.             (3)
```
Here max terminal path length ≤|B_i|−1 and min≥1. In the displayed upper bound we have discarded the subtractive f terms. The actual maximum block size must be at least six by the strict margin, so the effective bound is being used only with A(1+z)≥6 if a witness exists.

If B_i plus the edge between its terminals is 3-connected, then z_i=2 suffices: any subset away from the ports and with ≥3 sites outside it would be separated by its at most two external neighbors in the completion, contradiction. The added edge changes no exterior neighbor of a tested set because neither endpoint lies in the set. This holds whether the completion edge was already present or not.

**Finite branch ceiling.** If every block's terminal-edge completion is 3-connected, then in the genuine-defect branch
```
                  N ≤ 1+3A(3A−3)^2.                     (4)
```
For k=1 in this branch the sharper N≤3A+1 is immediate. Together with the known no-defect ceiling, a uniform bound on z would now suffice for an unrestricted finite upper size through m≤2N−1. The important point is that (4) applies to arbitrarily many genuine serial blocks, not merely the single block case. It is a conditional structural branch, with a computable but unevaluated A under the embedded-loss dependencies. It does NOT prove that the block completions are all 3-connected.

In particular a surviving very large actual minimum must have an actual nonbridge block whose required three-neighbor damage set grows at least on the order of N^(1/3)/A, by (3). The residual issue can be localized to its two-vertex separator structure; an arbitrarily long chain of bounded rigid blocks alone cannot be the obstruction. This complements the earlier matched-shore argument, which detects many two-terminal pieces but does not control their density on an arbitrary cycle.

## 4. A single-edge odd-spectrum ceiling instead of the three longest-cycle families

We can obtain another independent sufficient target: control the number of odd parts of cycle lengths through q alone, equivalently through either one of its two real incident edges. Let S be precisely those odd parts and s=|S|. No bound on the spectra of remote cycles or on vertex degree is assumed in this section.

The unit-passage pairs of all k blocks, chosen independently, give k+1 consecutive actual through-q lengths. Their lower endpoint is at least r0+sum d_i≥2k (f≤1 and d_i≥1), so the entire interval is strictly below twice its lower endpoint. Its odd parts are all distinct. Consequently
```
                             k+1 ≤ s.                   (5)
```

### Two or more blocks: no logarithm in the terminal cardinality bound

If k≥2, to bound K_i=|L_i|, choose any other block j and its unit pair, fixing one path in every remaining block. Every x∈L_i gives two consecutive lengths x+a,x+a+1 through q, with the same a for the entire menu. Exactly one of each pair is odd. That ODD INTEGER ITSELF belongs to S, so each such odd value can encode at most two distinct x (the lower or upper member). Hence K_i≤2s. This is stronger than the generic O(s²) fixed-nonzero-difference count and needs no upper bound on the magnitudes of the odd cores.

More precisely varying all k−1 other blocks over their unit pairs gives k consecutive lengths starting at x+a. For x of one parity their odd members are fixed-size consecutive runs on the odd lattice, with strictly distinct starting positions as x varies in that parity. The union of p such runs of length l contains at least p+l−1 odd integers. Their union belongs to S. Summing this bound for the two parity classes of L_i (both exist since it has a unit pair) gives
```
                           K_i ≤ 2s−k+2.                (6)
```
For a loose explicit universal formula we use 2s.

### One block: the logarithm depends on its OWN maximum price, not on order

If k=1, put c=b_1+2, the maximum through-q length. All lengths in L_1 give through-q cycles after adding two edges. Thus K_1≤s ell where ell=1+floor(log_2 c), since each odd part has at most ell exponents represented below c. The crucial logarithm here is of c itself rather than N. A polynomial bound on c in terms of K_1 therefore yields a genuine explicit finite c bound for fixed s.

### Cardinality of the terminal menu bounds its longest price

For completeness use the [arbitrary physical ear spectrum lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/shore_push/ArbitraryEarSpectrum.md) (at most 27(K−1)^2 private power ears with disjoint interiors, allowing shared feet, on any terminal spine with K distinct terminal lengths). Mabel previously applied it to individual blocks in serial_alignment.md; here is the exact licensed transfer.

Fix a longest terminal path P_i in B_i. A chord is a unit ear. For each component U of B_i−V(P_i), all inner vertices have full degree at least three in B_i; the two ports are already on P_i. If an inward vertex has two distinct outside labels use the two-edge ear. Otherwise fuse the spine labels to a new apex. The graph is simple, its apex has at least two incidences by 2-connectivity of the block, and all inner vertices have full degrees. It has order |U|+1<N. A forced dyadic must pass through the apex; opening gives a power ear with different actual labels (equal labels would directly close a physical dyadic). These comparisons apply to every component. The selected ears from the components, and all unit chords, have disjoint interiors as required.

For each actual distinct foot x_j of one such U in spine order choose an inner neighbor. The shortest internal paths between the chosen inner neighbors, plus the two attachment edges, give physical ear prices p_ij. Longestness gives nonnegative savings lambda_ij=spine_distance(i,j)−p_ij. The internal triangle inequality gives lambda_ik≥lambda_ij+lambda_jk+2 for i<j<k. In particular the savings from the first foot to successive feet are all distinct actual terminal length changes; thus the carrier has at most K_i+1 distinct labels. Every internal spine site has a third incidence, covered by a chord or such a component. The ear bound now gives
```
b_i−1 ≤ 27 (K_i−1)^2 (K_i+1) ≤ 27 K_i^3.             (7)
```
This is a rooted, physical spine count; no degree bound or arbitrary simultaneous reuse of a carrier is presumed.

Consequently when k≥2 equation (6) gives b_i≤B_2(s)=1+27(2s−1)^2(2s+1), and in particular c_q=Q≤(s−1)(B_2(s)+1)+1 = O(s^4). When k=1, equations (7) and K_1≤s ell give
```
c ≤ 3+27 s^3(1+floor(log_2 c))^3.
```
Compute the first J≥1 such that
```
2^J > 3+27 s^3(J+1)^3,      (J+2)^3 ≤ 2(J+1)^3.
```
Existence is by exponential domination, and both inequalities persist because the consecutive polynomial ratio decreases. Therefore floor(log_2 c)<J and c<2^J. This is an explicit B_1(s)=2^J upper cap on b_1. This cutoff is crude but finite; e.g. at s=2, J=22. For k≥2, s≥3 by (5).

### Transfer from longest terminal price to block order

For any 2-connected B_i, every simple cycle F in the block has length ≤2b_i: by the two-set version of Menger, link the ports disjointly to two distinct sites on F, stopping at first contacts, allowing trivial links if a port lies on F. Taking the longer arc produces an actual port path of at least half the cycle length. The classical Dirac path-versus-circumference inequality, already used in [Pass 320](Pass-320.md), then gives an upper bound of 4b_i² on the height of a DFS tree (we use this loose constant to avoid vertex/edge convention issues).

Root a DFS tree of B_i at one port. There is just one root child by 2-connectivity. At depth d≥1, consider any child subtree U not containing the other port. All its sites have full degree at least three in the block, and its only exterior labels are d+1 ancestor sites. If one inner vertex has two outside labels it gives a length-two private path; otherwise the apex comparison gives a power-price path between different labels. The apex graph has order |U|+1<N since at least two ancestor sites were omitted, and its degree premise comes from block 2-connectivity. A forced dyadic opens exactly as above. Two distinct child subtrees cannot give the same pair of labels and power price: the two paths would compose to a dyadic simple cycle. Each selected path closes with the physical ancestor segment, hence has price ≤2b_i. There are at most floor(log_2(2b_i)) admissible powers ≥2 per pair. Charge at most one extra child for the one containing the second port. Thus for b_i≤B an explicit total-order bound is
```
U(B)=1+sum_{r=1}^{4B^2} product_{d=1}^{r−1}
             [1+binom(d+1,2) floor(log_2(2B))].
```
This is deliberately large; it is a finite combinatorial bound, not an evaluated census of block orders.

It follows that if s bounds the odd parts of cycles through q, then
```
N ≤ 1+U(B_1(s))                    if k=1,
N ≤ 1+(s−1)U(B_2(s))               if k≥2.
```
This is a computable conditional upper size using only the spectrum on one physical defect edge. The no-defect branch already has the effective embedded-loss bound; alternatively deleting a specified edge of the 3-connected cubic no-defect minimum leaves a 2-connected two-port graph of order N, and the same single-block spine/DFS comparisons are strict in order. Its terminal lengths plus one are cycles through that edge, so the same cutoff with B_1(s) applies. In either branch, bounding the number of odd parts through ONE such edge on the actual minimum would close the unrestricted order ceiling via the wedge comparison. No such upper bound on s has been established. This is a different and narrower spectral target than requiring three families of cycles on every edge of a chosen longest rim.

## 5. Independent controls and status

[Pass325Control.js](Pass325Control.js) and [receipt](Pass325Control.json) independently check 3,200 margin-three chain fixtures, 149,852 exactly enumerated interval prices, 526 chains beyond the quadratic width cutoff (all hit a dyadic), and 3,000 finite odd-spectrum controls for the literal consecutive-pair cardinality bound. The explicit exponential cutoff inequalities were checked at 20,000 integer pairs and the DFS product at 20 example bounds. The controls are arithmetic and finite sumset checks, not independent replays of Mabel's computer-assisted third-margin proof, effective embedded-loss termination argument, or the unbounded physical ear lemma. They verify the new deductions under those named inputs. Examples with arbitrary artificial menus are not graphs or candidate counterexamples.

Start heads: main 978c5a8, Mabel ac9416e, Eastern 55ced8d, Clarence 83e9975. Next upper-vise target is to bound the single-block completion damage z, or the odd-spectrum s through the actual defect edge, with the new reduction and Mabel's real-passage variation theorem in hand. The unrestricted order ceiling remains open; neither a proof nor a counterexample is claimed.
