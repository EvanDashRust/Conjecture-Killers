# Pass 193 — lower bound 24 for the two-defect minimum, and equality constraints at a three-edge bipartizing cut

December 26, 2026 UTC. Unrestricted Erdős #64 remains open. We study the separate auxiliary minimum M introduced on the principal branch in [two_defect_hubs.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/61f0cc3dc01fd41b69076c52648a1cc84c64a63d/Research/Erdos64/work/astra63/two_defect_hubs.md) and its new [incidence packing inequality](https://github.com/EvanDashRust/Conjecture-Killers/blob/61f0cc3dc01fd41b69076c52648a1cc84c64a63d/Research/Erdos64/work/astra63/incidence_packing.md). Excluding finite M would prove the conjecture; exhibiting a graph with two bivalents alone would not disprove it. This pass gives a dedicated finite lower-bound search at M, removes a size-dependent obstacle in the two-free argument, and gives new Hall and parity restrictions at equality. No graph Lean certification.

## 1. Structure of the actual two-defect minimum

Let M denote the least order of a nonempty finite simple dyadic-free graph G of minimum degree two or more with at most two bivalents (infinity if none). Choose a graph attaining M with fewest edges. If it exists, it is connected. It must have exactly two bivalents q,r: if there are none delete one edge (at most two newly bivalent sites, same order fewer edges), and if there is just one delete it (at most two sites become bivalent, and a smaller graph remains).

The graph is 2-connected. If a cutvertex v exists, choose one component C of G-v containing at most one of the two defects. Retain C and v with all its C incidences; all C vertices keep their original degrees. If v has retained degree at least two, this is a smaller graph with at most two bivalents. If v is a leaf, delete it, which either creates at most one additional bivalent or makes its neighbor a leaf (if that neighbor was the sole defect in C). In the latter case prune that neighbor as well; its other neighbor originally had degree at least three and loses at most one incidence. The remaining graph is nonempty, qualifying and smaller. This contradicts M. No 3-connectivity of G itself is asserted.

The defects cannot be adjacent. If q,r are adjacent and their remaining neighbors coincide, that common neighbor is a cutvertex unless the graph is a triangle, which has three bivalents. Otherwise delete q,r and leave at most two bivalent neighbors, again smaller. Each neighbor of a defect is cubic: deleting one defect leaves the other intact, and with a high neighbor at most one further bivalent appears. High vertices are independent by deleting an edge between two degree≥4 sites, preserving the minimum order and decreasing edge count.

We shall use a small-order comparison valid at M: a nonempty connected full-degree interior with at most two exterior contacts cannot have total order below M. Retain the interior and its contacts, without edges between the contacts, and prune leaf contacts. With two contacts of degree one and the same interior neighbor, removing both may leave that neighbor a leaf; prune it too. There was at least a third incidence at the shared neighbor (its original degree≥3), so the remaining graph is nonempty and at most one more site becomes bivalent. With distinct leaf neighbors there are at most two new defects. Zero, one, and two nonleaf contacts also give an immediate at-most-two-bivalent contradiction. This is the principal two-defect comparison, checked here for the use below.

**The cap G+qr is 3-connected.** It is 2-connected by what was just proved, and q,r are not adjacent in G. If a pair separates the capped graph, the surviving old roots are together because the cap joins them; some component misses both original roots. Its full-degree interior retains every actual incidence when kept with the two separating contacts. The cap is not used in the interior. It has smaller total order than G since another open component exists, contradicting the two-contact comparison. Thus no such pair exists. This yields a precise target for a finite search at M, not at an arbitrary graph with two defects: both physical root degrees exactly two, other degrees at least three, no high-high or root-high edge, and capped graph 3-connected.

## 2. Dedicated order-23 search at M

Assume M≤23. With q,r as the poles of the cap, choose a longest physical q,r path with price b. Then b≤22 and b≥2 (nonadjacent poles). Start the search at this path with virtual cap. The cap-completed partial graph is 2-connected throughout. A missing old incidence is a chord; a new component of the 3-connected target cap has at least three distinct old feet, yielding a positive-arm tripod with one foot at the selected deficient site and two further feet. This is the same exhaustive physical-extension reduction used for ordinary links in Passes 191–192; the order cutoff here is **explicitly the contrary target order M≤23**, not a storage cutoff.

Maintain exact degrees two at the poles, at least three elsewhere. If a known high vertex touches a high vertex or a pole, reject. If a degree-three nonpole touches a known high site or a pole, it is saturated (proved above); the physical poles are saturated at degree two. A saturated site cannot receive a new incidence. At a deficient site with two capped neighbors, use the exact singleton repair restriction from Pass 192. A fully saturated component with at most two cap contacts and with some old site outside it and its boundary is a valid frozen-component rejection by target 3-connectivity.

Each tested ear must avoid exceeding the prescribed longest terminal path b and avoid closing a 4-, 8- or 16-cycle; there is no possible 32-cycle at order≤23. For each pair of tripod feet check these restrictions on its actual pair passage, then test the total number of newly introduced sites. A chord adds zero sites; a tripod of arm lengths x,y,z adds x+y+z−2. A branch whose daughter would exceed 23 is outside this contrary target. Any all-required-degrees candidate inside the order bound must stop the search and report the graph, not count as a closed branch. Completed empty frontiers exclude the specified row without a hidden size limit.

### A budget-aware exact ear mask

For a partial graph of order n, set \(L=\min(b,24-n)\). Every feasible tripod under order bound 23 has each pair passage at most L: the full arm sum is at most \(23-n+2\), and the third positive arm is at least one. Chords cost one edge, covered by L≥1. Thus values above L can be omitted in the ear masks **before** enumerating every arm triple. When n=23 only chord moves remain. This avoids millions of enumerated over-budget arm candidates.

A second speed improvement for this bounded search is to test old cycle distances first, before the more expensive compulsory terminal jump. Initialize the length mask for 1…L, delete a unit duplicate/cap, and traverse simple old paths between proposed feet, deleting values closing 4/8/16; stop if none survive. Only then enumerate old simple root-terminal paths using a compulsory jump between the feet. At each completed jumped path, reduce the mask to those lengths fitting the b cap. If it empties, further jumps are unnecessary. A nonempty mask after the jump scan is exact. This reverses the previous test order, prunes earlier, and uses the small order budget as an exact bound, not a heuristic. On samples compare literally with the preexisting unbounded-order ear mask intersected with 1…L.

The resumed search is a literal DFS stack of partial adjacency records, with exact invariant calls+pending=1+chords+tripods. The checkpoint code never treats a time cap as closure.

### Result of the complete order-bounded enumeration

All rows b=2,…,22 completed. Total 237,767 visited nodes, max stored order 23 as required by the explicit contrary bound, and 73,875 sampled budgeted-mask comparisons against the old exact mask, all agree. Rows19 and20 resumed from exact saved stacks; b18,19 used the original masks with total-order filtering and b20 continued with budgeted masks (same result under the checked intersection). All other rows used the budgeted version. Final rows:

| b | Calls | Chords/tripods eventually exhausted? |
|---:|---:|---|
| 18 | 39,494 | yes |
| 19 | 48,280 | yes |
| 20 | 47,361 | yes |
| 21 | 28,674 | yes |
| 22 | 15,515 | yes |

No candidate with all degrees met, no unaccounted branch, no pending state. Thus **M is at least 24**, or infinity. This is a dedicated two-defect result; it does not rely on the preceding principal ordinary-link lower 20, since all b=2…22 were exhausted directly within the order bound and the cap3connectivity reduction here is at M. It independently supplies the numerical hypothesis needed in the principal arbitrary-degree maximum-cut calculation. It is finite computer-assisted, not a general exclusion of M.

`TwoDefectOrder23Search.js` contains the exact mask and checkpoint engine. Use mode "two" and b=2…22. All rows in the receipt are final closed rows; the original interrupted checkpoints and exact continuation stats are archived separately.

## 3. Common-neighbor clique number four and two-free comparisons

In a bipartite square- and octagon-free graph with every row of degree at most three, make the simple graph of columns adjacent when they have a common row. Square exclusion means a pair has at most one common row. Then this graph has clique number at most **four**, and the bound is sharp.

Proof. Suppose five columns form a clique. If no row contains three of these, any four of the five give four distinct rows on a four-cycle of column contacts, lifting to a literal 8-cycle. Otherwise take a triple a,b,c in one row R and let d,e be the other two columns. Their common row can contain at most one of a,b,c. Choose two of a,b,c, say x,y, outside that possible third site of the d,e row. The four column pairs x-d, d-y, y-e, e-x use four distinct rows: no repeated row with two of a,b,c (would give a common pair with R, a square), no repeated row with d,e and x or y by choice, and a repeated row between disjoint pairs would require row degree four. This gives a physical 8-cycle, contradiction. The four-column system with one triple row \(\{a,b,c\}\) and the three pair rows \(\{a,d\},\{b,d\},\{c,d\}\) has no square/octet, showing sharpness.

Hence any set of at least five columns contains two with no common row. This simple argument improves the numerical pigeonhole hypothesis in the principal [two-free comparison (8)](https://github.com/EvanDashRust/Conjecture-Killers/blob/61f0cc3dc01fd41b69076c52648a1cc84c64a63d/Research/Erdos64/work/astra63/incidence_packing.md#a-second-bound-insensitive-to-high-degrees). It holds after *any* valid row trimming to degree ≤3, preserving both cycle exclusions. In particular the two-free inequality \(e\le v+2(u-2)\) is available whenever \(u\ge5\), \(u<M\) and the other hypotheses of that comparison hold. There is no need to bound \(\binom u2\) by the total number of row pairs.

### Application at a maximum cut

For the actual auxiliary minimum M choose a maximum cut with b monochromatic edges. Write u,v for part sizes, and \(d_U,d_V\) for sums of crossing degree deficits below three on the two sides. No zero crossing degree at a maximum cut by a single-site flip. The original two bivalents contribute two deficits and deleted incidences at most \(2b\), so \(d_U+d_V\le2b+2\).

With \(b\le3\), the one-free principal inequality in both orientations gives \(d_V\ge2(v-u)+2\) and \(d_U\ge2(u-v)+2\), hence \(|v-u|\le3\). Since \(M\ge24\) by the dedicated search, both sides have at least ten vertices. Apply the new clique observation to the crossing graph after row trimming in either orientation. The two-free inequalities give
\[
d_V\ge 2(v-u)+4,\qquad d_U\ge 2(u-v)+4.
\]
Thus \(d_U+d_V\ge8\), so b cannot be below three. If b=3, equality holds everywhere:
\[
     d_U+d_V=8,\quad d_V=4+2(v-u),\quad d_U=4+2(u-v),\quad |u-v|\le2.
\]
In particular the proof would also work whenever \(M\ge21\): the clique condition is much weaker than the old binomial count. We used the independently verified stronger lower bound above.

For every orientation and every choice of row trimming, every column must have degree at least two. Indeed one can free two *other* disjoint-neighbor columns (the remaining set has at least five). In the degree-count proof of equality, a nonfree column of degree zero or one supplies no quadratic term, reducing the possible total degree strictly below the number of variables; impossible. The equality of crossing deficits also implies no high original site has a monochromatic incidence, since it would waste an incidence in the upper bound \(d_U+d_V\le2b+2\). High sites are independent. Every neighbor of a high row is cubic of crossing degree three (otherwise omit its incidence in a trim, obtaining a column below two). No two high rows can share a neighbor, since trimming both to omit that incidence would likewise create a column below two. These reproduce the principal high-degree restrictions without needing its older cardinality comparison. Next we extract additional constraints from the equality itself.

## 4. Equality gives an odd capacitated assignment for every choice of free pair

Fix a row trimming at the b=3 extremal maximum cut. Write \(d_i\) for the retained degree of column i. Let F be two free columns with no common row. Equality gives \(e=v+2(u-2)\), where v is the row count and u the column count.

In the binary-field polynomial proof of the two-free inequality the sum over all incidence assignments of the product of one plus each constraint polynomial is one (only the all-zero input solves the constraints). Total degree now equals exactly e. Hence the coefficient of the monomial using all e variables once is one. To contribute to it, select exactly one incidence variable from each linear row factor, and two distinct variables from each quadratic nonfree-column factor. All e variables must occur once, not twice: at total degree e a repeated factor would leave another variable absent. Free columns have no column factor. This is precisely the parity of actual assignments in which each row chooses one incident column, with the following quotas:
\[
                  q_i=d_i-2 \quad (i\notin F),\qquad
                  q_i=d_i   \quad (i\in F).                       \tag{Q}
\]
In particular the number of such row assignments is odd for **every** valid free pair and every trimming. Degree-one rows are allowed; they have exactly one choice. This is not an assumption that a particular orientation is unique.

The equivalent Hall inequalities are useful. For any column set T whose complement contains two freeable columns, choose F in that complement. Every row all of whose neighbors lie in T must be assigned somewhere in T. Hence
\[
        \#\{\text{rows with all neighbors in }T\}
              \ \le\ \sum_{i\in T}(d_i-2).                       \tag{H}
\]
By the clique lemma this applies whenever \(|U\setminus T|\ge5\). The dual version is \(|N(S)|\ge\sum_{i\in S}(d_i-2)+4\) for any S containing a freeable pair. These are actual necessary constraints at every trim, not new degree-comparison hypotheses.

### Local consequences for high rows in the untrimmed maximum cut

Call a column clean if its crossing degree is at least three and it is not adjacent to any high row. Any nonclean column is either already of crossing degree two, or a cubic column adjacent to a unique high row (as above). In the latter case omitting its high-row incidence in a trim makes it degree two.

Every ordinary row (one not high) must have at least one clean neighbor. Otherwise omit the high-row incidences of all its nonclean neighbors where needed; different such columns involve different high rows, since two common neighbors of this ordinary row and a high row would form a square. These omissions are therefore feasible independently. All its neighbors become degree-two columns. Take T as these ≤3 columns; its complement contains ≥5, so (H) gives zero on the right while containing the row on the left, impossible.

Further suppose two ordinary rows have the same **unique clean neighbor w of degree three** (in the crossing graph). They cannot overlap in any other column, by square exclusion. If all their remaining nonclean neighbors can simultaneously be made degree two, let T be the union of the at most five neighbor columns. Clean w retains degree three in every trim and its quota off the free pair is one. Every other quota in T is zero. Its complement contains at least five columns since u≥10. Two contained rows violate (H). Thus the simultaneous omissions must be blocked: there must be a degree-four high row incident to a nonclean column of each of the two ordinary rows, two distinct spokes that cannot both be omitted when trimming the high row to three. Each ordinary row can demand at most one omission at any particular high row by square exclusion, so no higher-degree high row can obstruct these two desired omissions. Original degree-two neighbors require none.

This is a new restriction on the arrangement of high neighbors, stronger than their mere disjointness. It does not eliminate all high sites. It specifies the high-degree-four configurations that must be retained when attempting to rule out the b=3 regime.

### Pair-quota parity across a single high row

Fix one high row h of degree d≥4 in this untrimmed equality situation. Its neighbors are distinct cubic columns \(W\); other high rows have no neighbor in W. The two non-h row neighbors of each W column are distinct across all W columns by square exclusion, so \(2d\le v-1\). Consequently
\[
 |U\setminus W|\ge u-\lfloor(v-1)/2\rfloor\ge\lfloor u/2\rfloor\ge5,
\]
using |u−v|≤2. Fix all other high-row trims. Choose two freeable columns outside W (clique lemma). Keep that free pair for every choice of three retained incidences at h; whether it is freeable is independent of trimming h because neither free column is adjacent to h.

In assignments of all rows except h, demand their ordinary prescribed quotas on columns outside W and allow the W columns exactly one choice at a selected pair i,j, zero at all others. Let \(w_{ij}\in\mathbb F_2\) be the parity of those assignments. These parities do not depend on the trim of h. When the retained triple at h is \(\{i,j,k\}\), exactly those three W columns have degree three, the others degree two. Their quotas (Q) are one or zero. Row h must choose one of the retained triple, leaving the other two to be chosen once among the outside rows. Therefore the odd-assignment identity for every triple implies
\[
                     w_{ij}+w_{ik}+w_{jk}=1
                     \qquad\text{in }\mathbb F_2.                \tag{P}
\]
The solutions have the explicit form
\[
                         w_{ij}=1+x_i+x_j ,
\]
where x labels the W columns by two classes (unique up to simultaneous bit flip). To see this, fix one reference column a, put \(x_a=0\), \(x_i=1+w_{ai}\), and use (P) at a,i,j. Thus a pair of those neighbors has odd outside-assignment count exactly when the two belong to the same class. This is an algebraic **phase rigidity for every high row and fixed exterior trim/free pair**, not a bound on physical path residues. It may aid the b=3 high-degree case.

For example if the two free columns together force both outside rows of some W column to choose the free columns, that W column cannot be used in the outside assignment, so \(w_{ij}=0\) for every j≠i and its class is a singleton. Blocking two W columns in that way by the same pair of free columns would produce an 8-cycle (two distinct W columns and the two free columns, with four distinct intervening rows), so that immediate contradiction is itself forbidden. Further globally compatible choices of free pairs or trims will be needed to eliminate the high sites; no such elimination is asserted.

`IncidenceCliqueHallControl.js` checks all 26 triangle-packing designs of a clique on five columns, all force a literal 8-cycle; the clique-four example is sharp. For 700 small square-free equality incidence arrays, 973 disjoint-free pairs, compare parity of literal projection inputs against literal row assignments (43,552 projection inputs and 972 feasible row assignments). All agree; 972 unique-zero examples and 5,464 relevant Hall tests. Independently exhaust symmetric binary pair tables on three through five sites; all 28 solutions of the triangle equations have the claimed two-class form. These are arithmetic/topological controls, not a proof that a graph attaining M exists.

## 5. Resumed ordinary and carving-width searches

Cubic ordinary b21 continued the Pass 192 literal pending stack from 59,840 to 127,104 calls, 102,925 closed leaves, 2,446 pending graphs (time cap). General b20 continued from 66,432 to 105,472 calls, 79,415 leaves, 2,492 pending. Neither closed, and no qualifying candidate was encountered. Both exact latest checkpoints are archived with the same split-mask engine. The cubic ordinary lower bound remains 21 from Pass 192; the general ordinary lower bound remains 20 from the principal original rows. The two-defect M search in Section 2 instead has an explicit order bound, so does not claim either unbounded row has been closed.

Cubic carving-width-six continued from 26,255 to 26,449 states, cursor4,775→4,919, 194 new. 65,739 exact literal count audits, no empty state, time cap, same 5,058 verified contextual retirements. General width-six frontier 53,221. All work is archived; unrestricted conjecture remains open.
