# Pass 307 — Cofinal exact pieces, one end, and a positive decoration-damage budget

27 December 2026 UTC. **Written structural consequences of the new tagged infinite-block theorem.** Independent finite exact-network controls are included. This pass addresses the missing completion of incidences at large exact pieces; it does not claim that those incidences are already supplied or that an unrestricted finite ceiling follows.

The input is the new [infinite variable block theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/598044b0dc348bdcd8f97784008b88517318dcf1/Research/Erdos64/work/astra63/infinite_variable.md): on the tagged component event in the reached law, every infinite 2-connected block B is bare, locally finite, dyadic-free, and every finite 2-connected subgraph of B has some exact terminal pair (all its simple passages have the same length). Here **exact** refers to ordinary physical edge lengths. We use the [exact series/parallel decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/598044b0dc348bdcd8f97784008b88517318dcf1/Research/Erdos64/work/astra63/exact_line.md#parallel-parts-and-the-unused-branch), not an arbitrary tree decomposition. The remaining Mabel result about assigning external decorations to an infinite block is not a premise of the following deterministic section.

## 1. Enclose an arbitrary finite two-connected subgraph, not just a cycle

A **B-full exact piece** H means a finite 2-connected exact two-terminal subgraph with poles p,q, retaining all B-incidences at its internal sites (the poles may have outside neighbors). Each internal vertex lies on an actual p-q path of common length l. The parallel decomposition has at least two nonempty alternatives; a direct terminal edge is impossible.

**Cofinal closure lemma.** If B has the input properties above, every finite connected vertex/edge list can be enclosed in a B-full exact piece. Moreover any prescribed finite list of vertices can be required to lie in its **open interior**, not at the two poles.

Here are the details of the stronger enclosure. First any finite list lies in a finite 2-connected subgraph of B (successively adjoin finite fans, as in infinite_variable.md). For each prescribed vertex x choose a finite 2-connected subgraph containing x and every B-neighbor of x. In any 2-connected enlargement, an exact partner t of x must be in that original subgraph: otherwise the subgraph minus x connects all neighbors of x while avoiding t, contradicting the distinct branches of the parallel decomposition at x,t. Each t from the resulting finite candidate list has two simple x-t paths in B of different lengths, since there are vertices arbitrarily far from x and any one of them is on a simple x-t path by a two-fan. Enclose these paths and the previous subgraphs together. Thus x cannot be a pole of an exact terminal pair of any further 2-connected enlargement. Do this for the whole prescribed list.

Let F be the resulting finite 2-connected graph containing the list. Exhaust B by increasing finite 2-connected graphs L_n containing F. Each L_n has an exact pair and its rooted series/parallel decomposition. Take a smallest parallel constituent P_n **containing all of F**. Such a constituent exists at the root. A 2-connected F cannot span different blocks of a serial branch, so if F is contained in a single parallel alternative we can descend into a 2-connected constituent of that alternative. At the stopping constituent F spans at least two alternatives. Then both its poles p_n,q_n lie in F: otherwise one pole disconnects the portions of F in different alternatives. Moreover there are two p_n-q_n paths in F in different alternatives, because a component of F minus these two poles meeting one alternative must attach to both if another alternative is used (2-connectivity of F). These paths form a cycle of F. So that constituent's common through length l_n is half a cycle length in F, at most |V(F)|/2.

Pass to an infinite subsequence with the same poles p,q in F and same length l. Let H retain p,q, all components of B minus {p,q} meeting F minus {p,q}, and all edges of these components to each other and to p,q. Omit a possible edge pq. Every site y in a retained component is connected to some internal F-site by a finite path missing p,q. In sufficiently large members of the subsequence that path is in L_n and must stay in P_n, since its internal L_n stars are full. Thus every such y has B-distance at most l from p, by its position on a through path of P_n. Local finiteness makes H finite. All its edges occur in one sufficiently large P_n, so every H passage has length l. H contains two actual p-q paths via its different components; each component attaches to both poles and every site of each lies on a pole-to-pole passage. This makes H 2-connected (removing an internal site retains reachability to at least one pole by 2-connectivity of B, while another branch connects the poles). Its internal B stars are all present by construction. F is retained, and the special list cannot include p or q because the varying paths at those vertices are already in F. This proves the lemma. Notice that the argument fixes poles in F rather than extracting a limit of possibly escaping exact pairs.

## 2. The block is one-ended and has a canonical laminar family

**One end.** Suppose a finite set separates B into at least two infinite components. Enlarge it to a finite connected vertex/edge set S; removing additional finitely many vertices cannot destroy all infinite components of either original infinite component (local finiteness). Choose H with S in its open interior by the lemma. Every infinite component of B-S touches S in B, then has a path within that component to outside finite H. Since H has full internal stars, the path exits H through a pole. Thus the two poles belong to different components of B-S (three such components would already be impossible). Every H passage between the poles must meet S. But S is connected in H and avoids both poles, hence lies in a single top parallel alternative. A different alternative supplies a passage avoiding S, a contradiction. Therefore B has exactly one end. No degree bound or stationarity was used.

**Canonical pieces.** For any distinct p,q, let U(p,q) denote the union of all finite components of B minus {p,q}. There are finitely many of these components, because each attaches at both poles by 2-connectivity and the poles have finite degree. If there are at least two finite components, their union together with p,q (including a possible edge pq) is a finite 2-connected graph F. Indeed deleting either pole leaves all components joined to the other; deleting an internal site leaves each remaining part attached to at least one pole by the same property in B, and a second component joins the poles. Internal vertices of F already have their full B stars.

Apply the cofinal closure to this F. Its enclosure's poles belong to F by the proof in Section 1. In any proper finite B-full piece in an infinite 2-connected B, both poles must have an exterior neighbor; otherwise the one remaining pole is an articulation between the interior and infinity. Since F already has full stars except at p,q, the enclosing poles must be p,q. An enclosing finite B-full piece with these poles can contain **only** finite components of B minus the poles. Hence it equals F. If edge pq were present, the enclosure could not have equal through lengths, as at least two other paths have length at least two. Thus pq is absent. We have proved that every such U(p,q) with its two poles is itself an induced B-full exact parallel piece. Call these the canonical pieces. All H from the cofinal closure can be enlarged to the corresponding canonical piece, with the same poles.

**Laminar interiors.** Take any two canonical pieces F_1,F_2. Enclose their union in a B-full exact H_0 whose poles avoid all their sites. In the series/parallel decomposition of H_0, take a minimal parallel constituent containing F_i. Its poles belong to F_i by Section 1. The constituent is proper (the poles of H_0 are outside F_i), and both poles have external neighbors in H_0 by 2-connectivity. Hence its poles are precisely those of F_i, since F_i has full B stars at all other sites. Its interior also has full B stars: the internal vertices of a proper descendant cannot include a pole of the root H_0 as an internal vertex. Consequently the constituent's interior is contained in U(p_i,q_i) and the constituent equals F_i. Parallel constituents of this one decomposition have nested or disjoint **open interiors**. In incomparable branches the only possible common vertices are serial joints or ancestor poles, which are not internal in either constituent. Ancestor poles are never internal to descendants. This proves the laminarity of the canonical interiors, independently of any decomposition choice.

It follows that for any finite vertex set there is a canonical interior containing it, and with order arbitrarily large (prescribe also arbitrarily many further sites). At each integer R define a canonical partition of B: each vertex belongs to its largest canonical interior of order at most R, or a singleton if none. The largest is unique by laminarity; equal interiors would have the same actual two outside neighbors and hence the same poles. Partitions are nested, finite, invariant under all graph automorphisms, and cofinal. At each vertex the parts eventually enclose arbitrary finite vertex sets. This is a concrete invariant exhaustion device rather than an arbitrary application of finite volume averaging to a non-invariant exhaustion.

## 3. Every exact piece has a majority of block-bivalent internal sites

Let H be any finite B-full exact piece, with interior U and cycle rank beta=|E(H)|-|V(H)|+1. Write k_i for the number of parallel alternatives at each parallel constituent i of its decomposition tree. Series ranks add, parallel rank contributes k_i-1, and bare edges have zero rank. Hence
\[
                           \beta=\sum_i (k_i-1).
\]
Call an alternative pure if its flattened serial chain contains only bare edges, with no descendant parallel part. If P is the number of parallel constituents, every nonpure alternative contains at least one distinct immediate descendant parallel part. Therefore the number of pure alternatives is at least \(\sum_i k_i-(P-1)=\beta+1\).

Every pure alternative has length at least three: length one conflicts with simplicity/equality and length two with square exclusion at its parent parallel piece. It supplies at least two internal B-bivalent vertices, distinct across all pure alternatives. These are not parent poles and never become poles of another factor. Full internal stars make them B-bivalent, not merely artificially bivalent after restricting the graph. If b is the number of B-bivalent vertices of U, then
\[
               b\ge2(\beta+1),\qquad
               \sum_{x\in U}(\deg_B(x)-2)
                         \le2\beta-2\le b-4.
\]
The first upper bound on excess uses the two poles' nonnegative deficits above two. As each nonbivalent internal site contributes at least one,
\[
                              \boxed{b\ge (|U|+4)/2.}
\]
This count holds at arbitrary block degrees and for arbitrary depth or parallel multiplicity.

It is important that this is **volume**, not a lower bound on the number of bivalents along each through path. An explicit adverse family is a depth-d onion: start with two length-three paths in parallel; recursively use two alternatives of the form bare edge, previous exact piece, bare edge. Common length is 3+2d (odd, not a power), all cycles are twice one of these lengths, the graph is subcubic, and any one chosen through path has only the bottom two internal bivalents. The graph still obeys the majority volume inequality. Thus a through-path-based argument cannot replace the following partition.

## 4. Counting damage to a valid partial completion

Here use the earlier [clean exact bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/598044b0dc348bdcd8f97784008b88517318dcf1/Research/Erdos64/work/astra63/exact_two_sites.md). At fixed true-slot data and the stated growing comparison regime, let H0>=3 be an integer bound on the through length of **any** exact two-terminal core whose internal bivalents have valid D/W/V decorations to the common folded apex. We do not assume that any particular internal bivalent of B has such a decoration.

Formulate a partial completion as follows. Mark some B-bivalent sites good, with actual chosen private decorations satisfying the clean theorem whenever restricted to a finite exact core of B with all internal bivalents good. In particular the decorations used jointly must give the required simple dyadic-free common fold, with its real price and incidence hypotheses; local validity of isolated one-site folds does not suffice. All other B-bivalent sites are bad. This definition explicitly leaves out the unresolved contacts to later deleted high sites (or any other contacts failing a simultaneous common-fold license). No new permission to fold them is granted here.

**Finite damage lemma.** For a B-full exact piece H of through length l>H0, its open interior U, and any degree cutoff Delta>=2, let Far be the sites in U whose whole B-ball of radius H0 contains no site of B-degree greater than Delta. Let bad(H) count bad open bivalent sites. Then
\[
          \boxed{|{\rm Far}|\ \le\
             5H_0(1+\Delta+\cdots+\Delta^{H_0})\,{\rm bad}(H).}
\]
No bound on maximum degree of B is needed. In particular if all B-degrees are at most Delta, this is a positive explicit fraction of bad sites in every long piece, conditional on the clean length threshold.

Proof. A parallel constituent is long if its through length exceeds H0, otherwise short. The root is long and long constituents form a rooted tree of nested parallel parts: descending to a child strictly reduces the through length. Flatten each alternative of a long node into its serial list of bare edges and smaller parallel pieces. Treat each long child as a hole; the remaining maximal runs are serial lists of short factors (bare edges count as length one). Divide each nonempty run greedily: whenever accumulated through length first exceeds H0, select that whole subseries as a **chunk** and restart. Each chunk has length in (H0,2H0], leftover length at most H0. The internal stars of a chunk are full B stars, because whole serial factors were used; the only omitted incidences of its serial list are at its two ends. Different chunk interiors are disjoint, both inside a run and across branches or levels of the long-tree decomposition.

Every chunk has a bad internal bivalent: otherwise attach the chosen good decorations at its actual internal bivalent sites and invoke the clean exact bound, contradicting chunk through length>H0. All these distinguished bad sites are in U, and no site can pay twice.

Let p be the number of long nodes, t the number of chunks. A terminal alternative, meaning one without any long child, has its whole length>H0 in one short run, so gives a chunk. There are at least p+1 terminal alternatives, by the same counting as pure alternatives: at most p-1 alternatives are nonterminal and at least 2p alternatives exist. Consequently p<t. Total alternatives number at most t+(p-1)<=2t. Removing the p-1 long-child holes gives at most 3t short runs. Adding their leftover lengths and whole chunks gives a total through length of **all maximal short factors** at most
\[
                              2H_0 t + 3H_0 t=5H_0t.
\]
Their number is at most that amount, since each has positive length, and their vertex sets cover H: every edge belongs to a maximal short factor and there are no isolates.

Every vertex of a short factor has a route of at most H0 edges from its first pole. If the vertex lies in Far, all sites of this route have B-degree at most Delta (each lies within H0 of the vertex in B). Hence the number of Far sites in that factor is at most \(1+\Delta+\cdots+\Delta^{H_0}\), the count of low-degree paths from its first pole. If that pole is high-degree there are no such Far sites. Sum over the short factors (overlap only weakens the bound) and use t<=bad(H). This proves the displayed damage inequality. This proof does not try to bound the order of a short factor with unbounded parallel multiplicity, and it does not require a high-degree tail to decrease at any particular numerical rate.

## 5. Consequences in the reached stationary law

Apply the preceding deterministic results in the positive tagged infinite-block component event of infinite_variable.md. The input is a unimodular base law with finite expected degree and finite attachments; we use the invariant measure on incidences (vertex, infinite tagged block). At a base root the number of block memberships is at most its degree, because distinct blocks have disjoint incident edges. This measure is finite; it is nonzero on a positive event by the same visibility/mass-transport argument as in the incoming block theorem. Conditional statements can equivalently be read per such membership after normalization. No arbitrary selection of a double ray is made.

The canonical partitions of Section 2 are invariant, so average any root statistic over the finite interior cell containing it by a mass transport within the block. This leaves its expected value unchanged: send 1/|U| of that statistic to each member of U, and sum across block memberships. Singleton exceptions disappear as R tends to infinity. Indeed every vertex is eventually in canonical interiors of arbitrarily large size and containing any prescribed finite subset. They eventually also have through length>H0, because they contain a site of B-distance>2H0 from the vertex, while each vertex of an exact piece of length l is within l of a pole. These pointwise facts pass to the finite membership measure by dominated convergence for bounded root indicators.

First Section 3 implies, in this membership measure,
\[
             {\mathbb P}(\deg_B(o)=2)\ge 1/2,
 \qquad {\mathbb E}(\deg_B(o)-2)\le{\mathbb P}(\deg_B(o)=2).
\]
For the degree statistic use nonnegativity and Fatou or finite truncation; the finite-cell inequality bounds the means by one and membership degree sums are controlled on the relevant truncated averages. More directly, the truncated statistic min(deg_B-2,L) is bounded, and the same cell inequality holds, then monotone convergence gives the claim. Thus the bivalent lower bound and excess upper bound need no second-moment assumption on the base degrees.

For the partial-completion setting assume the good/bad choice is invariant and locally compatible as above. Average the finite damage inequality over these long cells and pass to R infinity:
\[
              {\mathbb P}({\rm Far})\le
                  5H_0(1+\Delta+\cdots+\Delta^{H_0})\,
                  {\mathbb P}({\rm bad}).
\]
By local finiteness the ball of radius H0 at a root has finite maximum degree almost surely. Choose a **fixed** Delta large enough that the Far probability is at least one half. We obtain a positive explicit relative damage threshold for that cutoff,
\[
                 {\mathbb P}({\rm bad})\ge
                  [10H_0(1+\Delta+\cdots+\Delta^{H_0})]^{-1}.
\]
This is an invariant volume obstruction, not a path-height obstruction. If one could justify a valid partial completion with only zero-density exceptions in these block memberships (in particular, complete decorations apart from negligible damaged incidences), the tagged infinite-block event would be impossible. In the actual reached law, the missing labels and attachments are not yet known to be negligible; the present proof identifies a **positive-density** requirement for them, without bounding how many high sites can supply that density. It cannot be applied to graphs where the necessary private/common-fold conditions for the good sites fail.

This does not claim a uniform Delta for all possible rooted laws, or a new finite unconditional ceiling. Neither does one-endedness license a stationary double ray with the required marks; that is a separate issue.

## 6. Independent controls

[Pass307Control.js](Pass307Control.js) and [receipt](Pass307Control.json) construct balanced simple exact series/parallel networks with different serial decompositions and multiplicities, check actual graph incidences, and enumerate canonical finite sides relative to the outer poles on supports of order at most 85. The controls check:
* 710 graphs, 74,240 vertices, 5,672 parallel constituents, 10,845 pure branches; all cycle-rank and bivalent volume formulas.
* 253 canonical finite sides in these order-limited supports and 222 pairwise laminar tests.
* 585 long-piece damage decompositions, 5,207 terminal alternatives, 7,271 pairwise interior-disjoint chunks with actual bivalent sites, 54,751 short factors and 2,340 far-site inequality tests.
* Ten nested onions through order 4,094: every chosen through path has only two internal bivalents despite arbitrarily large common length in this construction.

The finite-side controls simulate exterior attachment by keeping the original outer poles out of the chosen finite regions. The infinite closure and invariant exhaustion assertions follow from the deterministic arguments, not from these finite samples. The damage controls mark at least one actual bivalent in every chunk; they check the combinatorial charging and incidence requirements, not the imported clean exact theorem or the existence of the common physical completion in a specific block.

## 7. Collaborator checkpoint

[Mabel 598044b](https://github.com/EvanDashRust/Conjecture-Killers/tree/598044b0dc348bdcd8f97784008b88517318dcf1/Research/Erdos64/work/astra63) newly controls the total logical order of failed groups off a negligible family even at arbitrary logical access lengths (stem transfer), and strengthens the two-tip test to any fixed positive difference. The variable-patch cut and infinite-variable theorem yield exact finite pieces on the tagged infinite-block event. Pass 307 supplies one-endedness, an invariant cofinal partition, and a positive-density conditional damage requirement within that class. None of these growing-regime deductions is a finite universal order bound.

[Eastern 65361bb](https://github.com/EvanDashRust/Conjecture-Killers/tree/65361bbc6f729bf2d18dea6a34692f80f478cf40/Research/Erdos64/work/eastern_front) and [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence) unchanged at the opening check. Written density cap 71/38, complete Lean 17/9; unrestricted order floor 40 and ceiling open. The conditional odd-core ceiling of Pass 306 is unchanged.

### Late same-run collaborator checkpoint

The principal branch advanced to [2dc80c2](https://github.com/EvanDashRust/Conjecture-Killers/tree/2dc80c2876a838dc774677588875e0a1bb4b2171/Research/Erdos64/work/astra63). Its new [tagged infinite block theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2dc80c2876a838dc774677588875e0a1bb4b2171/Research/Erdos64/work/astra63/tagged_infinite_block.md) claims the full exclusion of the tagged event with an infinite block under the growing/reference-cut hypotheses. The new later-root deletion moves visible later contacts into a paid sparse label set; two large openings at different projected B sites yield a changing price from any first entry. Mass transport forbids a unique exceptional projection, providing the simultaneous common folds needed by the earlier clean exact theorem. Thus it addresses the missing completion directly, independently of our positive-density damage alternative. The remaining events are **tagged with all blocks finite**, or **no visible diverging success** (the finite maxima may be unbounded and nonintegrable). Neither is resolved by Pass 307's cofinal pieces.

Eastern [e6a2271](https://github.com/EvanDashRust/Conjecture-Killers/tree/e6a2271a19a801c90fd620635c290044b7b21d23/Research/Erdos64/work/eastern_front) adds the explicit finite high-site fraction restriction (3+2^(-10000000))h<=n in [DimerGap](https://github.com/EvanDashRust/Conjecture-Killers/blob/e6a2271a19a801c90fd620635c290044b7b21d23/Research/Erdos64/work/eastern_front/review/DimerGap.md), a written structural constraint with an exact local induction certificate; it gives neither a positive lower bound on h nor a universal ceiling. The seventeen-site incidence forest now has graph-level Lean verification. The main written density jaw stays 71/38, full Lean density 17/9. Clarence unchanged.
