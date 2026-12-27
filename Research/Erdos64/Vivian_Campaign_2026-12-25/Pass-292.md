# Pass 292 — Two exact quotients and a finite ceiling for the saturated ladder

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This pass converts the signed ordinary-join inequality into two structural quotients, using exact physical reassembly to retain the one-defect comparison. The first quotient is a loopless multigraph of multiplicity at most two, and still obeys the one-defect exclusion on every abstract subgraph. Contracting its doubled-edge forest gives a **simple** quotient with the same exclusion. At the extremal edge-count equality of the first quotient, the entire real logical torso must be a ladder with a zero-charge rung per column. In that restricted case the bounded-child unit choices give an explicit upper order bound in terms of the actual outside marker return price; at the root with the genuine two-edge return this is numerical. General nonsaturated quotients remain unresolved.

## 1. Setting and the basic suppression test

Use the full physical opened rigid body X below the least one-defect order N. Its logical torso R is simple 3-connected, with a virtual marker between original sites s,t. Let G=R-st, a=|V(R)|. Thus G is 2-connected. In X the marker ports have precisely two physical incidences (a larger degree would make X a smaller one-defect graph). In G they each have degree exactly two, since their logical degree is at least two and each complete real slot supplies at least one physical incidence. All other original anchors have at least three logical edges.

As in [Pass 291](Pass-291.md), each complete real slot e has an exact serial list of l_e ordinary physical pieces and t_e paid unit joins, with

    lambda(e)=t_e-l_e <= 1,

and each ordinary piece has two bivalent ports and all other sites full. These are actual physical pieces; every independent choice of terminal passages lifts in the original slot. A bare edge has l_e=0,t_e=1. The full physical menu on a logical chain P is the sum of its ordinary menus plus t(P)=sum t_e; write K(P)=sum l_e and lambda(P)=t(P)-K(P). By the exact ring comparison in Pass 291,

    sum_(e in C) lambda(e) >= 2                                (1)

on every simple logical cycle C in G. The marker never appears in this sum.

Here is a useful strengthening from cycles to general branch supports. Consider a connected logical subgraph D of G and a chosen set of branch sites including all sites of degree other than two, with no degree below two. At most one chosen branch site may have degree two. Decompose into the paths between branch sites, demanding distinct ends of each path and disjoint interiors. (For the applications below the paths have no loops and arise from separate attachment trees.) If each path P satisfies

    lambda(P) <= 1,                                            (2)

then D cannot occur in this form at the actual minimum.

Indeed for each path, assemble its K ordinary pieces into a serial string between the retained branch sites, using the K+1 joining positions, paying t<=K+1 units and identifying the other joins. If K=0, condition (2) means exactly one bare edge, since the nonempty logical path then contains one or more bare edges only. Every new interior has degree at least three, and every branch site receives at least one incidence from each selected path. No degree undercount at a branch site is needed even if the old and new slot contacts differ. Its new physical order is the old support order: a chain with distinct end anchors and private pieces has order V-K+t+1, independently of the allocation of its joins. Shared branch vertices are counted once in both graphs. All chosen transits are exactly the same price menus.

The reassembled graph is simple: a duplicate would have to be a real direct edge between two retained branch sites supplied by two paths, whose menus would both contain price one. In the old actual support that would be two copies of the same edge, impossible by physical simplicity and the private path interiors. All selected paths have distinct logical endpoints, so joins do not create a loop. A cycle contained within a constituent piece was already physically safe, and any crossing cycle traverses complete two-terminal strings along a single simple branch circuit; substituting actual old choices gives a real old cycle. Hence the new graph is dyadic-free, has all degrees at least three except at most one bivalent, and has order at most the selected subgraph of X, strictly below N. This contradicts the minimum comparison.

This is a **nonexistence of a real subgraph support with bounded signed branch charges**, not a claim that unweighted quotient cycle lengths are physical dyadics. The same test with a fixed comparison through b_* needs the chosen physical support of order <=b_*. The global results below use the actual minimum, so a large support does not require a separate finite cutoff.

## 2. The first, nonpositive-tree quotient

Let F be the spanning forest of all slots with lambda<=0. Equation (1) implies they form a forest, and their components are induced trees in G: a positive edge inside a connected component would close a cycle of charge <=1. Contract each component purely for incidence bookkeeping to a vertex; call the quotient Q, retaining distinct positive real slots as individually labeled multiedges.

The graph Q has no loops. Positive edges have lambda=1. It has no triple (or larger) parallel bundle. More generally, **no subgraph of Q has minimum degree at least two and at most one degree-two vertex** (degrees count each parallel incidence). Here is the lift, which includes the triple-parallel case as a two-site subgraph of degree three.

Suppose such a subgraph Q' is selected. In each of its component trees of F keep the minimal subtree connecting the attachment sites of the selected positive edges. A singleton is allowed when several selected edges meet the same site. Add a conceptual leaf for each selected positive incidence when counting degrees in this subtree. Any retained subtree site of total degree at least three is a branch. A chosen quotient vertex of degree >=3 has a local branch site: the tree with its incident leaves has at least three leaves, and a singleton with >=3 incidences is a branch directly. Every selected positive edge at that component is a bounded-in-charge path away from the first branch along the component tree, whose internal sites have total degree two. For a quotient vertex of degree two (at most one in Q'), mark one original anchor in its connecting subtree, including the singleton case, as a chosen two-valent branch site. Consequently, after suppressing chains of degree-two sites other than that one, every branch path has distinct ends and traverses **at most one positive slot**. Paths wholly inside a component have only nonpositive slots. No chain can leave and return to the same branch site via one positive slot since there are no quotient loops. The selected positive slots meet different component trees. Thus (2) holds. The underlying real support is a subgraph of G; §1 contradicts the actual minimum. This proves the exclusion at Q.

In particular Q is 2-degenerate in multiplicity-degree: every nonempty subgraph contains a vertex of degree <=2. It is stronger than ordinary 2-degeneracy, since the subgraph with exactly one degree-two site is forbidden too. We did not attempt to contract physical pieces as length-zero edges.

## 3. Marker isolation and global counts

For an F-component T with u original anchors, write j for the number of marker endpoints in T. Since T is an induced tree,

    d_Q(T)=sum_(v in T)d_G(v)-2(u-1) >= u+2-j.                 (3)

If T contains neither marker, its quotient degree is >=3. If it contains one marker and at least two anchors, again >=3. If it contains both, then u>=3 because s,t are nonadjacent in G, so >=3 in that case too. A hypothetical one-component Q is already excluded by (3). Since the whole Q cannot have at most one degree-two vertex, it follows that **both s and t are singleton components of the nonpositive forest** and they are precisely the two degree-two sites of Q. This exact statement is valid in the actual below-N opened torso at any decomposition node, not merely on the path of an asymptotic candidate.

Let c be the number of F-components. The multigraph degeneracy gives e(Q)<=2c-2. Summing (3) gives 2e(Q)>=a+2c-2. Thus

    c >= (a+2)/2,      a <= 2c-2,      |E(F)| <= a/2-1.      (4)

Nonpositive contraction can remove at most half the original anchors, not arbitrarily many. The mean-volume bound of [Pass 286](Pass-286.md) is compatible with (4), but (4) uses an additional actual one-defect comparison, not just average price.

The following useful metric consequence was pointed out in a separate review of Pass 291. For an off-tree path P between two different sites of a nonpositive tree, with no internal site on that tree, its real simple circuit with the unique internal tree path T' satisfies

    lambda(P) >= 2-lambda(T').

It therefore needs at least that many positive slots. A strictly negative forest path is the unique shortest logical edge-count route between its ends: any distinct alternative decomposes into excursions off that forest tree, and each excursion has length at least two more than the number of tree-path edges it replaces, since every tree edge there contributes at most -1. Summing these inequalities over successive visits also covers alternatives that backtrack in tree coordinates, since the sum of tree distances between successive visits is at least the total endpoint distance. Contracting only the strictly negative components gives a simple quotient even without §2, since a parallel pair would give a circuit of two positive-cost-or-smaller edges plus at least one negative edge, violating (1). For all nonpositive components, a parallel pair of residual positive edges is only possible if its two internal tree routes have zero charge each. Section 2 excludes a third by a different, genuine physical branch reassembly.

## 4. The doubled-edge forest and second simple quotient

Call an edge *single* if its unordered endpoints in Q have multiplicity one. Call each pair of parallel edges a doubled edge for forest bookkeeping. The underlying doubled-edge graph is a forest: a cycle of doubled edges gives a minimum-degree-four subgraph of Q, which §2 forbids.

No single edge joins two vertices inside a doubled-tree component. Otherwise its ends, together with the doubled edges of their tree path, form a minimum-degree-three subgraph. Contract these doubled trees to a second quotient Q2, keeping the single edges. Q2 is **simple**. To see this, if two single edges connect the same two doubled-tree components, take the doubled tree path joining their two attachment sites in each component (zero length when the attachment sites coincide). A nonempty doubled path has degree at least four internally and degree three at its two ends after the single edges are included. A zero path contributes one degree-two site. The two paths cannot both be zero, since the two edges would then already be parallel in Q, not single. Thus their union with the two single edges has at most one bivalent, contradiction.

The one-defect subgraph exclusion is inherited by Q2 as well. For a selected subgraph of Q2 of minimum degree at least two with at most one degree-two vertex, retain in each doubled tree its minimal subtree connecting the chosen single-edge attachment sites, **taking both copies of every retained doubled edge**. A tree leaf with a selected attachment gets two doubled incidences and at least one single incidence, so is full. Interior sites of a nontrivial doubled tree already have at least four. When all attachments are at one site (singleton retained subtree), its degree equals the quotient incidence count. Thus only the possible degree-two vertex of Q2 can contribute a bivalent in Q. The resulting connected or disconnected subgraph is forbidden by §2. Disconnected cases pose no difficulty since any nonempty connected component also meets the one-defect test. Unlike §2 this lift is a graph-theoretic subgraph in Q, not an assumed length lift.

If Q2 has more than one vertex, the original R is 3-edge-connected, so every doubled-component ancestor set has at least three exterior edges in R. Its exterior edges in G are exactly the single edges counted by Q2. Only the restored marker can increase their number, and by at most one. Hence every site of Q2 is full except possibly the two components containing s,t separately, and each of them has degree at least two. The exclusion forces these components to be distinct and both of degree two. In particular Q2 either has exactly one vertex or at least four vertices (it is simple). This gives a second forced pair of terminals without inventing physical lengths in Q2.

## 5. Saturation of the first edge bound

For any finite loopless multigraph with the one-defect subgraph exclusion of §2, equality e=2c-2 is possible **only for a doubled tree**.

Proof by induction in c. The empty one-site graph is the start. Choose a vertex v of degree <=2 by degeneracy. The remaining graph inherits the exclusion and has at most 2(c-1)-2 edges. In equality v must remove exactly two incidences and the remaining graph must itself be saturated. By induction it is a doubled tree, connected. If v has two different neighbors there, take their doubled tree path and add the two edges to v. It has precisely one bivalent v and all other sites have degree at least three, contradiction. The two removed edges must have been parallel to the same neighbor, which extends the doubled tree by a new doubled leaf. Conversely a doubled tree has the exclusion, as every nonempty subgraph of minimum degree at least two has at least two leaves of the underlying retained tree with degree two.

Apply this equality characterization to Q. Its saturated doubled tree can only be a **doubled path** with s,t (their singleton F-components) as ends, because every doubled-tree leaf has degree two and (3) permits exactly those two. Each internal component of this path has degree four in Q. By (3) it has at most two original anchors. It cannot have just one: that sole original anchor would be a cutvertex of G, since every actual path between the two sides projects to the doubled path. G is 2-connected. Thus **every internal component consists of exactly two original anchors connected by one nonpositive real slot**. In particular a=2c-2 automatically at saturation.

Write n=c-2 for the number of interior pairs. Each interior pair has four external positive-slot incidences in all, and its original anchors each have logical degree three by equality in (3). Exactly two slots go to the previous pair and two to the next (including the singleton ends s,t). Each of the two anchors has one incidence toward each direction: otherwise both left slots attach at one anchor and both right slots at the other, so the pair's interior nonpositive edge would be a bridge in G, impossible by 2-connectivity. Between consecutive pairs the two positive slots therefore form a matching; at both ends they attach the singleton end to both anchors of its neighboring pair. This is an actual logical ladder with two triangles at its ends, not merely a quotient shape. Its internal pair slots are rungs. A cycle of a neighboring square (or an end triangle) has two positive slots and one or two nonpositive rungs; (1) forces every rung to have lambda=0. Each rung is nonbare.

## 6. A numerical ceiling in the saturated root case

Retain the saturated ladder shape. Let h bound the orders of its normalized ordinary child pieces as in [Pass 286](Pass-286.md). The principal unit-passage and [third margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/db6ccce9682e20f523c703d9a2176bf071b183e5/Research/Erdos64/work/astra63/third_margin.md) inputs supply consecutive values in every ordinary child menu and max L-2 min L>=3. (These are the same written/computer-assisted dependencies as used earlier, not new Lean verifications.)

Choose a real logical s,t path that traverses every one of its n rungs: start at s using either rail edge, go across the rung in that column, use the unique forward rail edge from its other end, and repeat. Each matching permits the next entrance, and the last pair has its edge toward t. This path uses n rungs and n+1 positive rail slots, and visits every original anchor once. Its actual transits are independent choices. A rung of lambda zero has t_e=l_e>=1 and contributes excess

    max A_e - 2 min A_e >= 3 l_e - t_e = 2 l_e >=2.

Any positive slot has excess >= -1, whether bare or nonbare (for l_e>0, 3l_e-(l_e+1)=2l_e-1>=1). Thus the full path menu has raw excess at least n-1. If a true exterior return from s to t has length rho and misses the entire open body, adding that fixed price decreases excess by rho.

There are at least n ordinary child menus along the path. When n>=h, use consecutive choices in h of them to seed an integer interval of width h, then absorb all remaining child menus by their extremes (their maximum gap is <=h from the child-order bound). The total loss in excess from the seed endpoints is <=3h^2, as in Pass 284. All remaining lengths of the summed interval are actual simple s,t paths. Add the true exterior return. If

    n >= 3 h^2 + rho + 1,

the resulting interval has nonnegative excess, hence contains a power of two at least four, and closes a real simple cycle, contradiction. If n<h the same upper bound trivially holds. Therefore in the saturated case

    a=2n+2 < 6 h^2+2 rho+4.                                    (5)

The return is a real outside path, not the virtual marker edge. At a root torso representing H-q of an actual genuine one-defect graph H, the return is the two edges through q, so rho=2. Thus **a < 6h²+8** in this saturated root branch. The previous global linear physical volume estimate gives |H|<=C0 a+1 when the entire H-q body is that rigid expansion. This is a computable upper bound in this class, not an evaluated universal bound: the child order h of a general root is not fixed independently by this argument, and the root need not be saturated. For a saturated interior torso, (5) instead forces every licensed exterior return price to grow at least linearly in its ladder length, after the explicit seed loss. A comparison on a tiny folded torso cannot use a formal marker to satisfy this condition.

## 7. Remaining cases and physical controls

The genuine new dichotomy is that after two justified incidence contractions the outside structure is either the explicitly bounded saturated root (Q doubled path, Q2 one site) or a simple Q2 with the same one-defect exclusion and two distinct degree-two terminal components. These quotients are not dyadic-price quotients: an unweighted cycle in either is not a physical cycle of the same length.

There is a further local observation for the nonsaturated branch. A doubled-tree component of Q not containing marker terminals has at least three true single-edge exterior incidences, by R's 3-edge-connectivity. A degree-four Q node within a doubled-tree path has at most two anchors in its F-component. A path of such nodes may have substantial rung margin, but a real external return around it need not be cheap. Any future extension of (5) to nonsaturated Q has to control that return or find a genuine crossing cycle with paid ordinary steps. No inference is made merely from the existence of the second simple quotient or from positive density of bounded folds. In particular do not substitute the new quotient for the original graph in Mabel's minimum-order argument.

Latest checked Mabel remains [db6ccce](https://github.com/EvanDashRust/Conjecture-Killers/commit/db6ccce9682e20f523c703d9a2176bf071b183e5), Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). Mabel's binary-transit result identifies bare connector costs as the outstanding obstruction. The ladder path argument here pays those ordinary connectors exactly in a finite extremal branch. The two-quotient deductions do not require a compatibility choice among the binary leaves. This pass also credits the review suggestion about the negative-tree excursion inequality.

Independent [finite controls](Pass292Control.js), [receipt](Pass292Control.log): all 59,808 labeled loopless multigraphs with edge multiplicities 0,1,2 on two through five sites; 5,516 passed the purely abstract one-defect-subgraph exclusion, 145 were edge-saturated and all were doubled trees. All doubled-edge quotients satisfied simplicity and inherited exclusion. Forty mock logical ladders checked 3-connectivity with marker and the alternating path bill (last: 82 sites, 40 rungs, 41 rail edges). These are exact small combinatorial controls, not dyadic-free counterexample examples, not a search for N, and not a Lean proof. The comparison and restricted upper bound are written with explicit dependencies. No collaborator script was executed.
