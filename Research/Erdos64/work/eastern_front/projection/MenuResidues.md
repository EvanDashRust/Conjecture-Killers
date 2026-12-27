# A projection using residues modulo three

**Written theorem, 27 December 2026.** This gives a joint bound on four-, five-, eight- and seventeen-site groups on the free high terminals of an unrestricted minimum. The price menus include $\{3,6\}$, $\{3,6,7\}$ and $\{4,5\}$. The first two contain no dyadic length. The first menu alone fails to produce **any** dyadic sum under addition, so its incidence structure matters.

Use any collection of mutually distinct owner groups in the indicated rows. For $t>0$ free high vertices we obtain
$$
    \boxed{D_4+D_m+P_5+2N+n_1+2n_2+\lceil 3r/4\rceil\le 2t-2.}      \tag{1}
$$
Here $D_4$ counts DAAD groups and $D_m$ those in which the two interior contacts coincide. The terms $P_5$ and $r$ count distinct pairs or selectable forest edges as detailed in Section 3. The quantities $N,n_1,n_2$ are from [MenuForest](MenuForest.md). The rows do not need to be at the same local cost. This estimate and [MenuQuotient](MenuQuotient.md) use separate projections.

## 1. A mixed rule

Use actual terminals and regions with disjoint interiors avoiding every terminal. Consider a graph of links on these terminals with prices as follows.

|Name|Menu|
|---|---|
|A|$4,5$|
|B|$3,6$|
|E|$3,6,7$|
|R|$3,6,7,10$|

Each link has distinct terminal ends. A region usually supplies one link. A region may instead supply two R links on four distinct terminals, under precisely these additional conditions.

* The two links can be used simultaneously with disjoint interiors at each **total** price in $\{6,9,10\}$.
* Any pair consisting of one terminal of each link has a cross passage of menu $[6,8]$ or $\{4,7,8,9,10\}$.

Require that the links of types B,E,R together have no parallel edges. Call E and R enhanced. Impose the following two restrictions on B.

1. The B graph has no dyadic cycle.
2. No simple path in the B graph of length $2\cdot4^j-1$ for $j\ge1$ joins the ends of an enhanced edge.

In particular a B forest with components of diameter at most six suffices.

**Claim.** The whole projected graph is simple and dyadic-free.

Parallel edges involving A would give a simple physical octagon, using $4+4$ or $5+3$. Now take a projected simple dyadic cycle of length $k\ge4$. Let $a$ count its A links and $b=k-a$ its other links. The baseline price is $4a+3b$. Each A can contribute an extra one. Each other link can contribute an extra three, except that two links supplied by the same region can do this only once between them. Each enhanced link can alternatively add four, with the same convention for the two links of one region. Indeed the simultaneous price menu is exactly sufficient for the three increments $0,3,4$ above the combined baseline six.

When $a\ge1$ we can add $b$ and achieve $4k$. Use $\lfloor b/3\rfloor$ increments of three from distinct regions. There are at least $\lceil b/2\rceil$ such regions. Add the residue $b\bmod3$ on A links. There are enough, since when $a=1$, $b=k-1$ is zero or one modulo three.

Suppose $a=0$. If all links are B this contradicts restriction 1. Write $j'=k\bmod3\in\{1,2\}$. If at least $j'$ distinct enhanced regions occur, add four at $j'$ of them and three at $(k-4j')/3$ other regions. This is nonnegative since $k\ge4$ and $j'=2$ first occurs at eight. The number of regions used for increments is $(k-j')/3\le\lceil k/2\rceil$. Again the resulting sum is $4k$.

It remains that $k\equiv2\bmod3$ and only one enhanced region occurs. If used once, the other $k-1$ links violate restriction 2. If used twice, the two remaining arcs of B links have positive lengths $p,q$ with $p+q=k-2$. They have disjoint terminal sets because the two R links have disjoint terminal pairs. Close the $p$-arc by the corresponding cross passage in that region. Its B links allow the prices $3p,3p+3,\ldots,6p$. With the first shortcut they therefore give the full interval $[3p+6,6p+8]$. With the second use $[7,10]$ to obtain $[3p+7,6p+10]$. Each is of the form $[L,2L-4]$, which can miss all powers of two only if $L-1$ is a power of two. The second possibility is excluded since $3p+6$ is divisible by three. Consequently $3p+5$ must be a power of two, and likewise $3q+5$. Their sum equals
$$
                         3k+4=2k+k+4 .
$$
This is impossible since $k\ge8$ is a power of two, so the right side has three nonzero binary digits.

At every step the summed prices can be chosen simultaneously. A doubled region uses its specified pair of disjoint routes. A shortcut uses just its one route and the intervening B arc. Distinct terminal junctions and private region interiors therefore give a simple physical cycle, proving the claim.

## 2. Binary choices

Use the binary bound of [Configurations](../parity/Configurations.md) as extended in [Passage, Section 4](../menus/Passage.md#4-virtual-stars-inside-uniform-projections). A single link with the choice of using it or not has order one. Two R links in a region allowing all subsets have order two. A triangle of three distinct terminals with zero or just one of its three links selected has order two. Its three endpoint coordinates each occur twice among its four states. If the mixed rule holds in every product state, the sum of these orders is at most $2t-2$. Indeed that proof uses only simplicity, absence of dyadic cycles in the selected graph, and degrees given by the active incidences. Our projections use just the free terminals, with $t\le n/3$.

## 3. Choosing the links

Take one free contact $u_i$ per free site of a clean path as in [MenuForest](MenuForest.md).

* For each paired row use every proper side as an R link. For each long row $N$ use the pair 7,8 and one of 15,16 or 16,17 with distinct ends. At least one such choice exists since 15 and 17 have price four. The cross, distinctness and simultaneous conditions are checked in the [local replay](check_menu_residues.py). These R links give $2N+n_1+2n_2$ units.
* Among VAAVV and DAXVV take sites 2,3 and 1,2 respectively whenever their contacts differ. Each such pair has E. Choose one representative per unordered terminal pair and call the number of representatives $P_5$. R links cannot be parallel to each other or to E, since $10+6$ would give a physical cycle of length sixteen. Within a doubled region the pairs have disjoint ends.
* For DAAD the pairs 1,3 and 1,4 and 2,4 have A, hence distinct ends. The consecutive pairs have B. Each DAAD gives one unit from an A link. When $u_2=u_3$, take a triangle on $u_1,u_2,u_4$ of A choices, giving the extra $D_m$. When $u_2\ne u_3$, the group may be offered for a further upgrade. If $u_1\ne u_2$ offer the B link on 1,2, using the A choices to 4 to complete a triangle. If $u_3\ne u_4$ offer the B link on 3,4, using the A choices to 1. At most one offer may be used per group.
* A separate AVXAD group can offer the B link on 4,5 when its ends differ. Using this adds one unit.

Discard offers parallel to an enhanced link. Let $r$ be the size of any forest of the remaining B offers, with at most one per group. A maximum such forest is allowed. Root each component and label an edge by the depth of its child modulo four. Delete the smallest color class across the entire forest. At least $\lceil 3r/4\rceil$ edges remain. Each resulting component has height at most three measured from its vertex of smallest original depth, and hence diameter at most six. Use its offers, adding one unit per retained edge. All product states now satisfy the two B restrictions and the no-parallel condition on B,E,R. This proves (1).

An elementary bound for $r$ comes from any spanning forest on the union of eligible B pairs. Pick one offering group per edge, then retain just one edge per repeated group. Since a group has at most two offers, at least half the spanning forest edges remain.

### Replay

~~~sh
python3 -B check_menu_residues.py | diff -u check_menu_residues.log -
cd ../Lean
lean ../projection/MenuResidues.lean | diff -u ../projection/MenuResidues.log -
~~~

The Python checks concern local prices and finite arithmetic. [Lean](MenuResidues.lean) verifies the indicated integer implications for the increment counts, intervals and budget. The mixed rule and the unbounded forest construction are written proofs.

## 4. Cost-one rows

The first four rows of [MenuForest, Section 5](MenuForest.md#5-cost-one-extensions) can be inserted with their stated units. They have the required R pairs and compatible prices by [the quotient check](check_menu_quotient.log). The fifth row may enter the representative pool for E on sites 4 and 5.

Additionally, include one A link per selected AAAVD, AVAAD, DAAVV, DAXVD or DVAAV, respectively at $(3,5),(3,5),(1,3),(1,5),(1,3)$. All these rows are compatible with (1). On DAAVV when contacts at 1,2,3 are distinct, both $(1,2)$ and $(2,3)$ have E. If neither duplicates a previously admitted enhanced pair, one can instead use the A and both E choices as a triangle, gaining one further unit. As always, carry out the B forest selection after fixing the enhanced links.
