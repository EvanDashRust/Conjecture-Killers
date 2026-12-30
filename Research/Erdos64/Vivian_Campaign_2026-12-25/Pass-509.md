# Pass 509 — Core order from actual boundary peeling, and the sharp intrinsic band cutoff

30 December 2026 UTC. Follow [Pass 508](Pass-508.md). There are two distinct advances. First, the intrinsic weighted local-band size theorem extends to cap ten for **arbitrary** phases. It is sharp: at cap eleven arbitrarily large homogeneous opposite-phase bands exist, even passing all actual simple root-cycle and terminal-coverage tests in the single-band sixth price range. Second, using the genuine full private restorations and the one-defect minimum, we bypass that abstract obstruction: a boundary-peeling comparison gives an explicit size ceiling for **every** finite normalized cross cap, not just small caps. In fact the same comparison applied to the original physical core gives an explicit bound in terms of its true maximum through length without any modulus hypothesis or restoration-order bound. These are conditional-on-price ceilings, not an unrestricted bound on the minimum N.

## 1. Intrinsic cap ten by three-arm types

Use the purely weighted setting of Pass 508, with simple 3-connected local cap of J, two terminal feet on each side, genuine positive integer representative link weights in units h (h a power of two >=2), and cross paths of normalized price at most C. Here take C<=10, and do not assume homogeneous foot phases. The whole cap has weighted simple path maximum at most L=5(C+2), by the weighted application of Locke's covering theorem in Pass 508 §1. Only actual interior cycles are declared forbidden powers; the synthetic cap leads are used only in the metric upper bound and as connectivity markers.

In the DFS forest off the real feet, use boundary label set B of size b<=L+5 for any collection of child subtrees. As before, every child has at least three outside neighbors by 3-connectivity. Charge children containing a power-length internal passage between two distinct boundary labels to one such pair and price; there are at most floor(log2 L)*choose(b,2) distinct charges, since two identical charges give a genuine dyadic cycle between disjoint components.

Call the other components power-free, as in Pass 508. For each such child choose any fixed triple of its boundary labels. In its connected interior, choose one neighbor of each label and a finite minimal tree joining the three labels via these three incidences. In particular the labels are distinct degree-one ends of that tree; even if two or all three chosen incidences hit the same interior vertex, the tree has an interior branching vertex and three positive-weight arms. Record their **actual representative integer arm lengths** in fixed label order. They are each at most L. Every sum of two arms is a power-free connector, since every simple interior passage is power-free by the choice of child. These are actual tree paths, not formal port distances.

**Three-arm arithmetic.** Sort the arm lengths alpha<=beta<=gamma. Then alpha+beta, alpha+gamma, beta+gamma are all nonpowers, and

    (alpha+gamma)+(beta+gamma) >= 11.

Indeed alpha+beta>=3. If gamma>=4 the assertion is immediate. If gamma<=3 and the sum were <=10, then gamma cannot be 1 or 2 (the smaller two arms would have to be 1,2, and repetition of 2 gives power four). For gamma=3 the sum bound forces alpha+beta<=4, hence it must be three; alpha=1,beta=2 gives alpha+gamma=4, forbidden. Equivalently at gamma<=3 the only sorted nonpower-sum triples are (2,3,3),(3,3,3).

Assign the power-free child its chosen label triple and its ordered arm lengths. Suppose b+2 children share the same assignment. Pick the two outer labels with the smallest pair sum, and let r be the remaining one. Delete r from the capped simple 3-connected graph. It is now 2-connected, so there are two vertex-disjoint links from a,b to those two selected labels, with the two terminals occupied, allowing trivial links when passing to the feet. Trim their terminal edges to obtain disjoint accesses from an X and a Y foot. They avoid r, as required.

Each of these paths can visit at most b distinct children in aggregate: every excursion into a child interior has two distinct ports in B, the endpoints of both links are outside the child, and the paths together visit each boundary label at most once. Thus at least two of the identically charged children are entirely untouched. Use the connector from the first selected label to r in one and the connector from r to the other selected label in the second. Their prices are exactly the two largest pair sums because the three recorded arm prices agree. This is a simple private X-to-Y path after attaching the disjoint accesses; its price is at least eleven, contrary to cap ten.

Consequently an explicit branching bound at C<=10 is

    k=floor(log2 L), D(b)=k choose(b,2)+(b+1)L^3 choose(b,3),
    |J| <= 4+D(L+5)^(L+2).

As before actual nonfoot order is bounded by the sum of levels of the DFS forest. We do not need to assume equal physical sizes among the children: matching three short arm prices is sufficient. This is an intrinsic local theorem, not contingent on size or even existence of genuine full restorations. It extends cap eight/arbitrary phases and cap nine/homogeneous opposite phases in Pass 508.

At cap eleven the arithmetic itself identifies the frontier. If the two largest sums total eleven, the only possibilities are sorted arms (1,2,4) and (2,3,3): either gamma=4, alpha+beta=3, or gamma=3, alpha+beta=5. With three matching copies of the latter, using one pair passage per copy around the shared triple gives genuine cycle price 2*(2+3+3)=16, impossible. Thus for an arbitrarily repeated power-free type at cap eleven, only **(1,2,4)** can remain. The same repeated-type argument at cap twelve allows also (3,3,3), with (2,3,3) still excluded. This conclusion is necessary for large repeated types, not a claim all other configurations with a small finite number of children are impossible.

## 2. Sharpness, including the real terminal cycle tests at the sixth price range

We give a stronger countercontrol than the shared-foot example noted after Pass 508. Let three distinguished labels u,v,w have phases 0,1,0. Add t>=3 distinct clone sites z_i of phase zero, each joined to u,v,w by normalized representative weights 2,1,4 respectively. Add one extra site y of phase one, joined to u by weight three and to w by weight one. The real feet are

    X={u,w},    Y={v,y}.

All edges obey the two-phase law. The capped simple skeleton has a joined to u,w, b joined to v,y and marker ab. It is 3-connected: the K_{3,t} base stays connected after any two deletions. The three extra vertices a,b,y form the additional path a-b-y; a and y each have two distinct base contacts u,w, and b has v. If u,w are both deleted, the extra path survives and reaches v. If v and another base site are deleted, a and y still have a base contact. If one base and one gadget site are deleted, any surviving a or y has a contact, and if b loses v it still has at least one gadget neighbor. If two gadget sites are deleted, the surviving one has a base contact. This exhausts removal of at most two vertices.

There is **no** extra proper three-edge cut containing marker ab. A nontrivial split of the 3-edge-connected K_{3,t} base would already cost at least three nonmarker crossings, so all base sites must be in one shore. If the base is on the a shore, then putting y there leaves b a singleton (improper); putting y on the b shore gives at least the three nonmarker crossings b-v,y-u,y-w. If the base is on the b shore, placing y there leaves a a singleton; placing y on the a shore gives at least the two a-base and two y-base crossings. Hence this is one actual abstract band by the cut definition.

Every simple path with ends among real feet and every simple cycle in the interior can use at most three clone sites. Each clone visit uses two distinct labels from {u,v,w}, and no label may repeat. The same is true of a simple cycle using real terminal leads, or a real terminal path. Thus the finite support enumeration with **three** identical clones certifies the weighted tests for every t>=3, by relabeling clones. The normalized interior cycle lengths are exactly

    6,10,12,14.

The normalized cross-path menus, in the order (u,v),(u,y),(w,v),(w,y), are

    {3,9,11}, {3,7,9}, {5,7,9}, {1,9,11}.

All cross caps eleven are met, no genuine interior weight is dyadic, and the abstract logical order is unbounded. This is a counterexample to extending the **intrinsic** cap-ten theorem, even with homogeneous opposite phases.

More strongly take the genuine no-arm single-band parameters g=4 or 8, h=g/2, and A=B=h/2. Each original terminal's two literal equal lead paths then cost h/2. Use units h/2 (each normalized link doubles, lead price one), omit the marker from actual cycle and path tests. Direct enumeration of the same three-clone skeleton gives all complete a-b prices

    4,8,12,16,20,24

in these units, i.e. all g,2g,3g,4g,5g,6g physically. The true maximum is P=6g. Both real terminal incidences at each pole have actual dyadic through choices: choose u-v through one clone, normalized three, yielding 2g; and w-y by the direct link, normalized one, yielding g. All actual simple cycle prices including one or both terminal leads, in the h/2 units, are

    10,12,14,18,20,22,24,28,30.

None is a power, and multiplying by h/2 (a power of two) preserves this. The abstract family therefore meets the genuine root-level phase, price, simple-cycle and all-outer-incidence coverage necessary conditions at P=6g, for arbitrary logical order. This is not a claim of a physical dyadic-free one-defect graph or an actual no-proper-arm slot: the private interior/restoration constraints have not been verified and are in fact incompatible with a third *fully restored* clone as shown next. It explains precisely why a census relying on those intrinsic weighted root conditions alone cannot be extended one more price range.

## 3. Actual restored comparison defeats arbitrary repetition, at any normalized cap

Return to the real one-apex comparison U+ of order strictly below the original one-defect minimum N in Passes 494–509. The actual slot W has two real poles; its original internal bivalent sites have licensed full private restorations to v (outside W), disjoint off v and the attached site. Every other original interior vertex has its required full degree. Work in an opened actual rigid atom of a congruent piece as before, with any common modulus g>2. Put h=g/gcd(g,2)>=2 (not necessarily a power of two here); every internal band link has true prices positive multiples of h by the integer-modulus interior-link theorem. All are nonbare and have at least one original internal bivalent/restoration, by the nonbare and fixed-two-spare step used in Pass 494. Its actual internal band J has two end feet on each shore, and outside the union of those feet every band anchor has its full at-least-three skeleton incidences inside J.

Take **any** set S of logical vertices of J including all its feet. For each connected component K of J-S let B(K) be the actual outside-neighbor set (labels in S), which is nonempty by connectedness. Select any nonempty subcollection of these components, keeping their genuine core expansions on every incident logical link including links to the boundary labels, omitting edges whose two labels are outside all selected components. Restore every internal original bivalent site of each included link with its licensed private full group to the common real apex v. Distinct components have disjoint actual physical interiors, because they are distinct connected components in the true logical band and link expansions are private. Every off-boundary skeleton vertex retained has full original incidences: because the feet are in S, these vertices have no original links missing outside J, and we keep all links from their component. Each such anchor has original degree at least three. Expanded link interior vertices are full after restoration.

If every retained boundary label belongs to at least three **different selected components'** neighbor sets, it has at least three distinct original physical incidences to those expansions. These are counted as distinct because their incident root links are distinct and their original child interiors private. All included nonboundary anchors and internal vertices have full degree. The actual selected apex v has degree at least three: any selected component has at least three incident real links in this full 3-connected topology (if just one vertex, its three distinct links; otherwise its full degree vertices supply at least three links). Each such internal band link has its own original internal bivalent restoration to v, so there are at least three distinct genuine incidences to the apex. Hence the whole retained graph is a nonempty physical full-degree graph, contained in U+, below N, and would be a forbidden smaller one-defect witness. No artificial marker, quotient edges, new adjacencies, or arithmetic cycle inference occurs.

It follows that in EVERY nonempty subcollection some used boundary label belongs to at most two selected components. Peel that label and remove all (at most two) of its remaining components. Repeatedly apply the same comparison to the residual subcollection. Once a label has been used it has no remaining incident component, so it is never charged twice. We conclude

    #components(J-S) <= 2 |S|.

This is the actual lifted version of the boundary peeling in [Mabel's effective order bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness): the logical anchors alone may not be a physical graph of full degree, so the full link stars and their original private restorations must be retained. It immediately defeats any three of the sharp abstract clones in §2 if their legs are actual exact restored links: their shared boundary u,v,w gets three actual incidences at each label, and every retained clone and actual interior is full. Thus no trio in that family can satisfy the real comparison hypotheses, regardless of prices in its private restoration groups.

Similarly J is 2-degenerate: a subgraph of J of minimum logical degree three expands by its chosen edges and all their full restorations, producing a genuine forbidden smaller full graph. The apex obtains at least three distinct incidences from distinct nonbare links. Therefore each J has at most 2|J| real internal logical edges (loose form).

Now assume any bounded normalized cross-path cap C in J, with no restriction C<=10 and no pure-power modulus necessary. The same positive weighted metric argument with Locke's path covering yields maximum logical simple path length L<=5(C+2), using only the simple cap and true positive internal weights after division by h. Start S with all feet, at most four vertices, and run a depth-first forest off S. At each successive level include its vertices in S. The connected components still outside the previously included levels are exactly the remaining DFS subtrees, because non-tree DFS edges only join ancestor/descendant; each contributes exactly one root to the next level. The boundary-peeling inequality bounds their count by 2|S|, so each complete level increases the touched size by a factor at most three. The depth is at most L+1; thus

    |J| <= B(C) := 4 * 3^(5(C+2)+1).

This is effective for **every finite normalized cap** in the actual fully restored comparison. For C=8 it is the integer 8614775852302231065242988, considerably smaller than the earlier intrinsic estimate; for C=10 it is 508693899302594442171533198412. These are theoretical bounds, far from practical exhaustive search.

One can retain the arbitrary-modulus actual congruent piece W and put P equal to the true maximum through price. Every descendant shares the same modulus by substitution and has price maximum at most P. Every R band has normalized cross cap <=C=floor(P/h), by extending its actual cross paths to a full route. Distinct-foot turns in each band give at least h per band, hence at most C bands. Each has <=B(C) sites and <=2B(C) internal links by the actual degeneracy comparison. With the two end lead pairs (real physical pole degree <=2 from the original restored comparison) and two links per seam, an R atom has at most 2C(B(C)+1)+2 real child links. As in Pass 508, S nodes have at most P child links, P nodes are binary, every S/R descent decreases the through maximum by at least one, and adjacent P nodes are merged. Thus if C>=1,

    Q=max(2,P,2C(B(C)+1)+2),
    |V(W)| <= 1+Q^(2P+1).

If C=0 no rigid atom is possible because an internal band link would already cost h>P; the same binary-series bound holds with Q=max(2,P). This bound has **no normalized-cap or pure-power limitation**, and no restoration-size input. We count the supplied true physical core only. The next section gives an independent physical-core bound requiring no modulus or R decomposition.

## 4. Direct physical core-order ceiling in terms of true maximum path price

Now dispense entirely with congruence or rigid-band assumptions. Let W be a finite complete connected two-terminal return core with real poles x,y, becoming 2-connected on adjoining the pole marker (allow a single edge). All interior vertices have either physical core degree at least three or original bivalent degree two with a licensed full private restoration to the common apex v, disjoint off the attachment site and v, included in some real comparison below N. Each restored side has all interior degrees full; the actual ambient comparison is dyadic-free. No endpoint restoration is needed. Let Z be any set of exceptional physical interior sites (if any) at which a full interior star or private restoration cannot be retained; these will be marked as boundary instead. Write d=|Z| and P for the true maximum simple x-y path length in the core.

For any S⊂V(W) containing x,y and Z, take the actual connected components of W-S. For any nonempty selected collection, retain every true core edge inside these components or from them to real labels in S, no other edges. Retain the full selected private restorations at its original interior bivalents as needed. If every used S label occurs as a neighbor of at least three distinct selected components, all such label degrees are at least three. All retained off-S core sites have full stars in W, and full degree after the needed restorations. All interior restoration vertices have full degree by hypothesis. Consider the only additional site v:

* If there are no selected restorations, omit v. All degrees are full.
* If v has at least two real incidences in the selected supports, it is at worst the sole bivalent.
* If v has exactly one retained incidence, prune the vertex v and its sole true incident edge. Its former neighbor was full, so now has degree at least two; at most that one bivalent is left. If that incidence was a direct edge to the restored original bivalent attachment, the attachment had degree three before pruning and now has degree two. No other star is lost.

In all cases we obtain a nonempty actual graph of order below N with minimum degree two and at most one bivalent, a contradiction. The comparison uses a true subgraph of the original U+ (and possibly vertex deletion), not a graph whose root prices have been reassigned. There is no need for the selected region to be connected; a nonempty component would already qualify.

Thus, exactly as above, peeling a used boundary vertex adjacent to at most two remaining components gives the general physical statement

    #components(W-S) <= 2 |S|.

This transfers Mabel's actual ordinary-body boundary count to **an arbitrary core with genuine private degree restorations**, including ones whose orders are wholly uncontrolled. In particular we do not invoke the bounded-radius theorem, a bounded-degree estimate or a modulus at this step.

The marker-completed core has circumference at most 2P, by the disjoint terminal-link argument (a cycle containing the marker has length at most P+1<=2P). If a direct real pole edge is already present, use its simple underlying cap for the metric only; the marker is not added to a forbidden-cycle comparison. The [elementary vine bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/vine_triples.md#a-vine-and-the-path-intervals-it-omits) bounds every simple physical path by 4P^2; single-edge and path cores are included (directly or by their cap). Run a DFS forest after deleting x,y,Z. At every complete level include it in S. Its number of roots is at most 2|S| by the just-proved inequality, so each level multiplies order by at most three. The DFS height is at most 4P^2+1. We obtain

    |V(W)| <= (d+2) * 3^(4P^2+1).

This is an effective physical-core ceiling in terms of P and the true number of boundary exceptions. It holds without congruence, exactness, any bounded ratio or restoration-order cap, and counts the original expanded physical vertices, not just the rigid skeleton. It does **not** count the private restoration interiors. When the actual dyadic-free core is itself a body with its two terminals deficient and no needed additional restoration, this is the same elementary form as Mabel's price-to-order bound. What is new is the transfer to a potentially very large restored core without bounding the orders of the degree restoration pieces or assuming the bare core itself has all nonterminal degrees full. The logarithmic/linear physical-price results and an absolute bound on P would be relevant to this conclusion, but P remains a free parameter at the unrestricted minimum.

## 5. Implications and limitations

* Cap ten is now the largest possible general **intrinsic** finite logical-band cap: cap eleven already has arbitrarily large simple actual-weight skeletons, even satisfying all real terminal cycle tests at P=6g for g=4 or8. This is a countercontrol to doing only a weighted-root census, not a physical counterexample to Erdős #64.
* The extra hypotheses available in the real minimum comparison defeat that entire unbounded family and give explicit logical caps for every fixed normalized cross bound. They do **not** impose a global bound on the ratio P/h. They also do not depend on the degree bound or the restoration orders.
* Direct physical peeling transfers the price-to-order implication to the genuinely restored core for arbitrary P, counting actual original sites and allowing explicitly marked defects. A cap on true prices must still be proved; even with one, arbitrary restoration volume requires its own price/degree argument if those vertices are to be counted.

The [standalone controls](Pass-509-controls.js) independently replay the power-free arm arithmetic, exact triple-family cycle/route support and connectivity checks (including all proper marker cuts), boundary-family peeling arithmetic, and explicit constants. For the unbounded weighted graph, the all-t reduction to at most three clones is a finite support argument, not merely the largest t tested. The written physical transfers invoke actual one-defect minimality and earlier private support geometry; no new Lean verification or unrestricted ceiling is claimed.
