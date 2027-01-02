# Pass 931 — Leviathan: a spare diagonal cell supplies a second true hub price and closes almost all short intercell connectors

Pass930 used only the length-three original s-y arm when connecting opposite hubs between two actual expanded diagonal cells. A spare diagonal cell itself supplies an independent length-six s-y path, and a singly collared cell also supplies length seven. This additional physical flexibility is decisive at the lower connector scales. It strengthens the ordinary separation result without a numerical-order, degree or bounded-ratio input.

## 1. Two genuinely available exterior resources

Keep the isolated cells of Pass929 and their actual contact-to-hub menus. An original unused arm has s-y price three. A diagonal cell of a third index has actual s-y path
```
s -- v_k -- p_k -- w_k -- c_k -- b_k -- y
```
of price six. If it has a real triangle at p_k,w_k or c_k,w_k, substituting through that tip gives price seven on that very same path. With both triangles it also gives eight, but there is at most one such cell by Pass930. These are literal separate path choices, not simultaneously repeated visits to the same two hubs.

Let Q be an actual simple connector from an available contact root of one cell to a contact root of another, with interiors off the two endpoint cells and off s,y. To use the new price-six or seven exterior routes, the chosen spare diagonal cell must have all its relevant internal sites off Q. In particular if there are at least d+2 spare diagonal indices beyond the two endpoints and |Q|=d, at least one spare can be chosen disjointly (a path has d+1 vertices and cells do not overlap). For the price-three alternative, an analogous unused original arm exists when there are enough original indices. A singly collared reserve for price seven requires an actually untouched such cell, not merely a large number of bare ones. If Q misses all other diagonal cells, any one spare diagonal index different from both endpoints is enough.

Concatenate the actual hub paths of the two endpoint cells, with a common hub if they use the same one, or with the actual corresponding s-y reserve if they use opposite hubs. This produces simple exterior paths disjoint from Q except at its ends. Thus every sum d+q between the connector price and a genuine reserve choice q must avoid powers of two.

## 2. Strengthened short connector matrices

For reference the certified minimal menus from Pass929 are:
```
 contact     to s          to y
 p           2,5           3,4
 c           3,4           2,5
 w           3,4           3,4
 u (p-tip)   3,4,5,6       4,5
 z (c-tip)   4,5           3,4,5,6
```
Use common hub sums, or opposite hub sums plus a genuine spare price. With price-three and price-six reserves, the only connector prices at most ten not excluded by powers 4,8,16,32 are:
```
             p       c       w       u       z
 p          {3}      —       —       —       —
 c           —      {3}      —       —       —
 w           —       —       —       —       —
 u           —       —       —       —      {10}
 z           —       —       —      {10}     —
```
This is a strict improvement over Pass930: the old permitted length-four p-c and length-three/four w-w links no longer survive when the true spare six-edge diagonal route is available. The opposite-tip price ten remains only a necessary possibility, not an asserted actual path.

If an untouched singly collared cell supplies price seven in addition, even the p-p and c-c price-three cases disappear. The only surviving price through ten in the same matrix is opposite-tip price ten. All tables are exact finite sums of real menus compatible with the single connector Q and the stated spare reserves. Additional available internal paths can only remove more entries.

In particular, when there are sufficiently many actual diagonal cells (e.g. fourteen cells suffices for all connectors of price at most ten with the two endpoints excluded), all distinct diagonal feet have no ordinary connector of price <=10 at all. For the price-six reserve no distance-four case can recur merely because two ordinary feet are close: its exterior price twelve (3+6+3) would close a C16. The bound is on every such genuine connector, not just distances. At least fourteen actual collars (or an independently protected collared reserve) likewise guarantees the strengthened price-seven matrix for this finite short range.

## 3. Compatible cheap link graphs collapse further

In the price-six matrix take any family of actual connectors of length at most four, entirely outside all the diagonal cells and hubs except at their prescribed two contact roots, whose open interiors are pairwise disjoint. They must all be length-three p-p or c-c connectors. Two such connectors from one cell to two different cells cannot coexist: concatenate them through a shortest actual internal path between their roots in the middle cell (length zero for the same root, at most two for p/c). This gives a physical connector of length six through eight between the two outer cells, with interior off the endpoint cells and hubs. If a spare diagonal cell distinct from those three cells exists, the stronger table forbids it. Selecting a real internal connector does not use any other endpoint-cell incidence; the two original connectors were independently supported.

Hence a simultaneously compatible bank of such short links has no two-edge simple path on its cell incidence graph. Each component involves at most two distinct cell indices (parallel links within a pair not automatically forbidden by this statement). If the price-seven reserve is present, there are no such short connectors at all. This is an actual geometric obstruction on short links, rather than a restriction on abstract menu sums. Intersecting exterior connectors are not treated as compatible; a further separation argument is required for them.

This does not show that the whole complement lies near these cells, or that the large receiver has a bounded ratio. But it raises the separation of the actual diagonal escape sharply. In particular it is now possible to attack the C4 witness in the signed contractions of Pass930 without assuming its exterior path is long. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass931.js) and [receipt](check_pass931.txt) independently verify the exact spare cell routes, both finite matrices, and their length-six/eight two-link exclusion. No asymptotic theorem is used here.
