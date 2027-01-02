# Pass 929 — Leviathan: diagonal pentagons saturate into isolated, contractible five-to-seven-site cells

The short-crossing escape of Pass928 can be genuinely compressed in the true minimum. Add at most two actual triangle tips to each literal diagonal pentagon. The resulting cells have **no edge or shared ordinary neighbor between different cells**, and no outside vertex has two incidences to one cell. They can all be contracted independently, with no duplicate-edge degree loss. Crucially each cell, even one with two triangles, has enough genuine external degree to discard at least one of its two hub edges before contraction. This avoids the trivial C4 witness produced by contracting two entire cells while retaining both hub edges.

## 1. Exact cells and their saturation

Use the cleaned repeated-bank setup of Passes 924–925 in an edge-slack-reduced true at-most-one-defect minimum. In particular all p_i-s, c_i-y direct edges have been excluded by omitting the at most one affected index (Pass925). For each diagonal foot w_i from Pass928 take the induced five-cycle
```
v_i -- p_i -- w_i -- c_i -- b_i -- v_i .
```
Its only additional possible shared-neighbor attachments at a single outside site, apart from the hubs, are on the pair p_i,w_i or c_i,w_i: v_i,b_i are already cubic with their one hub incidence, and p_i,c_i have a common neighbor w_i. Each pair allows at most one outside ordinary common neighbor by C4. Adjoin that actual neighbor if it exists; call it u_i at p_i,w_i and z_i at c_i,w_i. These two new sites differ (otherwise C4 via p_i,w_i,c_i and that site). By Pass928 they see no other original labels or hubs, and cannot coincide with any other diagonal site or its neighbor. Each new group is thus a pentagon with zero, one or two adjacent triangles at w_i. Denote the cell C_i, number of triangles t_i∈{0,1,2}. All its internal edges are exactly those indicated: a chord of the pentagon gives C4; an additional triangle tip incidence to the other port gives C4; an edge between the two tips gives C4 via the p_i,w_i side. v_i,b_i have their prescribed full stars. The explicit absence of direct p_i-s,c_i-y, the C4 exclusion of the opposite direct edges, and Pass928's hub-foot restrictions imply s and y each attach just once, at v_i,b_i respectively.

No outside vertex other than s,y can share two actual neighbors in C_i. Indeed among the externally available vertices p_i,c_i,w_i,u_i,z_i every pair either has a length-two path wholly inside the expanded cell (so an outside common neighbor makes C4), or is one of p_i,w_i or c_i,w_i without its corresponding tip. The latter would have been filled by definition if that outside common neighbor existed. Pairs involving a tip have the needed common center p_i or w_i or c_i, as appropriate. The hubs themselves also have just the one incidence. Thus every outside vertex has at most one actual incidence to a cell.

## 2. Different cells cannot touch or share an ordinary neighbor

The cells are disjoint: their original indexed vertices are distinct, diagonal feet are distinct, and their possible tips are actual ordinary neighbors of the feet, disjoint between different indices by Pass928. Every potential cross-cell edge or common outside neighbor must use vertices from the lists p,c,w,u,z. The internal cell provides the following true paths to its hubs (only the indicated prices are needed; larger menus may also be available when the other triangle is present).
```
contact    to s           to y
p          {2,5}          {3,4}
c          {3,4}          {2,5}
w          {3,4}          {3,4}
u (p-w)    {3,4,5,6}      {4,5}
z (c-w)    {4,5}          {3,4,5,6}
```
These are paths in the actual cell with no internal visit to the other hub. Between contacts in two different cells the two paths to a common hub concatenate, or two paths to opposite hubs can use one of the original length-three s-y arms of a third index. All these concatenations are simple and have interiors in the cells and hubs (and, where used, the third original arm). Since the two endpoint indices are different, the third arm can always be chosen. The table implies for every pair of contact types:
* exterior price seven is always available; a direct cross-cell edge gives C8;
* exterior price six is always available except for an opposite-side pair of tips u,z (in either orientation); there price fourteen is available from opposite-hub routes of total eleven plus the third arm.

For a common ordinary outside neighbor of two cells this last path gives C8 or C16 via the two incidences, provided it avoids that neighbor. The price-six paths use just the two cells and a hub (or, if needed, a spare arm); the actual ordinary outside neighbor cannot be s or y under consideration. The price-fourteen path uses the third original arm's v_k,b_k. A common outside neighbor of the two cells cannot be one of these v_k,b_k: their entire cubic stars consist of original arm neighbors, one hub and their own ports, with no two such other-cell incidences. Thus the paths are disjoint from the common ordinary outside neighbor. A bare old port p_k or c_k of index k is not an interior of the spare s-y arm and causes no problem. We conclude that there are no intercell edges and no shared outside neighbors **apart from s and y**.

The statements above can also be verified by a finite lookup of the five contact types. The price-six exception is exactly u,z or z,u when only the minimal menus are used; two opposite-side tips have e.g. lengths six and five to opposite hubs, so with the spare arm price fourteen.

## 3. Contract any chosen cells, with an optional signed hub deletion

Contract each cell of any nonempty selected set to a single vertex. Because of §1 no outside degree is lost through duplicate incidences, and because of §2 no two contracted cells have edges between them. The contraction is simple and strictly decreases order by 4+t_i for each cell. The new degree equals the number d_i of original outside incidences, exactly.

Write delta_i=1 if the original unique defect lies inside C_i and zero otherwise. The cell comprises 5+t_i vertices and 5+2t_i internal edges. Therefore d_i >= 5-t_i-delta_i. For t_i=2 there is one further unit: w_i has its four actual internal neighbors p_i,c_i,u_i,z_i, hence its true degree is at least four. The defect cannot be w_i. Including this excess gives
```
t_i=0: d_i >= 5-delta_i,
t_i=1 or 2: d_i >= 4-delta_i.
```
No upper bound on any external degree is needed. Thus every contracted cell may discard EITHER its edge to s or its edge to y before comparison while retaining the degree requirement (at least 3-delta_i). A bare pentagon may discard BOTH hub incidences. The only other changed degree counts are at s,y, which must retain at least three actual incidences each; this is an exact global quota on the independently chosen deletions. It is possible to retain three untouched original arms, even if their diagonal cells are present, and then contract any other diagonal cells with these choices: the three untouched original arms supply full hub degrees, without making a trivial C4 in the contracted comparison. Alternatively use available other hub incidences and distribute retained hub choices to satisfy the quotas.

Every such smaller admissible comparison has a forced dyadic. If at least one hub edge is removed per contracted cell, the automatic C4 made from two contracted cells each adjacent to both s,y is no longer present. Other dyadic cycles must be analyzed using the actual retained incidences and paths through the cells. This strengthens the raw contraction of these pentagons: preserve the real degrees while withholding selected hub shortcuts. If the input was obtained by Pass869's edge-slack reduction, recompute any original thin-ball geometry; the local contraction does not assert radial preservation.

## 4. Remaining target

The diagonal short-crossing obstruction is not merely many free labels. It forces a bank of real disjoint small cells, with at most seven actual vertices each, whose distinct exterior footprints meet only at the two original hubs. Full-degree true minimality allows an entire family of signed hub-deletion smaller comparisons. This does not yet show a dyadic in the original graph: a quotient cycle needs an actual internal passage at distinct physical roots. The next attack is to exploit their exact finite path menus, especially the abundance of independent unit switches from triangle collars and the fixed {1,4} adjacent-root exception of a bare pentagon. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass929.js) and [receipt](check_pass929.txt) exhaust the small cell route tables, cross-cell closure prices, all common-neighbor pair checks and finite degree/deletion accounting. These are exact finite local controls, not a proof that the hypothesized bank occurs.
