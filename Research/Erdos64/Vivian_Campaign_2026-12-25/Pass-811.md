# Pass 811 — arbitrary-terminal signed margin in a near-linear, sparsely exposed region

**Status: uniform qualitative signed-distance theorem, not the disputed absolute multiplicative slope.** Pass 809 required a block-rich, full-star serial chain given beforehand. We remove both restrictions: in any actual connected dyadic-free graph with two arbitrary specified terminals at distance comparable to its order and sufficiently few original low sites, most of the obstructing material is forced onto its real block-tree route. The dirty portions can be paid for by Pass 806's finite-test weak path estimate. The interval on the entire graph nearly reaches both actual terminal extremes, with a positive linear signed reserve. This does not restore the quantitative estimates qualified in Pass 804.

## 1. Statement

Let G be a finite connected simple dyadic-free graph of order w≥2 and let s,t be distinct actual vertices. Let z count the sites of degree less than three in G itself, N be the one-defect minimum (infinity permitted), and
\[
       M=1+z+w/N,\qquad d=\operatorname{dist}_G(s,t),\qquad
       p=\max\{|E(P)|:P\text{ a simple }s,t\text{ path in }G\}.
\]
For every fixed 0<ε<1 there exists c_ε>0 with the following uniform property. For every tolerance τ>0, there are absolute δ>0 and w_0 (depending on ε,τ and the finite tests of Pass 806, not on G,N) such that if
\[
                 w\ge w_0,\qquad M\le\delta w,\qquad d\ge\epsilon w ,
\]
then G's actual simple terminal-length menu contains a full integer interval [a,b] satisfying
\[
             d\le a\le d+\tau w,\qquad p-\tau w\le b\le p,
                 \qquad b-2a\ge c_\epsilon w.                  \tag{1}
\]
In particular, on any growing family with M=o(w) and d≥εw, the two endpoint losses can be made uniformly o(w). No bound on z as an absolute count, maximum degree, original block count, external bypass, or terminal degree is required. We may also allow order above 2N: the explicit w/N term handles large blocks.

## 2. Mark the real two-terminal block route

Use the actual block/site incidence tree from [Pass 806, §2](Pass-806.md), including bridge blocks. Mark all z original low sites, s,t, and one actual site in every block of order at least N, choosing a site away from its unique articulation in a leaf block. The sum of block orders is at most 2w, so the mark count is at most z+2+2w/N=O(M).

Retain the minimum tree spanning these marks. Every actual block center and articulation remains: an omitted leaf block with no marked site other than its attachment is either a bridge with an original low leaf, a nonbridge block of order<N with at most one low site (contrary to the definition of N), or a large block whose added mark was away from the attachment. The single-block case is covered by the two terminal marks. Every omitted real site has its full original degree in just one block. The number and summed degree of branching nodes in the retained tree are O(M).

The unique incidence-tree path between s,t traverses k block centers, in some sequence. Its consecutive real site labels are the two actual contacts in each visited block. Every simple s,t path in G must traverse those blocks in precisely this order, using an independent simple contact-to-contact passage within each block. It cannot take a detour into an off-route block, which would force a repeated articulation. Hence both shortest and longest prices add exactly over the route.

Call a visited nonbridge block **good** if its center has retained-tree degree two and its order is strictly below N. Other visited nonbridge blocks are **dirty**. Let g,j,r be respectively the numbers of good nonbridge, dirty nonbridge, and bridge blocks, so k=g+j+r. Then j=O(M): charge branching centers to the tree degree sum and large centers by their orders.

Every good block has all its nonterminal sites of degree at least three inside the block, because those sites are outside the retained hull and have full original stars. Its two contacts have degree at least two by 2-connectivity; if one were of degree at least three the entire block would be a smaller one-defect witness. Thus both are bivalent. This supplies the strict finite comparison hypotheses on exactly these actual blocks, not on the dirty ones.

Each occurrence of two successive bridge blocks on the route meets at a real site which is either originally low (when the site has no additional block) or a branching real node of the retained tree (when it has another incidence). There are O(M) such occurrences, as the route is simple. Counting bridge runs therefore gives
\[
                       r\le g+j+1+O(M),\qquad k\le 2g+O(M).       \tag{2}
\]

## 3. A long intrinsic distance forces a linear supply of good blocks

Choose the shortest actual contact passage in every nonbridge route block and trim its two contacts. A length l passage leaves l−1 internal sites (empty if l=1). The trimmed physical paths are mutually vertex-disjoint, each in an actual nonbridge block, with at most k paths. Every bridge contributes a single edge. Applying Pass 806 to this disjoint bank gives, for any fixed γ>0,
\[
                  d\le\gamma w+C_\gamma(M+k)
\]
after paying the trimmed sites and bridges. Take γ=ε/4 and then take M/w sufficiently small in terms of ε and C_γ. Since d≥εw, this proves k≥κ_ε w with κ_ε>0 fixed. By (2), after another fixed reduction of the allowed M/w, we have
\[
                              g\ge\alpha_\epsilon w>0 .           \tag{3}
\]
This used the weak path bound directly in G, rather than assuming every long geodesic is contained in a single nonbridge block.

For each dirty visited block choose a **longest** actual contact-to-contact passage, trim the contacts, and apply the same theorem. With D_max the sum of their original edge lengths, j=O(M) and disjointness imply
\[
                           D_{\max}\le\gamma w+C'_\gamma M         \tag{4}
\]
for every fixed γ>0. Therefore the total longest price of the dirty blocks is uniformly o(w) whenever M/w→0. In particular their shortest total price D_min is no greater. This pays for the dirty material even when individual dirty blocks have arbitrarily high-degree sites or very large order, rather than assuming their terminal menus have good signs.

For each good block B let d_B,p_B be its actual true terminal extremes. With U=max(1,max_B p_B), apply Pass 806 in each individual good block to one longest passage. Its low count is exactly two, |B|<N, and |B|≤w. Hence
\[
                       p_B+1\le\gamma w+5C_\gamma .
\]
This gives U=o(w) uniformly as w→∞, independently of the mark density. No unverified quantitative power law is used.

## 4. Make one nearly complete interval on the actual full route

The sum of the visited block orders is at most 2w. By (3), a positive fixed fraction of w good nonbridge blocks have order at most a constant K_ε, simply by counting the orders of the larger blocks. For w sufficiently large U is less than that number. Choose exactly U such bounded good blocks.

Each of those seed blocks supplies two consecutive actual contact lengths by the [finite unit-passage theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/unit_passage.md#two-terminal-consequence). Their independent choices create an integer seed interval of width U. The two endpoint differences from the true sums of their extrema are at most K_ε U. For every remaining good block add its shortest or longest actual contact price; the difference is at most U, so the two shifted intervals overlap or abut, and width never decreases. Dirty blocks are **frozen** at their actual shortest passages; bridges are fixed at length one.

All choices are independent across the block-tree route, so the resulting [a,b] is a full integer interval of actual simple s,t path lengths. The two endpoint errors satisfy
\[
                 0\le a-d\le K_\epsilon U,\qquad
                 0\le p-b\le K_\epsilon U+D_{\max}.
\]
These errors are o(w) uniformly as above, with the full threshold interpretation in §1.

The [finite additive three-edge comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md) applies to the good blocks: p_B≥2d_B+3. Dirty blocks frozen at their shortest contribute −D_min, bridges contribute −r. The seed loss in signed excess is at most 3K_ε U. Using (2)–(4),
\[
 b-2a\ \ge\ 3g-r-D_{\min}-3K_\epsilon U
       \ \ge\ 2g-O(M)-D_{\max}-3K_\epsilon U .
\]
Choose the fixed tolerance in (4) far below α_ε, then the M/w threshold sufficiently small, then w large for the bound on U. This proves (1), with e.g. c_ε=α_ε after reducing the constants. To make either endpoint error at most τw, choose these same thresholds more strictly. No circular choice of γ or δ occurs: ε fixes the lower bound on good blocks first; the dirty-price and seed tolerances are chosen afterward.

## 5. A qualitative signed-distance law, with transparent limitations

Let E(s,t) be the largest signed excess over any full integer interval of actual terminal prices. A singleton shortest path always gives E≥−d. For every fixed ε>0 (suffices ε<1) the preceding proof implies constants c_ε∈(0,1] and C_ε such that for **all** G as above
\[
         \boxed{E(s,t)\ge c_\epsilon d-2\epsilon w-C_\epsilon M.}   \tag{5}
\]
For large sparse-exposure regions with d≥εw use (1). For d<εw use E≥−d, since c_ε≤1. When w<w_0 or M>δw, enlarge only the fixed C_ε to absorb (1+c_ε)w using M≥1 or M>δw. This is a uniform qualitative substitute for a portion of the old signed-distance claim. The positive coefficient can depend on ε, and the negative term is proportional to total host order, not the square-root defect term. It **does not** justify replacing the disputed ordinary margin by a fixed multiplicative slope; in particular one cannot assume c_ε/ε stays bounded away from zero as ε→0.

## 6. Radial and boundary-contact consequences

For any completed near-linear ball in a true minimum H, |B_R(v)|≤A(R+1), choose a cut radius b∈[R/2,3R/4] with |S_b(v)|≤O(A), by averaging. W=B_b(v) has at most O(A)+1 actual low sites and w≤2N. Its intrinsic distance from v to **every** site t of S_b is b, which is comparable to w. The theorem thus gives nearly full actual terminal intervals with a positive linear signed excess for each of those pairs separately. More generally, for **any** actual pair of sites s,t in W with intrinsic distance at least θR, θ>0 fixed, there is an interval with E≥c_{A,θ}R. Uniformity over the finite set of pairs follows from the same fixed thresholds; we make no claim that the different intervals come from mutually independent paths.

If such a pair consists of two ends of a real exterior bypass of W, with open interior outside W, it creates every physical simple cycle in [L+a,L+b], where L is its length. Hence L>b−2a≥c_{A,θ}R. This is a boundary-contact obstruction for arbitrary specified well-separated contacts of a thin ball, even if there is not a single full-star serial chain containing those contacts. A root-to-sphere menu itself does not assert existence of an exterior bypass of the whole ball, and nothing is inferred from independent choices across overlapping menus.

The same applies to any sparse-exposure actual region of order comparable to a long intrinsic terminal distance. Pass 810 can charge positive intervals when genuinely private **whole-star** regions and actual exterior bypasses are available; do not treat arbitrary overlapping ball-contact menus as private. The question now is whether one can force a short exterior connection of distant contacts, or exploit the resulting multiple long-return obligations by cut selection, without assuming away a large or remote exterior. No unconditional fixed-block growth rate, new vertex/radius number, or unrestricted ceiling follows from (1) or (5).

## Controls

[Deterministic geometry checks](check_pass811.js) test actual block trees and arbitrary terminal pairs, including dirty blocks, large-block marks, and consecutive bridges. Extra synthetic leaf marks protect the marked-hull premise in examples that do not satisfy the one-defect hypotheses. These are checks of the exact block-route and trimming geometry; not a census of counterexamples or a proof of the finite-test inputs. [Replay receipt](check_pass811.txt).
