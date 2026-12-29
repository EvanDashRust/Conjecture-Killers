# Pass 479 — Exact series/parallel cores, leaf localization and branching cost

29 December 2026 UTC. Follow-up to [Pass 478](Pass-478.md), [Pass 477](Pass-477.md), the unrestricted arbitrary-arm weave of [Pass 474](Pass-474.md), and Mabel's source head [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63). The aim is to replace the remaining exact two-foot component by a more specific structure, without assigning an unproved weak interval to any raw body.

## 1. Every exactly constant two-terminal return core is series/parallel

Work with the whole return core F on x,y in a finite simple dyadic-free physical graph, not with a chosen proper passage alone. Its completion by a virtual pole edge is 2-connected (allow a single edge), and all its actual x,y path lengths are exactly the integer s. Use the reduced rooted SPQR decomposition as in [clean strands](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/clean_strands.md#decomposition-and-clean-pieces). Every child has an exactly constant true menu, since a fixed terminal path using that link admits any of its actual independent child choices.

There is **no rigid R node**. Indeed choose an actual representative of every child link. Every local pole path in the rigid skeleton has the same integer weight. Apply the band construction of that proof and the [interior-link theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/interior_weights.md), with abelian group the integers (not a fixed residue ring). Every band has connected interior on at least two sites and hence an internal link. Its weight w>0 would satisfy 2w=0 in the integers, impossible. Thus F is a two-terminal series/parallel network built of unit links. At any parallel node all alternatives have the same actual length. They cannot have length one (simplicity) or two (square), or any power of two (two alternatives form a dyadic cycle). In particular the common length of a nontrivial parallel node is at least three.

In the successful exact off-rail two-foot component, the open interior E is connected after deleting both feet and the folded apex. Every component of E outside the return core attaches to just one joint. A parallel **root** of F would leave separate nonempty branch interiors after deleting x,y; the hanging pieces cannot connect them without belonging to F. This contradicts connectedness of E. The direct-root case is impossible since the feet are not joined by an edge in the component. Thus the root is series, and x,y do not lie in one common nonbridge block. This removes the rigid as well as the single-root-parallel geometry from this residual case, without using V/W.

Each nonbridge block in the chain must have at least **three internal bivalents**. If it had at most two, the [fixed-pair two-spare step](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/fixed_two_spare_step.md) in the square-free 2-connected block would give a one- or two-edge length variation between its two chain ports. All nonport degrees in the block equal their degrees in F. Thus these are also bivalents of the full return core, and each makes a distinct physical apex-incidence demand as in Passes 477–478. A chain with any nonbridge block therefore needs at least three such incidences.

## 2. Nonleaf feet have genuine power access; only short initial mixed leads remain

Keep a successful exact two-foot fold as in Pass 478. Write v for its new apex. Every nonpole bivalent of F is restored to full degree either by a direct incidence to v or by a private hanging side that reaches v. Every hanging component attaches at one joint; keeping its incident edges to v and to its joint restores all its interior stars. No degree assumption on v is needed. A foot has no hanging side outside F: such a side could meet E outside that attachment only via v, which is not part of connected E, and so would disconnect E after deleting the feet. Its degree in the fold equals its degree in F.

**Nonleaf claim.** Every nonleaf foot x admits a genuine power access to an actual exterior label, with interior in E avoiding y. Keep the first nonbridge chain block from x to its other port z and every missing direct or hanging incidence at its internal sites. It has z different from y by §1. It sees v at at least three distinct incidences from its internal bivalents. The true retained x and z degrees are at least two. Merge x with v, keeping z. A duplicate edge supplies length two from x to v; otherwise the merger has full degree and all interior vertices except possibly z are full. The graph is strictly below N, so its forced dyadic must use the merger and open to a genuine x-to-v path; the old entire fold was dyadic-free. It cannot use y, which was omitted. Unfold the final incidence at the actual label.

If both feet are nonleaf the same argument at the opposite end gives their two individual power offers. Their supports may meet at a shared intermediate chain joint, so keep them as one group when using the Pass 478 bounded-power crowding argument. Any actual overlap of their open supports still implies their exact rail separation is at most the sum of the two selected prices, exactly as for the leaf-foot offers.

**Leaf prefix claim.** Suppose x is a leaf and there is a nonbridge chain block whose far port, read from x, is not y. Keep the prefix from x up through the first such nonbridge block, together with all needed apex arms at its internal sites. Some nonbridge block ends before y; in particular the first one does. Its three internal bivalent demands give v at least three incidences. Merge x and v; the x leaf contributes one edge, and the merger is full unless a duplicate already gives a length-two opening. Only the far port z may be bivalent, and z has degree at least two in the block retained. The same smaller comparison forces a genuine x-to-v power avoiding y. This eliminates every case with two or more nonbridge chain blocks, and also the case where a sole nonbridge block ends strictly before y.

If F is a path, both feet are leaves, and Pass 478 §2 already supplies their offers. If the single nonbridge block instead ends at y and starts at a, the physical prefix from the leaf x to a is a unit path of length t>=1. If t>=3, retain just its first three edges, both true arms of the two internal bivalents, and the final joint. There are at least two apex incidences in those different supports. Delete the retained last leaf joint (its endpoint is not y), leaving at most one deficient neighbor; merge x and v. The graph has at most one bivalent (or a duplicate has supplied length two). A forced dyadic opens to the desired power. In particular, a mixed leaf foot still lacking a power access must lie at **t=1 or t=2** before the sole nonbridge block at the opposite foot.

At t=2 the sole interior vertex w of the lead has a genuine arm. If it is direct, x-w-v has price two. Otherwise the fixed prefix from x to w has one unit. If the true ordinary chain arm at w has join debt delta<=0, the prefixed chain has debt<=1 and gives an exact power by Pass 474 §5. If the arm offers [a,2a-1] or a stronger integer interval, its prefixed interval contains a power, allowing one and two. Thus even the t=2 residual requires a saturated arm with no such interval. The bounded-ratio/large-price activation of Pass 477 §4 is applicable. The claim does not cover arbitrary leaf t=1 before the block. In particular we do not count that leaf automatically as a power source.

### Complementary offers for the remaining mixed pairs

Suppose at least one foot is nonleaf. Merge the two feet x,y in the original full successful fold, retaining the actual apex. There cannot be a duplicate from a common neighbor (that would give a length-two exact proper passage and hence a square with the rail), there is no foot-to-foot edge, the new degree is at least three, and v has degree at least two. All other interiors are full. The one-defect comparison forces a dyadic using the merger; its opened x-y path cannot avoid v, since otherwise its price equals s and the original rail and the exact ear form a dyadic of length 2s. Hence it crosses v exactly once. This gives *two jointly open-disjoint actual offers*, one at each foot, whose prices a_x,a_y satisfy

    a_x + a_y = P,                                    (1)

a power of two. These individual offers are not asserted to be powers. The joint support avoids the other fresh foot until the indicated final endpoint (it is one simple opened path), and the final v incidences unfold to actual labels. We record (1) as an exact supplemental constraint rather than use it as an unproved ordinary interval.

### What changes in the small matching lemma

The eligible bounded-power offer construction of Pass 478 now covers every nonleaf foot, both-leaf configurations, and mixed leaves except for the short-prefix structures just described. For two feet of the same exact component retain the shared-support group of size at most two. The proof of the coordinate crowding inequality applies unchanged. In its denial regime t_matching<m/L^4, h_2=O(m/L³+L²(q_s+d+1)), T=L², at least (1/4-o(1))m positions must be expensive or lie in the precise residual mixed leaf structures. In every such residual pair the opposite nonleaf has an exact power offer, and (1) holds separately. This is a strictly narrower residual than excluding all nonleaf two-foot components. There remains no proof that those residual pairs cannot be numerous.

## 3. A path-versus-total-damage entropy inequality for exact cores

This is a separate quantitative structural constraint, useful when a dense folded apex can hide its marked sites in nested branches. Let B be the total number of internal bivalent sites of an exact return core F, and b the maximum number of those sites on one simple x,y path, excluding its poles. Both are actual vertex counts. All such paths have length s. Then for a nontrivial core b>=1 and

    s <= 1 + b(5/2 + log_2(B/b)).                      (2)

In a parallel-root subtree one has the stronger estimate s<=b(2+log_2(B/b)). If B=0 the exact core is a unit edge by §1 (a nontrivial series path or a parallel alternative must contain a bivalent). Formula (2) is thus interpreted only for b>=1.

### Proof by reduced series/parallel decomposition

An S node is a sequence of bare unit links and P children in the reduced tree. If it has a bare links and p nontrivial P children, denote by J the number of joins of two adjacent bare links. These and only these series joins are actual nonpole bivalents; a P child has degree at least two at each port, whereas a bare link has degree one there. Bare runs give

    a <= J + p + 1.

Let B_i,b_i be the counts for the P children. At S we have B=J+sum B_i and b=J+sum b_i, since passages concatenate independently. At P, B=sum B_i over alternatives, b=max b_i, and all alternative lengths are *equal* to s. Every nontrivial P subtree has b>=2: its S children all have length at least three; a bare-only branch has at least two internal joins, and any branch with a P child inherits at least two by induction. Therefore p<=sum b_i/2 at an S node.

Define E(B,b)=b(2+log_2(B/b)). Concavity of log gives the additive inequality

    sum E(B_i,b_i) + 2J <= E(B,b).

Using the stronger bound s_i<=E(B_i,b_i) for the P children, an S node has

    s <= sum E_i + a <= E(B,b)+b/2+1.

This includes a bare-only path directly. At a nontrivial P node pick the alternative with smallest total B_i, so B_i<=B/2, and b_i<=b. One has

    E(B_i,b_i) <= E(B,b)-b.                            (3)

If b<=B_i, use monotonicity of t(2+log_2(B_i/t)) for 0<t<=B_i and log_2 B_i<=log_2 B-1. If b>B_i, E(B_i,b_i)<=2B_i, and the right side of (3), b(1+log_2(B/b)), is concave in b. On [B_i,B] both endpoint values are >=2B_i because B_i<=B/2. The inequality follows. Since b>=2, the S alternative bound gives s<=E_i+b_i/2+1<=E(B,b). This establishes the induction. No assignment of an interval, even to a leaf, was used.

### Selective exceptional version

More generally mark bivalent sites good when their arms satisfy the [paired clean-strand](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/paired_clean_strands.md) two-step and paired six-step exclusions, e.g. true direct units or weak intervals. Count only the remaining exceptional internal sites in B and b. All the clean-strand conditions inherit to each subtree, since its interior has no other outside incidences in F. An exact subtree with B=0 is a path of length at most three by that theorem, so every P child has b>=1. A bare run between P children now has at most two successive good bivalents; if its bad count is J_run then its number of bare links is <=3J_run+3. Hence at S, a<=3J+3(p+1), p<=sum b_i. Replace E by

    E_*(B,b)=b(12+6 log_2(B/b)).

At S the same concavity gives s<=E_*(B,b)+3b+3 if B>0. At P if any alternative has B_i=0 then s<=3 and b>=1, which gives s<=E_*. Otherwise a smallest-B_i branch has B_i<=B/2. Now E_*(B_i,b_i)<=E_*(B,b)−6b: the same monotonicity and concavity proof as (3), with b>B_i handled by endpoints b=B_i,B (both at least 12B_i). Because 3b_i+3<=6b for b>=1, the stronger P inequality s<=E_* follows again.

Thus for exact F with B>0,

    s <= 3+b(15+6 log_2(B/b)).                         (4)

The clean case B=0 means s<=3. This is not asserted for a merely congruent but nonconstant menu; the minimum-B branch step uses exact equality of lengths. In a folded two-foot component the B genuine bad bivalents each need an actual apex incidence (excluding any old exceptional joints charged separately), not necessarily a different exterior label. In particular either a single through path visits many bad joints, or the total number of such apex demands is exponential in the ratio of length to visible bad joints:

    B >= b * 2^((s-3)/(6b)-15/6).

This turns the potential evasion by branching into a quantified incidence requirement. It is not a bound on apex degree or on the number of dense folded components.

### A sharp qualitative obstruction to putting all marks on one path

For h>=1 define F_h recursively. F_1 is two internally private unit paths of length three between its poles. F_{h+1} is two parallel alternatives each made of a bare unit lead, a private copy of F_h, and a bare unit lead. Every pole passage has length s_h=2h+1. All cycle lengths are among 2s_i=4i+2 for 1<=i<=h, hence none is dyadic. Each x-y path visits exactly two internal bivalents, but the total is B_h=2^(h+1). The newly introduced series joints have degree three. Thus a bound s=O(b) without logarithmic branching loss is impossible in this exact-core model. This control is not a graph of minimum degree three and not a counterexample to Erdős 64; indeed no apex or restored full arm hypothesis was imposed. It records why selecting a single path cannot be presumed to reveal the entire marked supply.

## 4. A nested exact branch switch bank

The branching obstruction also supplies an independent route variation when two nonempty flanks occur at successive levels. Consider a chain of nested exact parallel subtrees with pole prices s_i, in which the chosen outer alternative through the next inner subtree has two **nonempty, physically private** flank paths of lengths a_i,b_i>=1 from its two inner ports to the two outer ports. Thus s_{i+1}=s_i+a_i+b_i. At every inner parallel node choose any other actual bypass of exact length s_i, disjoint from the used child interior. Assume an inner approach starts at its left port, misses the other port and all these remaining bypass/flank supports internally.

At level i one may continue on the same side via its flank, or switch by the private bypass between the current two ports before taking the other flank. The strict positive flanks keep all successive pole pairs disjoint. At a pair of consecutive levels i,i+1 one can stay left twice, or switch right and then left. Both begin and end on the same left side. The extra cost of the second choice over the first is

    s_i + s_{i+1} + b_i - a_i = 2(s_i+b_i).            (5)

All pairs of consecutive levels chosen disjointly furnish independent changes; no repeated vertex in one actual outward route occurs. Reflect for a right-side base route to get gain 2(s_i+a_i). For successively chosen left-return pairs i,i+2 the gains strictly increase, with difference

    2(a_i+a_{i+1}+b_{i+1}+b_{i+2}).

In particular if all flanks lie in [1,W], these differences lie between eight and 8W. If k such pairs are available, the ordinary set of gain sums has at least floor(k/2)*ceil(k/2)+1 distinct prices: take all sums of r=floor(k/2) gains, and advance the chosen indices monotonically one at a time from the earliest r to the latest r. Each step strictly increases the sum and there are r(k-r) steps. This is a true internal path menu containing quadratically many values, even though the **outer pole-to-pole menu of the whole exact core is constant**. The switch route begins inside a parallel alternative, not at an outer pole, so there is no contradiction in that distinction.

A chain with many two-positive-flank levels thus has an exact independent variation bank accessible at an internal site, which may be useful with the opposite-joint arms and Pass 474 donor tickets. Two-sided positive flanks, an actual entry support and endpoint parity are necessary; neither a zero-length flank nor an arbitrary inner approach should be counted as a free switch. We have not yet constructed a general even-step progression or paired these banks with actual end arms across every dirty core.

## Status

Exact successful two-foot components are now series/parallel; every nonleaf foot admits a genuine power offer, and the difficult mixed leaves are restricted to short leads into a sole parallel block, with complementary power offers. The exact-core damage entropy estimate and switch bank make the hidden branching alternative quantitatively explicit. The high-price dominant raw arms and the remaining no-raw one-apex signed/gcd transfer are not fully discharged. No absolute logical circumference, unrestricted vertex ceiling or new Lean verification is claimed. The [controls](Pass-479-controls.js) test the entropy inequalities, exact branching obstruction and independent nested-switch arithmetic. [Receipt](Pass-479-controls.txt). They do not verify the earlier SPQR/band or one-defect comparison dependencies.
