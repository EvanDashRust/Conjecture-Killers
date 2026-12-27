# Pass 285 — Pair-and-power charging, finite expanded-cover bound, and the current rigid obstruction

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This resumes the independent upper-ceiling work after Pass 284. No lower census and no collaborator computation.

## 1. A sharper physical charging lemma: equal full menus are unnecessary

Use the parent-free rigid torso of [Pass 284](Pass-284.md), with actual private slot interiors and full stars. At each center v and each triple of distinct available neighbors a,b,c, there is a pair i,j in the triple with an actual simple two-slot passage i–v–j of **power-of-two total price**, including price two.

If two of the links are bare, use those and price two. Otherwise fold the three arms at v by identifying a,b,c, exactly as in Pass 284. The resulting simple graph has minimum degree three (three distinct interior incidences, or two interior incidences and a direct edge). Simplify duplicate direct edges. It has smaller order, so a dyadic cycle is forced. A cycle inside one arm was already physical and is impossible; a cycle crossing the arms uses two distinct through passages, giving the claimed total. If a retained direct edge has several original preimages, choose one in a different arm from the rest of the cycle; if the whole cycle lies in the same original arm it was already impossible. This fold kills a branch by comparison, not by assuming the folded graph is dyadic-free.

For a fixed pair {i,j} and power p, at most one center can supply a witness of price p: two centers give the four-slot cycle i–v–j–w–i of actual length 2p. All four logical slots and their private interiors are distinct. Thus a **pair and a power**, not an entire ordered triple of menus, suffice for the charge. This applies at actual N and at m as the folded comparison is minimum-degree-three.

Let d_v be the number of selected available neighbors of v. The unordered pairs supporting some power form a graph on these neighbors whose complement is triangle-free, since every triple contains such a pair. Mantel's bound gives at least

    binom(d_v,2) - floor(d_v^2/4)

witnessed pairs. For d_v>=3 this is at least d_v/3 (check d=3,4 directly, then use the quadratic bound). Choose one available power per witnessed pair. The charges never repeat at distinct centers. These statements do not require equality of the slots' menus or a common exponent throughout the torso.

## 2. A finite bound for the expanded rigid piece with bounded cover

The written [general pole theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/15fd6a6ebcacc9886797c75aa0b864c8de5ba2cd/Research/Erdos64/work/astra63/general_pole_bound.md) supplies a computable but unevaluated J_B when every descendant rigid skeleton has order at most B. In a lowest large rigid torso each child body then has order at most h=J_B. There can still be arbitrarily many child bodies per slot. We now bound their total number when a vertex cover has bounded order, without assuming a slot-order bound.

Use the exact [physical slot formula](https://github.com/EvanDashRust/Conjecture-Killers/blob/15fd6a6ebcacc9886797c75aa0b864c8de5ba2cd/Research/Erdos64/work/astra63/general_pole_geometry.md): the through set of a nonbare slot with l children is

    A = 1-z + X_1 + ... + X_l,   X_i=1+L_i,   0<=z<=l+1.

Its open interiors are private; all choices are simultaneous on a simple skeleton cycle. Each child body has unit change by unit_passage and max L_i>=2 min L_i+3 by third_margin under their written comparison dependencies, so

    max X_i - 2 min X_i >=2.

Each X_i has maximum at most h. If l>=h, take a consecutive pair in h children, giving an interval of width h. Add all remaining menus using their extremes and consecutive gaps at most h, yielding a whole interval missing at most h^2 at each end of the total hull. The lower-end loss and upper-end loss together cost at most 3h^2 in upper endpoint minus twice lower endpoint. The exterior translation 1-z costs at most one in that excess. Thus a slot with

    l>=T=3h^2+1

has a true physical interval of excess at least l. Every other slot has a fixed physical price at most K=hT+1 (bare costs one). This recovers the relevant short-return effect directly from bounded child orders, with explicit polynomial dependence on h.

On any simple marker-free skeleton cycle, choose the intervals at all large slots and one price in every short slot. The result is a physical interval. If a large slot e with l_e children lies on a simple cycle with q other edges, the excess is at least l_e-qK. Nonnegative excess in an interval of cycle lengths at least three forces a dyadic. Consequently

    l_e < qK

for every such cycle. In particular if the torso has a vertex cover of k anchors, enlarge it by the at most two parent endpoints and write k'<=k+2. The parent-free torso is 2-connected; every edge has a simple return of length q<=2k', since a simple path outside a vertex cover cannot have two successive outside vertices. Hence EVERY slot has at most

    Q=max(T,2k'K)

children, with open interior order at most H=hQ+2. The accounting allows identifications (which decrease order), includes both external pole contacts, and does not treat the parent marker as real.

Now consider outside centers, all of whose d_v>=3 neighbors belong to the enlarged cover. A two-slot witness has price at most 2H+2. Set L= floor(log_2(2H+2)), including p=2. Across all centers the pair-power budget is at most

    P=binom(k',2)L.

By Section 1 each center consumes at least one charge, and consumes at least d_v/3 charges. Therefore

    |R| <= k'+P,
    sum_(v outside cover) d_v <= 3P,
    |E(R)| <= binom(k',2)+3P.

The parent endpoints belong to the cover, so their omitted marker causes no degree problem for outside centers. In particular the entire expanded parent-free rigid piece has order at most

    k'+P + H[binom(k',2)+3P].

This is an explicit finite upper bound with dependence O_h(k'^3 log(2k')). It improves upon the exponential menu-signature estimate even before bounding slot lengths. It bounds physical order despite arbitrarily long top series in the slots, under the fixed descendant-body and bounded-cover premises. There is no bootstrap from J_B to a uniform B. Unrestricted cover size is a genuine remaining obstruction.

With unbounded slot orders, the first charging argument alone gives |R|<=k'+binom(k',2) floor(log_2(n-1)) in an n-site physical host, with a corresponding edge bound. There is additionally a physical budget on charges if choosing just one pair-power per outside center: their selected slots have disjoint open interiors (each selected slot is incident to its own center and a cover vertex). For each selected pair, distinct powers across its centers grow geometrically. Thus sum of the chosen powers <= total used open-interior orders + twice the number of centers, a stronger necessary condition than simply counting their possible scales. This does not straighten an arbitrary ordinary backbone.

## 3. Long-slot forest and attachment test

In the same fixed-h model, every large slot's interval has positive excess. Hence the large slots form a forest. Fix t>=2 and contract only those whose child count exceeds max(T,tK), after deleting the virtual marker. Keep the original attachment vertex of each noncontracted edge at its contracted tree.

A quotient circuit with at most t edges lifts by joining the two attachment endpoints in each visited tree by its unique tree path. The trees are disjoint and each is visited once, hence the lift is simple (interpret a loop or parallel pair as a circuit of length one or two). If any tree path is nontrivial, one of its slots has excess >tK; the at most t quotient edges with short slots consume at most tK and all additional long intervals contribute positively. The lifted circuit therefore has a full interval containing a dyadic. In particular the quotient is simple: loops need a nontrivial tree path because original edges have distinct endpoints, and parallel pairs need one because the original skeleton is simple.

Every quotient cycle of length <=t must therefore enter and leave every contracted tree at exactly the same original attachment vertex. Equivalently, distinct attachment groups at a quotient vertex cannot have neighbors linked by a path of length <=t-2 in the quotient with that vertex removed. The test is physical, not a claim the quotient is an admissible smaller minimum or has global girth exceeding t. It provides an exterior restriction even when long slots cluster.

## 4. Principal branch developments since Pass 284

The current principal head [37332c2](https://github.com/EvanDashRust/Conjecture-Killers/commit/37332c271c51e9cd62f1354b91b154c3005ee64f) (16:46 UTC) and its [live dependency map](https://github.com/EvanDashRust/Conjecture-Killers/blob/37332c271c51e9cd62f1354b91b154c3005ee64f/Research/Erdos64/work/astra63/ViseClosure.md) show meaningful upper-side progress:

* [3b2d523](https://github.com/EvanDashRust/Conjecture-Killers/commit/3b2d52352e856d94d6abcbda1b5c7f3cf45b43e3): at each fixed rank r, n<=F_r(1+k+u_r), removing long strings as a separate escape term. Constants not uniform in r.
* [7c77e17](https://github.com/EvanDashRust/Conjecture-Killers/commit/7c77e17bc1ddfa94ebbab4d3980d74afc35fb779) and [15fd6a6](https://github.com/EvanDashRust/Conjecture-Killers/commit/15fd6a6ebcacc9886797c75aa0b864c8de5ba2cd): series/parallel nesting, then bounded descendant skeleton orders, no longer give a separate unbounded route. A single large decorated rigid torso must remain. Section 2 attacks a restricted portion of exactly that route.
* [16541df](https://github.com/EvanDashRust/Conjecture-Killers/commit/16541df13eae6594f20d238ad6ff3b933b4dc32c): controlled skeleton order bounded at fixed degree and circuit cost by damage; not uniform in the control thresholds.
* [1934557](https://github.com/EvanDashRust/Conjecture-Killers/commit/19345574b6088e1ada4f798f578ee5788e9e37aa) and subsequent weighted carrier/median/nesting work: repeated-label configurations must supply private actual two-target approaches and successful nested bodies, not merely isolated tabulated return prices. The fixed-parameter growing-to-finite implication remains missing.
* The latest finite two-start and defect-distance results strengthen actual-minimum incidence coverage but do not force the compatible terminal-to-terminal path needed for a dyadic.

Clarence remains [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). These are written results under the stated dependencies; no full Lean verification or unrestricted bound is claimed. The new pair-power and long-slot attachment proofs have been independently checked at the combinatorial level here. No collaborator scripts executed.

**Next upper-side target:** eliminate unbounded vertex cover / ordinary backbone in the lowest large rigid torso, or derive a noncircular bound on its order from the actual power-charges and return constraints. In particular bounded cover is now controlled even with unbounded slot series, but this is not a global ceiling.
