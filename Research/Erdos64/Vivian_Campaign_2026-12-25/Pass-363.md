# Pass 363 — Folded power ears for arbitrary clean components and binary phase banks

28 December 2026 UTC. **Written graph comparisons and finite controls.** This addresses an escape left by the earlier terminal-tree and near-doubling menu results: a clean, multi-contact central component may have no usable proper interval at all. Every such component nevertheless supplies a real power-priced excursion by a one-defect folding comparison. At a compatible return with sufficient width these binary choices give an exact polynomial local closing test, and an explicit contact-count versus physical-volume bound. Bounded-price binary banks also give a residue-reservoir alternative when the return is narrow. These conclusions do not assume full proper-pair interval availability in multi-contact blocks, but they do not yet handle a small number of enormous components or all marked components. No unrestricted ceiling is established.

## 1. One power ear from every clean component, without an interval hypothesis

Let K be a real 2-connected dyadic-free graph of order below the one-defect minimum N. Let R=(v_0,...,v_d) be a geodesic between two real exits, d>=2, as supplied in the conditional [returned-exits theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/returned_exits.md). Call a component Y of K-V(R) **clean** when every vertex in Y has degree at least three in K. No bound is imposed on its arity, block structure, volume, degree, or internal through menu. It has at least two distinct contacts on R by 2-connectivity. Write n=|K|.

We use the folded witness of Mabel's [ordinary terminal spectrum proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/ordinary_log.md), but in the **shortest path** direction, not its longest path setting.

* If two different contacts have a common neighbor in Y, the two incident edges give an actual proper ear of price 2. Its geodesic span g is at most two, and g=2 would make an actual square. Thus g=1.
* Otherwise fold all original contacts into a single new vertex z, retaining the whole induced Y and all its contact incidences. There are no duplicate edges by the case assumption. Every old vertex retains its full degree >=3. The degree of z is at least two. The simple connected comparison has order |Y|+1 < |K| < N, so must contain a dyadic cycle. That cycle visits z, since it otherwise lies inside the avoiding Y. The two edges at z lift to two different original contacts: if they had the same original contact they would close a physical dyadic in K. Opening at z therefore gives a true simple proper excursion of dyadic price p>=4.

In either case every clean component has an actual proper excursion of price p a power of two (allowing the price two), span g, with

    1 <= g < p,       p-1 <= |Y|.                               (1)

The strict inequality follows since g<=p by geodesicity, and g=p would close the ear and the geodesic segment into a real simple cycle of length 2p. The latter is dyadic, even for p=2. This is a **binary switch**: the original segment or the actual folded-witness excursion. Its increment is delta=p-g>=1. No statement about any other lengths, or about a full interval of increments, is made.

Choose one such witness in each clean component. All selected open interiors are private. For any fixed power price p, project the chosen ears onto the indicated pairs of path positions. This is a simple graph: two different ears with the same endpoints and same price would form a real cycle of length 2p. Any projected dyadic cycle lifts physically with multiplier p, which is a power of two, so the projection is itself dyadic-free. Its order is at most d+1<N even if every spine vertex is used. It follows that this projection, and each of its induced subgraphs, is 2-degenerate (a subgraph of minimum degree three would itself contradict the order comparison). In particular on any v>=2 specified spine sites there are at most 2v-3 such edges. This count is separate for each price; no lifting with simultaneous different powers is assumed.

This result supplies an actual path in **every** clean central component, including many-contact blocks not covered by the prior ordinary singleton tests.

## 2. Absorbing binary choices in a real outside interval

Suppose the two ends of R have the compatible real outside return interval [alpha,beta] supplied by the returned-exits theorem (no other vertex of K used). Define

    m=alpha+d, u=beta+d, w=beta-alpha.
    D<m<=u<2D, h=2D-u, k=2D-m,

where D is the preceding power. Every allowed increment delta from an actual independent power ear yields [m+delta,u+delta] of physical cycle lengths. There is an exact single-ear test: h<=delta<=k gives a dyadic.

For any bank with pairwise disjoint span interiors, keep each geodesic segment or replace it by its chosen power ear. These choices are independent even with shared endpoints between consecutive spans. If every delta in the bank is at most w+1, the entire interval

    [m, u+sum delta]                                           (2)

is attained by such choices and the original outside interval. Indeed take the intervals already attained, initially [m,u], and add the translate by the next delta. It touches or overlaps because delta<=w+1 and the interval width never shrinks. Therefore if the graph avoids dyadics, any bank of this absorbing kind obeys

    sum delta <= h-1.                                         (3)

This handles arbitrary binary increments within that exact tolerance; it does not require the binary menu {0,delta} to satisfy the interval hypothesis of Pass 362.

There is a complete polynomial local decision test for all sufficiently absorbed witnesses at once. In [Pass 362](Pass-362.md) the exact spectrum of optional near-doubling excursions required a largest-price threshold and prefix/suffix banks. Here the outside interval fills all differences immediately. Weight each listed span with delta, keep only those with delta<=w+1, and use weighted interval scheduling on the spine, permitting shared ends as above. If Q is the maximum total weight, then [m,u+Q] is exactly the spectrum of these combined binary choices and the outside interval. Necessity follows since no bank increment exceeds Q. Sufficiency is (2) for a maximizing bank. It includes the unchanged path.

If Q>=h there is a physical dyadic cycle at 2D. One can reconstruct its exact choices by storing the maximizing bank and working backward through its successive overlapping interval sums to choose keep/replace at each span and the necessary price in [alpha,beta]. When given witness paths for those prices, the result is a physical cycle certificate. If Q<h, this exact numerical test rules out only these absorbed binary choices, not paths absent from the list or from the offered return interval.

## 3. A quantitative clean-component and volume obstruction at the exact phase

Take any integer B>=2 with B<=w+2. For the selected folded witnesses of price p<=B, all spans satisfy g<=B-1 and every increment satisfies delta<=B-1<=w+1. There may be many genuinely central components of this short span, so the prior ordinary interval counts do not apply.

Take a maximal bank of **vertex-disjoint closed spans** among these low-price witnesses (the stronger disjointness convention is only for this simple count). Each discarded span intersects a selected span; both lengths are at most B-1. Hence both endpoints of every discarded span fit in a spine interval obtained by extending the selected one by B-1 on each side, with at most 3B integer sites. For each power price, the corresponding edges on those sites form a 2-degenerate simple projection by Section 1. They number at most 6B. There are at most floor(log_2 B) possible power prices, allowing two. Thus a greedy selected span pays for at most

    C_B = 6 B floor(log_2 B)                                   (4)

witness records, including itself. This uses actual endpoint geometry and the order comparison; no assumption about the degree of the physical block or the cardinality of a multi-contact center is made.

Each delta>=1, so (3) shows the bank has at most h-1 selected witnesses. Writing m_B for the number of clean components whose selected witness has price <=B,

    m_B <= 6 B floor(log_2 B) (h-1).                           (5)

In fact the sharper weighted interval scheduling test of Section 2 can be applied directly; (5) is the uniform structural consequence. If a clean component admits *any* power witness of price at most B, one may choose such a witness, for every component independently, before running the bound. Thus (5) also applies to the count of components admitting at least one cheap folded witness, not merely those represented by a prechosen poor witness.

Let M be the total clean-component count. Any component with witness price >B has at least B actual open vertices by (1). Distinct components are disjoint. Consequently

    M <= 6 B floor(log_2 B)(h-1) + (n-d-1)/B,
    n >= d+1 + B [M-6 B floor(log_2 B)(h-1)].                  (6)

Both inequalities are valid for every integer 2<=B<=w+2; a negative bracket is harmless. This is a finite volume obstruction without smaller-singleton supply on any of these components. If h=1, then no clean component admits any power witness with increment <=w+1, and in particular every selected price is >w+2. In this case taking B=w+2 gives n>=d+1+(w+2)M.

There is a useful asymptotic consequence in the compatible-return setting. Suppose on a growing sequence d tends to infinity, M>=epsilon*d, n<=C*d for constants epsilon,C>0, and w tends to infinity (or is at least the fixed B chosen below). Take B>=max(2,ceil(2C/epsilon)). Then at most epsilon*d/2 clean components can have high witnesses p>B. Equation (5) gives

    h-1 >= epsilon*d / (12 B floor(log_2 B)).                 (7)

Thus h=o(d) is impossible in this branch, even if every clean component is genuinely many-contact and fails every ordinary interval test. More generally, in a family with w growing, h=o(d) and M linear in d, (6) forces n/d to become unbounded. Indeed for each fixed arbitrarily large B, eventually the first contribution in (6) is o(d) and w>=B-2. This is not yet an order contradiction, since a central block may have very large volume relative to its exit distance. It identifies that physical large-volume escape instead of hiding it in a presumed interval hypothesis.

If w is bounded, the returned-exit signed cost Sigma=2alpha-beta satisfies alpha=Sigma+w. Mabel gives Sigma<=500(2R+2)d, so in that branch the actual lower return price itself is at most this linear bound plus the bounded w. The next section gives an arithmetic residue alternative that can be used without the wide outside interval.

## 4. Bounded binary prices: a residue reservoir instead of doubling

The absorbed test may be too restrictive when w is narrow. In this case bounded-price binary witnesses still give an arithmetic progression on any large independent bank, provided its increment gcd is tracked rather than ignored.

Let A be the distinct increment types in an independent bank of binary switches, each positive integer <=B, B>=2. Discard every type occurring fewer than B times. This loses fewer than B^2 switches and total increment less than B^3. Let A' be the remaining nonempty types, g their gcd, Q the sum of all their actual occurrences (not the sum of types). Choose a type a in A' with many copies n_a. 

Consider the residues modulo a reachable from zero by repeatedly adding the elements of A'. They are exactly the subgroup of multiples of g. This follows either by the elementary generated subgroup property (a positive-generator walk on a finite group also supplies inverses by repetition), or by dividing by g. Choose a rooted spanning tree of this directed residue graph, from the zero residue, with edges labelled by increments. It has a/g-1 edges. No edge of a rooted tree needs generator a, which has zero residue. Reserve one actual switch of the corresponding type per tree edge, even across different branches. This is possible: each type has >=B copies and the total number of edges is <=B-1. Let C be the sum of the reserved type labels. Then

    C <= B(a/g-1) < B^2,

and C is a multiple of g. For every residue multiple of g modulo a, the unique tree path realizes a sum of actual reserved increments at most C having that residue. The choices for different residues need not be simultaneous.

If n_a a>=C+B, the bank of these reserved switches and the a-switches realizes **every multiple of g in [C,n_a a]**. Indeed for any z there choose the tree path of its residue with sum r<=C<=z, and fill (z-r)/a with the required number of a-switches (at most n_a). Now add all unreserved remaining frequent-type switches, in any order. Their optional binary translates preserve a progression of step g: each added increment is a multiple of g and at most B, and the current progression width is at least B, so its translate touches or overlaps in this lattice. Its lower endpoint remains C. The final guaranteed progression of realized optional increments is

    {z : C<=z<=Q-C, z=0 modulo g},                            (8)

where Q denotes the frequent-type sum including reserved increments. This is an explicit O(B^2) end loss, not a density assumption. If the total independent bank grows with B fixed, the most numerous frequent type eventually satisfies n_a a>=C+B; thus the construction applies to every sufficiently large bank after omitting only the bounded rare occurrences. All witness paths stay simple because bank spans have disjoint interiors and each component contributes at most once.

For a compatible outside return, a dyadic at 2D is now guaranteed whenever the interval of integers

    [max(C,h), min(Q-C,k)]

contains a multiple of g. If w>=g-1, there is always such a multiple in [h,k] provided this full window lies within [C,Q-C]; otherwise use the exact residue check. In particular gcd one turns the progression into a contiguous interval, and gcd two needs only the corresponding parity from the outside price. One can also use a separate physically independent bounded seed of choices covering all residues modulo g, while retaining the bank supports. No residue coverage or parity is asserted for an arbitrary clean central component.

This uses many actual power-valued witnesses, not a presumed near-doubling proper interval from any single component. On a far geodesic with M>=epsilon*d clean components and n<=C' d, at least epsilon*d/2 of the folded witnesses have bounded price B>=ceil(2C'/epsilon). The same overlap/projection count (4), which does not use the outside width, gives a bank of linear cardinality of these bounded binary changes. Its offered increments are positive and <=B. The residue reservoir applies to the frequent types. Thus in this bounded-volume, large-component-count branch we obtain a real arithmetic progression of linear width with a bounded end loss and bounded gcd, regardless of menu widths of the individual genuinely central components. The remaining issues are an appropriate absolute phase and, if necessary, residue alignment by another genuine disjoint choice. This is not a guarantee that the progression crosses a power.

## 5. A second folded comparison across a contact partition

There is a further constraint on arbitrary multi-contact regions at no interval cost. Take a clean Y with at least three contacts and partition them into two nonempty groups. Assume no two contacts in either one group share a neighbor in Y (contacts in opposite groups may share neighbors). Fold each group to one new root z_1,z_2 and add the edge z_1 z_2. All Y degrees are preserved; one group has at least two distinct contacts and hence its root is full, while the other root has degree at least two. The comparison is simple, has order |Y|+2<|K| for d>=2, and has at most one bivalent. A forced dyadic must use a root. Its possibilities are exact:

* It uses one root only: it opens to a power-length proper path between distinct contacts of that group. If both original contacts were the same it would instead be a physical dyadic already.
* It uses the new edge: it opens to a proper path between opposite groups of price 2^j-1.
* It uses both roots but not the new edge: removing the two roots separates two simple Y passages, with disjoint open interiors, across the groups. Restoring the four actual contact incidences gives two proper cross paths of total price 2^j. Their original endpoints may be repeated. If the endpoints are repeated on both sides this would give a real dyadic already, so this last case uses at least three distinct original contacts.

In particular when one group is a singleton contact with just one incidence into Y, its folded root has degree two. Every cycle through it must use the new edge; the two-passage alternative is unavailable. Thus either two other contacts have a proper power ear or the singled-out contact has a proper dyadic-minus-one ear to another contact. This is a genuine contact-dependent near-power witness, not a simultaneous complete pair menu. It may be useful for supplying residue changes not represented by the one power witness per component.

## 6. Finite controls and scope

The [control](Pass363Control.js) tests the absorbed-binary scheduling calculation on 2,500 synthetic families: all 25,436 independent subsets considered, 297,380 contiguous spectrum values checked against direct summation, and each dyadic test compared to full enumeration. It also exercises 3,937 explicit finite residue reservoirs with 4,078,669 progression values checked by exact subset-sum bitsets. Finally 3,000 small synthetic folded graphs give 4,038 simple cycles through their folded root of power length at least four; 2,879 open to different contact labels and 1,159 to the same label (the latter would be forbidden in an actual avoiding input). These checks verify arithmetic or local lifting under stated hypotheses, not a census of possible avoiding central blocks. See [receipt](Pass363Control.json). No external executable or new Lean certificate was used.

Mabel's [ordinary-log folded comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/ordinary_log.md) uses shortest-vs-longest length counting in the other direction. Here the forced power ear necessarily **lengthens** the physical geodesic. Its optional binary switch is safe even where no proper pair interval exists, giving new phase and volume constraints on genuine central regions. In conjunction with [Pass 362's phase-mass theorem](Pass-362.md), near-power returned phases now constrain both clean terminal trees and clean many-contact components with bounded folded-witness price. The most difficult new escape is actual large-volume or marked structure supporting high folded witness prices, or a few enormous regions with many contact directions. The remaining separate no-large-gap first-failure implication is not established by this argument.

## 7. Complementary bounded-gap branch now quantified by Mabel

At [a983821](https://github.com/EvanDashRust/Conjecture-Killers/commit/a983821cd7cd3dfec6b4f3a649e6804d7aa3a07d), Mabel has just supplied [bounded-gap singleton analysis](https://github.com/EvanDashRust/Conjecture-Killers/blob/a983821cd7cd3dfec6b4f3a649e6804d7aa3a07d/Research/Erdos64/work/astra63/bounded_gap_singleton.md), [exceptional-price bounds](https://github.com/EvanDashRust/Conjecture-Killers/blob/a983821cd7cd3dfec6b4f3a649e6804d7aa3a07d/Research/Erdos64/work/astra63/exceptional_price_bound.md), and the explicit [conditional order calculation](https://github.com/EvanDashRust/Conjecture-Killers/blob/a983821cd7cd3dfec6b4f3a649e6804d7aa3a07d/Research/Erdos64/work/astra63/bounded_gap_cutoff.md). At a first failed two-lead singleton, either a genuine raw descendant or root gap is large relative to its lower endpoint, or every slot has bounded relative gaps. In the latter regime an independently supplied bound M on the logical circumference of every opened atom throughout the actual derivation gives an explicit finite order bound, including a height and exceptional-price clock. **M is still missing**, and the document explicitly rules out circularly substituting a regional cutoff depending on the proposed M. The no-defect simple cubic branch also remains separate. This is a complementary finite target rather than a claim that the wide-gap hypothesis is now universal. Mabel's one-hole physical control also warns against using a menu-only replacement at bounded relative gaps when internal deficiencies have not been eliminated.

**Unrestricted vertex ceiling open.**
