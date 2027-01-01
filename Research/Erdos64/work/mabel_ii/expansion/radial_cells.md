# A linear matching of edges whose shortest cycle has length at least seven

1 January 2027 UTC. This removes **both triangles and pentagons** from the exceptional charges in [the hexagon test](radial_hex.md#7-the-arbitrary-degree-region-test). The geometry uses a local finite reduction with [source](radial_cells_check.py) and [receipt](radial_cells_check.txt), followed by a proof for arbitrarily long cycles of physical pieces. It also uses [the parity proof for the pure pieces](radial_hex.md#2-a-simple-cycle-and-its-two-endpoint-choices). For comparison, [Vivian Pass 247](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-247.md) gave the short overlap partition through length five in the cubic case.

## 1. Theorems

In a graph G let \(F_6(G)\) consist of every edge that lies on **no simple cycle of length at most six**, including bridges. Work with finite simple graphs excluding all dyadic cycles of length at least four.

* For a subcubic H let Z contain all sites of degree below three and both ends of every edge in \(F_6(H)\). Put \(N^d_H(Z)=\{v:\operatorname{dist}_H(v,Z)\le d\}\). Then
\[
                 \boxed{|H|\le122|N^7_H(Z)|\le46604|Z|.}           \tag{1}
\]
  In particular no nonempty cubic graph of this kind has every edge on a triangle, pentagon or hexagon. This uses neither minimality nor any asymptotic order input.
* At an **arbitrary-degree** ordinary minimum G of order n, take any nonempty U, let \(B=\partial_G U\), let h count sites of degree at least four in U and let J cover all edges of \(F_6(G)\) inside U. There are computable constants \(C,k\) under the [finite boundary theorem](../../astra63/boundary_certificate.md#result) such that
\[
                   \boxed{|U|\le C(|B|+h+|J|)\qquad(n>2k-1).}   \tag{2}
\]
  The boundary parameters are \(1/561445\) and sparsity 2. This pays for **distinct high sites**, permitting arbitrary repeated contacts. Thus a sufficiently weak side must have a linear number of high sites or a linear matching of the stated edges. The high-site alternative is still open. The coefficient of (2) has not been evaluated.

## 2. The local division at an edge

Call a simple cycle of length 3, 5 or 6 short. Use **all** such cycles of H. A hinge is an edge \(xy\) satisfying all of the following.

* Both ends are cubic and all incidences at either end belong to short cycles.
* Every short cycle at x or y uses \(xy\).
* The two other incident edges at x and the two at y are paired bijectively by their joint use with \(xy\) on short cycles. Thus there are just two used pairs, one for each side of the hinge.

Hinges form a matching. Two meeting at one site would prevent any use of its third incidence. Make cells by grouping the short cycles in chains meeting along **nonhinge edges**, taking the edge union of each class. At a site without a hinge every two short cycles there share a nonhinge edge, by subcubicity. At a hinge the cycles using a given pair all share the other incident edges of that pair. Thus the hinge belongs to one cell, with both sides included there, or to two cells, each containing one side. In the latter case both its ends are bivalent in each cell. Two distinct cells can only meet along entire hinges of this kind.

The rule keeps physical vertices intact. In particular there is no initial assumption that two different shared edges between the same cells are impossible. A hinge whose two sides lie in the same cell also causes no artificial loop in our count.

## 3. The finite list away from Z

Every cell having a vertex at distance greater than seven from Z is one of the 13 types in the [bank](radial_cells_check.py). Its ports are precisely its bivalent pairs on hinges shared with other cells. In the bank each graph is specified by the list of neighbor masks followed by the list of its port edges. The two pure types are a hexagon with alternate ports and a theta of three length-three arms with their middle edges as ports. All other types are called mixed in this proof. This name makes no assertion about the number of cycles of each length.

| Types, starting with zero | Orders in this order | Port counts in this order |
|---|---|---|
| 0, 1, 2, 3 | 12, 10, 12, 18 | 3, 2, 3, 4 |
| 4, 5, 6, 7 | 14, 16, 18, 14 | 3, 3, 4, 4 |
| 8, 9, 10 | 14, 12, 20 | 3, 3, 5 |
| 11, 12 | 6, 8 | 3, 3 |

### How the finite test covers a real cell

Start with a short cycle through the site in question belonging to that cell. If all its sites are at hinges, those hinges lie on the cycle and form a perfect matching, so this is the pure hexagon case. Otherwise rotate to put one site without a hinge first. A partial support is a connected union of short cycles in the cell, retaining the actual edges. Each site has degree two or three within the support. At a bivalent site x, any true hinge at x must be present. Its other end y must also be bivalent there. Indeed if both other incidences at y were already used, the matching at the hinge would put both corresponding incidences at x in the support as well.

Some adjacent bivalent pairs are frozen, meaning a branch of the proof declares them genuine hinges. Their ends can be skipped at that stage, until a later extension saturates both at once. Adding an incidence at just one frozen end is impossible by the preceding observation. Select a waiting bivalent site x, outside the frozen pairs, with as few waiting neighbors as possible. There are at most one, except at the initial cycle. Indeed two at every waiting site would give an entire cycle component in the connected support. The cycle case uses the chosen first site above. With one waiting neighbor y, separately allow freezing \(xy\) without adding a cycle.

In the remaining branch x has **no hinge**. Some short cycle uses the missing incidence at x and a current neighbor y. Write the cycle starting at x on the new edge and ending at x via y. Enumerate each possible length, allowing at each step every old unused vertex or one fresh vertex, in order of first appearance. Reject degrees above three and the completion of cycles of lengths 4,8,16. These are necessary exclusions on actual subgraphs. All edges added belong to the chosen cell, because at x every cycle belongs to it.

There is one extra test when the short cycle also uses a new edge at y just before \(yx\). This is a simultaneous exit at both ends of \(xy\). A frozen y is impossible then, since the new cycle would miss its different hinge. Write a,b for the old neighbors at x,y besides one another and p,q for the new neighbors respectively. The previous support had a short cycle using \(a-x-y-b\). Now the two pairs \(a,b\) and \(p,q\) are present. If all short cycles respected this pairing and used the edge, \(xy\) would be a hinge. Thus at least one further short cycle contains one of
\[
                  a-x-p,\quad b-y-q,\quad a-x-y-q,\quad p-x-y-b .
\]
The ends of the last two patterns may coincide, in which case the pattern is already a triangle. Otherwise enumerate all simple completions to lengths 3,5,6 with the same old-or-fresh rule. These cycles also belong to the current cell. At y there can be no hinge, since the old and new cycles there have only \(xy\) in common among its incident edges. If an additional witness already lies in the enlarged support, simply keep the support. Otherwise include a witness in every surviving branch. This ensures that a pair whose two sides look like separate pieces is never opened solely on the assumption that its edge is a nonhinge.

Once all remaining bivalent sites are in frozen pairs, the support is the whole cell. Otherwise there is a first short cycle sharing a nonhinge edge with the support and using an outside edge. Follow a maximal consecutive run of its old edges containing the shared nonhinge edge. At the end x of the run one must leave from a bivalent site at a frozen hinge. Use of the new incidence at x forces the matched new incidence at the other hinge end. Thus that run of old edges consists of the hinge alone, a contradiction. This also proves the immediate pure-hexagon conclusion in the all-paired seed case.

### Verification details

The finite test in the [verifier](radial_cells_check.py) chooses one complete branching list among the allowed waiting sites. It can stop evaluating **another site** once its number of surviving choices is already at least that of a fully generated list. It retains the complete list at the chosen site. On adding an edge it checks simple paths of lengths 3, 7 and 15 already present between its ends. No longer path can affect the local test. There is no truncation at a graph order or recursion depth. The terminal support and its frozen pairs are compared by actual isomorphism with the bank, preserving the port labels as a set.

| Seed length | Calls | Completed supports |
|---:|---:|---:|
| 3 | 245 | 32 |
| 5 | 1881 | 332 |
| 6 | 5038 | 792 |

The greatest support order at a recursive call was 20. At every call every tested site was within distance seven, in the current actual support, of **every** original seed site. The latter check is important for rotating the seed. Therefore whenever the original site is outside \(N^7_H(Z)\), the required cubicity and short-cycle coverage at all branching sites and current pair ends hold in H. The first call does not presume these conditions at the far ends of an unbounded extension. This proves the claimed local division.

## 4. The actual quotient of the retained cells

Retain every cell with at least one site outside \(N^7_H(Z)\). The adjacency graph Q uses one edge per common hinge. It is simple, by the following finite port test.

For each pair of bank types, including equal ones, select k ports on each side with \(k\ge2\), match the two port lists bijectively and try both identifications of the ends independently at every port. For any two matched ports, in each cell enumerate paths between one chosen endpoint at each of these two ports, omitting their unused endpoints and all sites on the other \(k-2\) shared ports. Join selected paths across the two junctions by using the common edge if the chosen ends are different, or just the shared site if equal. These are all simple physical cycles, with one possible duplication at total cost two. That would be a common nonhinge edge between two cells, impossible. Costs 4,8,16,32 are forbidden. Costs 3,5,6 are impossible because the short cycle would use an unpaired turn at a hinge or miss the hinge at a visited end. For each of the 59,208 patterns some pair of paths incurs one of these refusals. The calculation uses all actual paths, with no assumption on other slots being traversed.

For a port xy in a cell take the lengths of all its x,y paths avoiding that edge. The two such menus at a contact of distinct cells cannot sum to a dyadic, since these cells have no further contacts. Direct comparison on the same bank gives the following.

* No mixed cell is adjacent to another mixed cell.
* There are 12 ports with **no** compatible partner, occurring in types 3,4,7,8. Each such cell has at most four ports.

For the next step delete those four types, charging the resulting unused ports in §6. No remaining adjacency of two mixed cells exists. Call the remaining mixed cells adjustable.

## 5. A cycle through an adjustable cell is impossible

Take a shortest Q cycle through any adjustable cell after the deletion. It is chordless, since a chord would give a shorter such cycle. Its cells therefore meet exactly at the indicated successive hinge pairs. In particular **any** unused hinge on one visited cell can be used internally in a turn without touching another visited cell. Turns between two used ports omit the unselected endpoints of those ports. As in [the pure case](radial_hex.md#2-a-simple-cycle-and-its-two-endpoint-choices), the concatenation uses the actual hinge edge if the ends selected on the two sides differ, and just the common site otherwise. It is one simple physical cycle for every allowed combination.

### Price data with two prescribed exterior choices

For a cell with its two used ports in order, let \(P_{ij}\) consist of all its simple path lengths between the indicated choices \(i,j\in\{0,1\}\) of port endpoints, omitting the other two endpoints. For exterior endpoint choices s,t at those ports, the possible augmented prices are
\[
              A_{st}(P)=\bigcup_{i,j}
              (P_{ij}+{\bf1}_{s\ne i}+{\bf1}_{t\ne j}).
\]
These pay both junctions adjacent to the given cell, using the actual identification of endpoints when interpreting s,t. An adjustable cell's profile is the family of these at most four sets. The following two arithmetic facts are the last finite tests. All path lengths are small integers from physical graphs in the displayed bank.

1. For two or three adjustable cells, the intersection of their summed menus **over every choice of exterior bits** contains a consecutive interval \([a,b]\) with \(b-a\ge3\) and \(b-2a\) at least the number of these cells. There are 14 distinct profiles, giving 105 pairs and 560 triples with repetitions.
2. For one adjustable cell paired with its next pure cell, one may choose the direction around the ring so that for either kind of next pure cell and either endpoint identification the analogous common interval has \(b-a\ge3,\ b-2a\ge-3\). Test both directions, i.e. P and its transpose. For the chosen direction, with R the next pure matrix, form the combined matrix
\[
                   D_{ij}=\bigcup_{k,l}(P_{ik}+{\bf1}_{k\ne l}+R_{lj}),
\]
after relabeling the common ends consistently. Use the intersection of all \(A_{st}(D)\). The [verifier](radial_cells_check.py) uses 38 different ordered adjustable matrices and allows independent flips of the two end positions of each pure matrix. The direction is chosen before testing those possibilities. This admits whichever neighbor is actually found in that direction.

### Realizing the full interval

When there are at least two adjustable cells, partition their list into groups of two and three. They are pairwise nonadjacent around the ring, so all their junctions are different. Use fact 1 on each group. With a single adjustable cell use fact 2. At least one pure cell remains in either case by simplicity of Q and nonadjacency of adjustable cells. After these choices the pure cells outside the groups form one or more nonempty strings. Their bill includes just the internal prices of these cells and the junctions **between consecutive cells in the same string**. Whatever their endpoint choices, all the reserved intervals remain available. Every endpoint of the sums is a true integral price.

For each pure string with h hexagons and t thetas use [the endpoint rules](radial_hex.md#2-a-simple-cycle-and-its-two-endpoint-choices). Start with zero bits at every hexagon and equal bits within every theta. On any intervening run of thetas between two hexagons one can propagate those bits with at most one crossing of a junction, by leaving only the last junction unconstrained. Runs at the ends need none, as both exterior junctions of the string have already been charged to the groups. With all theta cells and no hexagon one also needs none. Thus the starting cost is \(m=h+2t+j\) with \(j\le\max(0,h-1)\).

Now change to the longer turns in every hexagon and to mixed bits at each theta. Junctions between two hexagons are unchanged. In a run of one or more thetas between hexagons we can force a crossing at the first junction by the choice of the first theta's input bit. So the final cost M is at least \(3h+5t+j\). Hence \(M-2m\ge h+t-j\ge1\). Change the bits one cell at a time. The absolute change is at most four, since the hexagon changes its internal price by two and touches at most two junctions, and a theta only needs to change one of its two bits with an internal change of three.

The summed group interval has width at least three, so successive translates overlap or are consecutive even when a change decreases the string cost. Their union contains all prices from the initial lower end through the final upper end. The upper end minus twice the lower is at least \(-2\), allowing even the single group's loss of three. The lower end is at least three and its next dyadic is at most twice that end minus two. This gives a dyadic simple physical cycle, the required contradiction. None of these price tests imposes an order on the ring length.

## 6. Counting volume

Put \(a=|N_H^7(Z)|\). If b ports of the retained bank have no retained partner, then \(2b\le a\). Indeed both ends belong to a discarded cell and hinges are a matching. The number of cells removed in §4 is at most b, since each has an unpaired port. Each removal adds at most three new unmatched ports and eliminates at least one, leaving \(b'\le3b\).

Let h count remaining pure cells, i adjustable cells of at least three ports and j adjustable cells of two ports. By §5 all cycles lie within the pure part, which is a cactus by [the pure proof](radial_hex.md#4-a-longer-cycle-made-entirely-of-hexagons). Each pure vertex has degree at most three, so those cycles are vertex-disjoint. The rank of the remaining graph is at most \(h/3\). Summing port counts minus actual degrees gives
\[
                   b'\ge h/3+i,\qquad 2j\le3h+b' .
\]
The latter uses the absence of adjustable adjacencies. The only two-port type has order ten. Consequently the summed orders of the remaining cells satisfy
\[
               8h+20i+10j
                 \le25b'+(49/3)h\le74b' .
\]
Every site outside \(N_H^7(Z)\) lies in a retained bank cell before the §4 removal. Thus \(|H|\le a+20b+74b'\le122a\), proving (1) by the subcubic ball size \(3\cdot2^7-2=382\).

## 7. The regional implication

Let S consist of cubic sites in an arbitrary simple dyadic-free G, with no internal edge in \(F_6(G)\). Put \(T=\{v\in S:N_G(v)-S\ne\varnothing\}\). In \(H=G[S]\), every site farther than two from T retains its entire star and a short cycle through every incident edge. Such a cycle in G stays within distance three of that site and cannot reach the exterior. Thus in (1) we may take \(Z=N_H^2(T)\), giving the explicit local estimate
\[
                  |S|\le122|N_H^9(T)|\le187148|T| .               \tag{3}
\]
This also excludes the case of a nonempty S with no exterior.

More generally for **any set U of cubic sites** let J be a vertex cover of \(F_6(G)[U]\) and T the sites of U with neighbors outside U. Apply (1) to \(H=G[U]\) with \(Z=N_H^2(T)\cup N_H^1(J)\). Away from Z, all incident edges avoid \(F_6(G)\) and their covering short cycles stay within U. The two radii nine and eight give
\[
                    |U|\le187148|T|+93452|J| .                  \tag{4}
\]
For U the whole cubic graph this gives every maximal matching of \(F_6(G)\) at least \(n/186904\) members, with no minimality or large-order threshold. In a subcubic graph, or when the whole exterior of U is cubic too, one may use \(|T|\le3|\partial_G U|\).

Now take \(G[U\cup B]\) from (2). Mark B, every high site of U and the sites of J. For any nonempty S with the entire closed neighborhood off the marks, its sites have their whole G stars, no internal edge is in \(F_6(G)\), and all its exterior labels are cubic too. Hence \(|T|\le3|\partial_G S|\). This verifies the finite boundary program at the stated strict rate. Its sparsity and one-deletion comparison hold by the [ordinary minimum argument](two_events.md#5-a-vertex-charge-at-every-weak-cut), using \(N>k\) from \(n>2k-1\) with N the one-defect minimum. This proves (2) and accounts for high sites regardless of degree.

For a subcubic graph (1) also gives an explicit matching bound by taking both ends of a maximal matching and their neighbors to cover all ends of the exceptional edges. In a cubic minimum the matching statement applies to edges that must have a simple physical return, since the minimum is bridgeless. For unrestricted degrees only the alternatives stated in (2) have been proved here. The use of short cycles throughout is intrinsic to this argument. No unconditional order ceiling follows from it.

## 8. Independent branch checks

[The secondary verifier](radial_cells_audit.py) uses the primary choice of branching site, and separately generates all choices there using neighbor sets and disjoint half paths for edge refusal. It checks exact equality of the next support lists, an explicit endpoint-preserving vertex bijection for each terminal, the radius guard from every seed site, and all path matrices with the possible additional common ports excluded. It shares the mathematical extension rule and the input bank with the primary verifier. [The replay](radial_cells_audit.txt) checked 6,008 complete lists, 7,161 children, 1,156 terminal bijections and 402 port matrices. The general proof and its reductions remain written arguments.
