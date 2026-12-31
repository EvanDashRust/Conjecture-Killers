# Pass 622 — unique complementary prices force many private failures of the raw interval test

31 December 2026 UTC. This concerns the genuine long half-density branch of a hypothetical superlinear-price denial sequence, not an arbitrary numerical list of cap prices. It combines [Pass 620](Pass-620.md), Mabel's [interior holes](https://github.com/EvanDashRust/Conjecture-Killers/blob/adc4737c606c7bc707f93a98d37d2df8cc19a166/Research/Erdos64/work/astra63/interior_holes.md), [half branch](https://github.com/EvanDashRust/Conjecture-Killers/blob/adc4737c606c7bc707f93a98d37d2df8cc19a166/Research/Erdos64/work/astra63/half_branch.md), and the certified-image idea from the hub tests. The new deduction is that **linearly many mutually disjoint opposing ordinary bodies must fail the weaker raw interval test V**, not just the larger ancestor. It does not prove that these bodies cannot exist.

## 1. Full certification of the caps

At a plain origin x define a price a to be certified in its true opposing menu A_x if some b in that same menu has a+b a power of two of size at least four. The two prices are not required to have disjoint supports and are never taken simultaneously in a graph. Except for units the ordinary cap always offers an even power P_x>=4, hence at least one certified price.

Use the actual parity-frame row of length n=Theta(p), with D=L+w+1=o(n) (here L is the largest opened logical circumference of the root menu, w its width), B=O(D) total interruption advance. Use the interior count from [two reflection scales](https://github.com/EvanDashRust/Conjecture-Killers/blob/adc4737c606c7bc707f93a98d37d2df8cc19a166/Research/Erdos64/work/astra63/two_reflection_scales.md#5-an-almost-single-logarithm-bound-for-the-whole-physical-price): take S dyadic in [n/16,n/8], H=floor(S/10^5), drop maxima above H, and write X_end=2n+O(D) for the coordinate end. Let E=O(D log^3(2+n/D)) be the uniform single-boundary and omitted-origin allowance (increase the fixed coefficient if necessary). Thus E=o(n). All the primary images, two per surviving origin, are the ones in that proof. Its two interior counts give:
    u([S,X_end])=O(E),          Z([2S,X_end])=O(E),
where u counts unit origins, Z counts missing primary images. For clarity all subsequent selections are taken on actual origins inside [3S,X_end-S], a linear-size interior range.

For **every certified price** a of every retained nonunit site put down both images
    x+a,   x-a+S.
All these images are mutually different, for the following actual pair tests:

* A collision of plus images at x_i<x_j gives x_j-x_i=a_i-a_j. Use the complement b_i of a_i at i and the tested price a_j at j. Their forward price is a_i+b_i, a dyadic. For a collision of minus images use the complement of a_j instead. Distinct prices at a common origin do not collide in either individual sign.
* A plus/minus collision has the plus origin strictly later because S>2H. Its forward price using the two tested prices themselves is S. The same-site mixed collision is impossible since S>2H.

Thus each price beyond the chosen primary P_x contributes two new distinct images missing the nonunit primary set. At an interior origin both images are in [2S,X_end]. The only other primary images they can hit are units; there are O(E) such unit images in this interval. The missing images likewise cost O(E). Hence
    sum_(interior nonunit origins) (|cert(A_x)|-1) = O(E).      (1)
In particular almost every retained interior nonunit cap has **exactly one certified price P_x**, not merely exactly one even power. This applies to odd certified prices too. The only dyadic in A_x+A_x is then 2P_x and only the equal pair realizes it. All comparisons just used are between different real caps on one nested route.

We will also use the following bounded-odd exclusion. For any fixed T, all but o(n) of the interior origins have no actual odd price a<=T. Discard sites within T+2 of the ends of constant-parity blocks; cost O_T(B+1)=o(n). For a remaining origin possessing such an odd a put x+a. A collision with a primary minus image gives S. A collision with a primary plus image at an earlier site gives twice that primary power. A primary plus image at a later or the same site would have its origin within a<=T of x, hence in the same parity block; equality there is impossible by parity. Thus x+a lies in a hole or a unit primary image, using only the stated actual power comparisons. There are O(E) such positions in the interior, and for each fixed odd a one image fixes an origin. This costs O_T(E), and proves the exclusion. In particular it applies to cheap odd prices other than the available odd powers plus one.

As usual one can get all but o(n) origins of the whole row if needed: first take S in [delta*n,2delta*n] for an arbitrarily small fixed delta, H a sufficiently small fixed fraction of S, and run the same interior-boundary estimates (the implicit constants depend on delta). Then let delta decrease by diagonal choice. For the linear-family conclusions below a fixed central interval suffices.

## 2. Quantitative spacing for near-double intervals

Fix a positive integer t. Let an interior cap with unique certified price contain an integer interval [a,b] with a>=3 and b>=2a-t. Put Q equal to the greatest power at most a.

Then a is within t/2 **above** Q. Indeed if a=Q the assertion is immediate. Otherwise Q<a<2Q, so the next dyadic above 2a is 4Q. If 4Q<2(2a-t), this target lies strictly between 2a and 2b and has at least two distinct complementary prices in [a,b], contradicting uniqueness. Hence 4Q>=4a-2t. In particular whenever Q>=2t the real cap includes the common inner interval
    [Q+t, 2Q-t].                                               (2)
This deduction includes the case where no dyadic lies within its original interval sum, and does not assume that a or Q equals P_x.

For two such different caps with Q_i,Q_j>=4t, their real reference separation d cannot satisfy
              2t <= d <= max(Q_i,Q_j)/4 .                     (3)
Indeed the two independent subintervals (2) give the full physical range
    [Q_i+Q_j+2t+d, 2(Q_i+Q_j)-2t+d].
If Q_i=Q_j=Q, 4Q belongs to the range by (3). Otherwise label the larger Q_j, so Q_i<=Q_j/2 and Q_j>=8t. The lower endpoint is at most 2Q_j and the upper is at least 2Q_j, a forbidden dyadic. The real reference moves suffice; no interpolation at a parity interruption is needed.

Therefore for any fixed t, among sites with such intervals and Q>=T>=4t, greedily retain sites separated by at least 2t, losing at most a factor O(t) by true coordinate spacing. For each retained pair their distance exceeds max(Q_i,Q_j)/4, so the coordinate intervals of radii Q_i/8 are disjoint (up to endpoints). All Q_i<=p=O(n) in a coordinate range O(n), so the sum of the retained Q_i is O(n). In particular even before thinning there are only O(t n/T) sites with these large Q. Sites with Q<T and an interval containing two or more integers supply a bounded odd price (at most T+t+1 after enlarging T by a fixed factor); those are negligible by §1. First take n large with fixed T and t, then take T arbitrarily large. We obtain:

> For each fixed t>=1, **only o(n)** of the eligible interior caps can have a nontrivial integer interval of excess b-2a>=-t.

For singleton intervals bounded very small prices may behave differently; the preceding proof deliberately does not discard them indiscriminately.

## 3. Many raw bodies must fail V

At each nonunit plain cap the opposing full interior two-terminal graph has genuine terminal menu B_x=A_x-2, the two external real leads having cost two. It is a connected ordinary chain with two distinct bivalent ends, all other sites full, and below N. This is the actual two-lead comparison of the [ordinary decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/9bcb36d8497c62990eed9afdef26814c420b3ed2/Research/Erdos64/work/astra63/general_pole_geometry.md); there is no assumed artificial lead of cost zero.

Suppose B_x contains an interval [l,u] with u-2l>=-1. If it has two or more prices, A_x contains a nontrivial interval of excess >=-3, excluded at almost all such sites by §2. If it is a singleton, l<=1 and necessarily l=1, which would give the actual bounded odd price 3 in A_x, excluded by §1. Thus at all but o(n) of the interior eligible caps the **entire ordinary-chain terminal menu has greatest signed interval excess <=-2**.

Now split its actual block chain into the k nonbridge raw bodies with their two bivalent chain contacts, and its unit bridges. By the strict one-defect comparison there is no hanging part with a single attachment, and no two consecutive bridges with a common internal bivalent. There are at most k+1 bridges; k>=1 because the two full-ended interior region cannot itself be just a path of bridges. The raw terminal passages occupy disjoint block interiors and concatenate independently (at a common articulation there is no extra edge).

If every one of the k raws passes the weak interval test V (an interval [l,2l+1] of signed excess at least 1), adding those actual intervals and all unit bridges gives a true interval of aggregate signed excess at least k-(k+1)=-1. This contradicts the preceding bound <=-2. Thus at least one genuine raw block **fails V** in every such cap. It also fails the stronger W test (excess >=3).

The opposing cap interiors along one actual nested descent are mutually disjoint: each is discarded from the continuing child at its own distinct plain parallel split, and its two internal leads end inside that opposite alternative. The selected raw blocks in them are therefore pairwise disjoint physical supports. By [half branch](https://github.com/EvanDashRust/Conjecture-Killers/blob/adc4737c606c7bc707f93a98d37d2df8cc19a166/Research/Erdos64/work/astra63/half_branch.md) any hypothetical R/K->infinity denial sequence supplies the root with p=Theta(R), w=O(K), L<=M<=K and n=Theta(R). Hence this forces **Omega(R) pairwise disjoint actual proper raw V failures**. In particular a class in which the number of disjoint raw V failures is o(R), or is bounded by a constant times K, cannot contain that superlinear-price escape. The latter follows since R/K diverges. The deduction excludes neither many failures nor their full actual large supports in the unrestricted graph.

Quantitative spacing proof of §2 also works for t larger fixed than 3; after removing bounded odd-price sites, any remaining interval of signed raw excess >=-c for fixed c must be a singleton of even price <=c. We do not infer uniformly diverging minima at all caps from this (a bounded even minimum is not excluded by the odd count).

## 4. Local half-density at uniquely certified single-raw caps

A useful further reduction, for which the distinction between a raw and a chain matters: if the cap interior B_x is itself a single ordinary raw, §3 gives E(B_x)<=-2 and hence qualifies that raw for the proposed [unclipped window theorem §8](https://github.com/EvanDashRust/Conjecture-Killers/blob/9bcb36d8497c62990eed9afdef26814c420b3ed2/Research/Erdos64/work/astra63/unclipped_windows.md#8-qualified-roots-and-a-physical-consequence) using its **own** logical scale K_x (not the enclosing price). This input supplies lower half-density of B_x on every interval whose length dominates K_x; it applies to A_x after a translation by two, accounting for O(1) endpoints.

The uniqueness of the certified price supplies matching upper half-density. On [0,p_x], p_x=max A_x, choose Q=floor dyadic(p_x). Split any interval at Q. The left part reflects by D=Q and the right part by D=2Q, each into [0,p_x]. Except for the single possible self-certificate, A_x and its dyadic reflection are disjoint there. Lower half density on the reflected windows gives upper half on both pieces, ignoring an o(T) piece by subsequences. Small endpoint prices cause only a constant error. Therefore at scales T with K_x=o(T) both densities agree to o(T). In particular the raw's own width is O(K_x), and the width condition transfers to every actual descendant by translating its choices into the cap.

If p_x/K_x diverges, the same independent-sum obstruction and maximizing-chain reduction as [half branch §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/adc4737c606c7bc707f93a98d37d2df8cc19a166/Research/Erdos64/work/astra63/half_branch.md#5-upper-half-nested-tests-and-the-actual-row) applies locally: lower bounds on proper descendant menus, the full two-menu sum on a real independent template, and the upper half of the translated cap window exclude two independent prices both much above K_x. The resulting chain has Theta(p_x) plain steps with O(K_x) interruption charge. Thus in that circumstance the preceding result can be applied again inside the cap, at its own scale, demanding further disjoint V failures. The whole chain case is not asserted to have this same local K_x without separately checking its price/clipping data. Every V-failing raw selected in §3 (regardless of its membership in a chain) has the required numerical excess qualification for the window theorem, though it need not inherit the cap's unique certificate after nonzero translations.

## 5. Controls and current scope

[CapCertificates622.js](CapCertificates622.js) checks literal certified image injectivity on 16,000 synthetic rows (503,084 images, 122,948 prices beyond one per nonempty certificate list), 12,137 near-double interval alignments (6,265 inner interval checks), 368,189 pair-spacing cases, 2,862,189 two-reflection split placements and 1,950 serial bridge/excess arithmetic tests. The earlier boundary allowances and the qualified window theorem are written graph inputs, not established by the finite arithmetic controls.

One useful caution: the previously published numerical constructions test no physical realization and offer some extensive freedom of price menus. The new claim uses the actual raw **interval excess** and disjoint proper-block assembly, not only certificate uniqueness or sparse odd images. There is no proof that all ordinary V failures have bounded count; that remains a serious unresolved step.

Mabel's later [7d504bbd](https://github.com/EvanDashRust/Conjecture-Killers/commit/7d504bbd54376a3280dfa68d2619002bab8b2541) gives a written almost-linear arbitrary permutation-rung traversal n*2^(-C sqrt(log n log log n)), improving the earlier fixed three-quarter power, plus a genuinely linear theorem when every cut of the two-order graph has a logarithmic lower profile of exponent 3+eta. Additional protected-gap and four-option comparisons help preserve genuine paths. These are relevant to the independent weighted routing work of Pass 621, not a proof that the surviving hub graph fulfills the needed cut or linking hypotheses. The current almost single-logarithmic physical price bound and unrestricted logical ceiling remain separate questions. OPEN.
