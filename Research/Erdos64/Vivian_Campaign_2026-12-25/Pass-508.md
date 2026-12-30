# Pass 508 — An effective finite band ceiling independent of the modulus

30 December 2026 UTC. Instead of enumerating another selected small-band topology, we prove a uniform, effective logical-order bound for **every** actual band with normalized cross-price cap eight, and with cap nine when the two feet sets have opposite homogeneous phases. This has no assumption on actual maximum degree, number of off-foot components, or expanded child order. It gives an effective finite physical-core ceiling for a whole congruent slot of true maximum at most 9g/2 at fixed pure-power modulus g, with arbitrary exact or varying child menus. In particular the remaining single-band P=4g roots are now a bounded finite search, and all no-arm root skeletons at P=5g have bounded order as well. The numerical bounds are huge; the searches and the unrestricted absolute ceiling remain open.

A separate independent audit of Pass 507, incorporated in §6, evaluates all six multiband weighted templates symbolically at every modulus and gives substantially tighter exact physical-core caps for two fixed moduli. It confirms that increasing the earlier weighted fixture sweep alone cannot finish the problem.

## 1. Actual band and a weighted length bound

As in Passes 500–507, put h=g/2, a power of two >=2. An actual band interior J is a connected weighted simple graph with two distinct X feet and two distinct Y feet (the sets can share feet). Its cap has two local terminal vertices a,b, each joined to its own two actual feet, and the marker ab. That cap is simple and 3-connected. Each genuine internal link has positive actual representative price an integer multiple of h; all its representative prices satisfy the same two-phase law. Work in units h, choosing arbitrary simultaneous real internal representatives. We require every distinct X-to-Y simple path in J to have normalized price <=C. Coincident feet allow zero. A genuine weighted cycle of power-of-two total in J would produce a forbidden physical dyadic, since real slot expansions are private.

**Theorem.** For C<=8, J has an explicit absolute logical-order bound depending only on C. The same holds at C=9 if the two feet on each shore have a common phase and those two shore phases are opposite. No exterior terminal price assumptions are needed. In particular we do not prohibit cycles through a single contracted terminal with a symbolic weight.

First we bound the length of every weighted simple path in the cap. Temporarily assign price one to the four cap leads and the marker, purely as a metric upper-bound device. Every actual marker-avoiding a-b path in this weighted graph has weight <=C+2, and every interior link has representative weight <=C: use the common-cycle theorem in the 2-connected cap for that link and the marker, then delete the marker. A cycle with the marker has size <=C+3. For any other cycle, link a,b to distinct cycle vertices by vertex-disjoint paths, possibly trivial, avoiding the cycle until their ends (set-Menger). The accesses do not use ab: the other terminal is occupied by the other access. The longer of the two positively weighted cycle arcs together with the two accesses gives a marker-avoiding a-b path. Consequently the weighted circumference of the cap is at most 2(C+2).

Use [S. C. Locke, Relative lengths of paths and cycles in k-connected graphs, JCTB 32 (1982), 206–222](https://www.sciencedirect.com/science/article/pii/0095895682900363), also used in Mabel's [path price cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/path_price_cut.md#other-paths). For k=3 its covering theorem supplies ten cycles covering each edge of a specified path at least four times. Multiply each edge incidence by its positive weight. The sum of the ten cycle weights is at least four times the path weight, and is at most 10*2(C+2). This gives the weighted as well as unweighted path bound

    L = 5(C+2).

This upper-bound use of virtual leads never asserts a physical dyadic at one of them. A weaker elementary substitute is L=(2(C+2))^2 in logical steps by the [vine bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/vine_triples.md#a-vine-and-the-path-intervals-it-omits), and then weight <=CL. We use Locke's stronger bound in the explicit calculation.

## 2. New three-contact obstruction for two power-free components

Let F be the union of all real feet (at most four). Suppose S and T are disjoint connected nonempty sets of nonfoot vertices, with no edges between them and with all their outside contacts in a set B of labels disjoint from both sets. They each attach to three distinct shared labels p0,q0,r0 in B. They are called power-free if **no** simple path between two distinct boundary labels, with nonempty interior completely in that set, has normalized length a power of two. In particular, for any shared label pair we can find such a path, by connectivity of each set. It has at least two positive edges. If its ends have equal phase, its positive even price must be at least six (two and four are powers); if different phase, its odd price must be at least three.

We need access paths, not simply a combinatorial triple of common labels. Choose any actual foot f as a third target beside a,b. The three distinct labels and the three distinct targets, allowing trivial paths where their sets intersect, have three vertex-disjoint links in the local 3-connected cap by set-Menger. Trim at the last label of the chosen triple and at the appropriate targets; in particular the links do not traverse another occupied target. Name the label reaching a as p, the label reaching b as q, and the one reaching f as r. Removing a and b from their respective links leaves pairwise disjoint real access paths from an X foot x to p, a Y foot y to q, and the specified foot f to r. They are disjoint from a,b and each other. Some of the prices may be zero. For the argument first assume the links avoid S and T. We will establish their required avoidance by counting below.

### 2.1 Cap eight, arbitrary foot phases

Connect from x to p by its access, traverse the p-r path in S, then r-q in T, and the q-to-y access. This is a simple real cross-foot path, because the components and access interiors are disjoint and p,q,r are distinct. If p,q have opposite phases, the two connector prices are at least six and three in some order; if all three labels have the same phase, at least six and six. Both violate C<=8.

The only remaining phase pattern has p,q equal and r opposite. If f belongs to X, use its access to r, the r-p path in S, then p-q in T and the q-Y access. This pays at least three plus six. If f belongs to Y, instead join the X-to-p access, p-q in S, q-r in T and r-to-f access. Again at least six plus three. If f is shared choose either interpretation. This is an actual simple path, not a three-arm walk through a common joint. Thus two power-free components with these three disjoint accesses are impossible under the stated cap.

### 2.2 Cap nine with homogeneous opposite foot phases

Choose phase zero for both X feet, phase one for both Y feet. Among the three boundary labels, select the third target f from the shore of the majority phase (one exists even when all labels have the same phase). Use the same two cross paths as above. Let the access prices from x,y,f to p,q,r be alpha,beta,gamma. They are nonnegative, with parity fixed by phase.

If all labels have the same phase, the initial route already pays at least twelve. If p,q have the same phase and r is opposite, the second cross route pays at least nine, so both its access prices must be zero. When f is on the X side this forces r phase zero and q phase one, hence p also phase one. The majority phase would then be one, contrary to f having been chosen from the majority phase zero. With f on Y the exact reflected contradiction holds.

If p,q have opposite phases, the first route pays at least nine, forcing alpha=beta=0 and p,q to have phases zero,one respectively. The majority-phase choice of f ensures r has the same phase as the other starting foot on that shore (p for X, q for Y). The second route also pays at least nine and forces gamma=0. Assume f is on X. The two routes have respective pairs p-r and r-q, r-p and p-q. Both caps force the same-phase pair to have price exactly six and each opposite-phase pair exactly three. Interchange S and T and make arbitrary independent selections of the component passages. It follows that in each individual connected component ALL p-r paths have price six, while ALL p-q and r-q paths have price three. The case f on Y is symmetric.

Such a connected component is impossible. Pick a price-three p-q and a price-three r-q path through that one component. If they share an interior site, their prefixes to that site, each of price at most two, give upon erasing loops an internal p-r path of positive even price at most four. It is a power of two, contradiction. If the interiors are disjoint, join them by a simple positive-price connector with just its two ends on the respective interiors (component connectivity). Write the two original paths as prefix/suffix weights a0,3-a0 and b0,3-b0, at the two connector ends. If the connector costs t>0, the crossed paths from p to q and r to q have prices a0+t+(3-b0) and b0+t+(3-a0). Both are genuine simple paths entirely through the component. Their sum is 6+2t>6, so one exceeds three. This contradicts the full paths' prices just forced. Thus the ninth-range homogeneous odd case has the same two-component exclusion. No price upper bound or artificial cycle at the outside terminals was used to obtain the final connected-component contradiction.

## 3. Uniform finite branching without any bounded-degree hypothesis

Run a depth-first search forest of the genuine J after deleting the real feet F. Root each remaining connected component. Let the current vertex's child subtrees be the subgraphs induced by the corresponding DFS descendants; at a virtual root use all roots' subtrees. They are connected and pairwise have no cross edges. By the DFS ancestor property, every exterior neighbor is among the actual ancestor stack (including the current parent) and the real feet. Call this set B, of size b. The path bound gives b<=L+5. Every child subtree has at least three distinct outside neighbors: deletion of at most two otherwise isolates that subtree from a surviving cap terminal, contradicting 3-connectivity. Thus it has three boundary labels to choose.

Charge a child subtree of the first kind (one offering a power path between boundary labels with nonempty interior in the subtree) to any one such unordered pair and price. The path has price at least two, at most L by the actual weighted path bound, so there are at most k=floor(log2 L) possible power prices. No two distinct child subtrees can pay the same pair and price: their private interior paths close a real dyadic of twice that price times h. Hence at most k*choose(b,2) children of the first kind.

All other child subtrees are power-free. Assign each any triple of its actual boundary labels. There are choose(b,3) possibilities. Fix one triple and take the three disjoint access paths to a,b,f from §2, with the majority-phase choice of f in the cap-nine case. These paths may initially pass through child subtrees of that triple. However each excursion into any of the child subtrees from outside must start and end at B, at distinct B vertices, since the targets and starting labels are outside all child interiors. Across all three pairwise disjoint simple paths there are at most b visits to distinct B sites. The total number of distinct child subtrees touched is therefore at most b: each excursion corresponds to a successive pair in a path's ordered B-visit list. Even if one child is touched more than once it costs at least one such excursion, and shared endpoints of consecutive excursions do not increase the number beyond the number of visits. The third target f and either terminal never lie in a child subtree.

If there were b+2 power-free children assigned to the fixed triple, at least two would be missed by all three accesses. Use those two for S,T in §2. Their boundary labels certainly include the selected triple, and their pairwise connecting paths exist within their own interiors, with the price floors proved there. The required private paths are now licensed in the actual graph. This contradiction shows at most b+1 children per triple, with no need to assume they have identical shapes or equal prices.

This gives the effective branching bound

    D(b)=k choose(b,2)+(b+1) choose(b,3).
    b0=L+5, D=D(b0).
    |J| <= B_C := 4 + D^(L+2).

Indeed there are at most L+1 levels in each DFS tree (the tree paths also obey the simple path bound), and branching including the virtual root is at most D. The nonfoot order is at most the sum D+...+D^(L+1), which is at most D^(L+2) for D>=2. Coincident feet only reduce the initial count. No estimate of physical restoration order, number of edge weights realized by a child, or maximum original/labeled degree is used, and every forbidden dyadic is on a true private-expansion cycle.

Exact constants from the independent arithmetic control are:

| normalized cross cap | L | b0 | D | decimal digits of B_C |
|---:|---:|---:|---:|---:|
| 6 | 40 | 45 | 657690 | 245 |
| 7 | 45 | 50 | 1005725 | 283 |
| 8 | 50 | 55 | 1476585 | 321 |
| 9 (opposite homogeneous phases only) | 55 | 60 | 2096270 | 361 |

These are deliberately conservative effective bounds. They are not claimed attainable and are far too large for naive enumeration. Their significance is that the logical class is genuinely finite rather than relying on an unevaluated local compactness theorem or a guessed search cutoff. The proof of cap nine is separate: without its homogeneous opposite-phase foot assumption the phase/third-foot argument need not apply.

## 4. Whole physical congruent-core order for P<=9h

Consider the entire complete actual nonshort two-terminal slot W below N of Pass 494, with every through price congruent modulo a pure power g>=4, h=g/2. The actual full private restorations of its original interior bivalents to v are available for smaller comparisons, but their order is not bounded. Set P to its complete true through maximum and assume P<=9h. Neither phase zero nor failure of the proper-arm test is needed in this section.

Every actual SPQR descendant inherits the modulus by independent substitution on a true root through path. Its maximum cannot exceed the parent's maximum, again by substitution. All R interior weights have the two-phase law modulo g; their real positive prices are multiples of h. The genuine 3-connected cap and two-face ordered-band decomposition apply: a nonpath piece has at least three original internal bivalents by the fixed-two-spare comparison, so the full private restoration comparison gives at most two physical incidences at each pole, exactly as in [Pass 494 §§2–3](Pass-494.md). In particular R root poles have two nonmarker lead incidences, and parallel nodes are binary.

For any local X-Y path in any ordered band, concatenate that choice with actual connected passages in all other bands and actual seam links and terminal leads. Since these pieces and child interiors are private this is genuinely simple. It must cost at most P. The two terminal leads outside the band together have positive price at least two, even without the no-arm short-lead assumption. Thus every such internal path has normalized price <9 and hence at most eight. Apply §3 to every band independently. There are at most eight bands in any R atom: choose distinct entry and exit feet in each successive band (possible by their distinct feet on both sides and the two end choices), so an all-turn true path pays at least h per band plus the positive exterior. A simple R skeleton therefore has at most 2+8B_8 real sites including its poles, and at most (2+8B_8)^2 real child links.

This controls the whole physical recursion:

* S nodes have at most P children (every positive series link can be traversed once).
* P nodes have two alternatives by the already stated restored one-defect comparison.
* Every child of an S or R node has maximum strictly less than the parent's maximum, since it lies on a genuine full path using at least one further positive link. At a P node it can have equal maximum, but consecutive P nodes are merged in the reduced SPQR tree.

A root-to-original-edge path has at most P-1 strict decreases, and at most P equal-maximum parallel steps (not consecutive), so depth <=2P. Write

    Q=max(2, P, (2+8B_8)^2).
    |E(W)| <= Q^(2P+1),     |V(W)| <= 1+Q^(2P+1).

Original real unit edges can be treated as leaves; the count includes all exact and variable physical expansions, not just the price of one route. This explicit fixed-P bound differs from Pass 507, which used six exact root types and a much sharper binary-exact edge bound but only in the multiband fourth-range no-arm class. It does not assume a bounded restoration menu or size. **It bounds the original physical core, not the additional arbitrary restorers, and the condition P<=9g/2 remains necessary in this result.** In particular g itself has no unrestricted cap here.

## 5. Consequences for the no-arm root campaign

For genuine phase-zero surviving pure-power no-arm slots, Passes 499–504 give P>=4g. At P=4g the entire actual core, including the previously unresolved single-band case at g=4 or8, is subject to §4. Thus those single-band logical and raw-core classes have an effective finite ceiling. They do not need a separate small-component classification to justify finiteness. A search would still have to account for full restored physical order and the no-proper-arm condition; an abstract weighted surviving skeleton is not a counterexample.

The higher P=5g root also has an absolute logical-order bound. For q>=2, the Pass 501 two-end bills and exterior bill >=h leave at most 7h for any end-band cross path (other end pays >=2h independently); in a middle band the other two ends pay >=4h, leaving cap <=5h. The bound P>=g ceil((q+3)/2) gives q<=7. If q=1, the equal literal lead prices A,B satisfy d=A+B a positive multiple of h by Pass 500. In the bill-one case d=h, X and Y have opposite homogeneous phases (all true terminal prices divisible by 2h), so the internal cap is nine and §2.2 applies. In the larger bill case internal cap <=8; §2.1 applies with no extra phase restriction. The one-band cap-nine argument covers the next odd range without any assumption of bounded actual degree. At this P we only conclude a root-skeleton bound; §4 does not automatically apply to all descendants, since their maximum may exceed 9h.

## 6. Independent symbolic audit and exact SP refinement of Pass 507

Credit: an independent background mathematical audit of Pass 507 suggested replacing the sample sweep of its six exact weighted multiband templates by a symbolic support enumeration, and improving its exact physical link bound. I independently reproduced both in the [standalone control](Pass-508-controls.js).

Keep A,B in {1,2}, d=A+B, h a power, d<h (for the two thin and even triangle cases at the remaining h>=4 this follows from d!=h; h=2 already fails). Prices of each of the six exact templates are affine integer expressions in h,A,B and (for q=3) seam s, with t=2h-d-s>0. Enumerate every simple cycle by its edge support and add these coefficient vectors. The union of all non-split cycle prices is

    2h+2A, 2h+2B,
    4h±2B,
    6h, 6h±2B, 6h-2d,
    8h-2A, 8h-2B, 8h-2d,
    10h-2d.

All lie strictly between successive powers under d<h. In the q=3 class the additional prices are

    2h+2(A+s), 4h+2s, 6h-2(A+s), 8h-2d-2s.

The second and fourth (the latter equals 4h+2t) lie strictly between 4h and 8h. The first and third lie strictly between 2h and 6h and hit 4h exactly when A+s=h. Symbolic enumeration also yields exactly {2h,4h,6h,8h} for the complete terminal spectra of all six types, with every original outer incidence covered by at least one of the three power prices. Thus the abstract root-only tests leave exactly 8h labeled parameter rows at every dyadic h>=8: 20 two-band rows and the sum over four lead pairs of (2h−A−B−2)=8h−20 three-band rows. At h=4 they leave 25 rows, at h=2 none. These are constructor rows, not distinct physical counterexamples. No further sweep of the very same weighted tests at larger moduli can close this branch.

For an exact binary physical SP child of common through length l, define e(1)=1. For l>=2 take the maximum over the series splits e(i)+e(l-i). Also include 2(2+e(l-2)) when l>=3 and l is NOT a power of two. This counts the two literal boundary unit links per parallel alternative, and excludes a parallel root at dyadic l (two equal alternatives would close a physical dyadic). This simple recurrence bounds all real physical edges by the inherited binary SP structure of Pass 497; it may overcount unrealizable combinations. For a logical root of n sites and exact real prices l_e, count at most n+sum(e(l_e)-1) original physical sites, since child interiors are private. Independently evaluated across the exact symbolic feasible rows, in the order q2 both thin, q2 even triangle, mixed triangle, mixed four feet, mixed four feet plus edge, q3, the bounds are:

    g=8:   418, 185, 262, 146, 305, 191.
    g=16:  83644, 3197, 11906, 2328, 12579, 6821.

In particular the uniform original-core bounds at those two fixed moduli improve to 418 and 83,644. Neither the recurrence nor the evaluated root spectra accounts for private restoration interiors. Further progress in these exact configurations must use new true constraints there, not merely extend the finite h sweep.

## Verification and status

[Control](Pass-508-controls.js) · [Receipt](Pass-508-controls.txt). The phase obstruction arithmetic and actual private weighted two-component paths are independently exercised, as are the cap-nine connected-price-three contradiction, explicit branching constants, symbolic cycle supports and SP recurrence. The general graph lemma is a written proof with Locke's primary theorem as the path-cover input; no end-to-end Lean verification, unrestricted absolute ceiling, or complete finite census of the remaining physical slots is claimed.
