# Pass 143 — Exact high-cycle antichains and simple high-tree compression

**Status: conditional structural progress, not a solution of Erdős #64.** This pass uses the old, corrected ordinary 3-, 4-, 5-, 6-, 7-, 8-, and 10-port catalogue of Passes 140–142, after the q-free parallel/triangle grammar and before any additional square-generated types. Its hypothesis is the same cubic one-defect physical quotient as in those passes. The exceptional root is omitted from all cycle claims. The underlying catalogue is a computational premise; the calculation below is a reproducible exact combinatorial consequence, not a Lean certification. No general high-degree or arbitrary-square closure is implied.

## 1. Exact antichain recursion

For a turn menu S of internal simple path lengths, let A = S+1, charging one real intermodule edge per crossed module. If a simple quotient cycle crosses distinct modules, any choice in the sum of their A's lifts to a physical simple cycle of exactly that length. Since internal copies are disjoint, no simultaneous disjoint-path assumption is needed beyond the individual turn menus for this particular cycle.

For a finite family F of length masks, keep only distinct inclusion-minimal members. For all X in F, a retained member is contained in X. For two families, inclusion is preserved by Minkowski addition, so
```
Min(F+G) = Min(Min(F)+Min(G)).
```
Every retained mask remains an actual sum of chosen menus. Thus the antichain supports are exact for universal containment of a dyadic length, and for lower bounds on a property monotone under inclusion (e.g. existence of a contiguous interval of width at least 13 and margin at least a specified value). Crucially, do not discard a partial sum for containing a power: subsequent positive shifts can erase that length.

Using `CorrectedTurnMenus.json`, the singleton antichain sizes by port count 3,4,5,6,7,8,10 are 4,10,17,18,41,17,11. Pooling port counts 6/7/8/10 ("high") gives 46 masks, pooling 3/4/5 ("low") gives 17. Exact source, output and replay:
- [HighCycleAntichains.js](HighCycleAntichains.js)
- [HighCycleAntichains.json](HighCycleAntichains.json)
- [CorrectedTurnMenus.json](CorrectedTurnMenus.json)

The replay uses arbitrary-precision integer masks, not floating-point interval approximations; the full result includes the count-vector tables, the pooled bounds, and the cycle scan.

## 2. Six-high seed pays the full weighted margin

Define m(A)=max(A)-2min(A). The exact minimum of m by port count is
```
i       3   4   5   6   7   8  10
g_i    -1  -3  -1   5   7  10  28
gap_i   1   6   6  13  14   8   7
```
where gap_i is the maximum gap of consecutive elements (zero for singleton).

If a contiguous interval [a,b] with b-a >=13 is contained in a sum mask, adding any A from the catalogue gives the full interval [a+min A,b+max A], because successive shifted intervals overlap or are adjacent (all gaps <=14). Its margin b-2a increases by m(A), at least g_i.

For each high degree-count vector c=(c6,c7,c8,c10), define G(c)=5c6+7c7+10c8+28c10. Compute the antichain of masks indexed by c, adding one menu from any fixed nonzero coordinate. For a retained mask, maximize b-2a over its contiguous runs [a,b] of width >=13; take the minimum over retained masks. Call this M(c) (minus infinity if a mask has no such run).

**Exact calculation:** for every one of the 84 vectors with sum c=6, M(c)=G(c), and the smallest across masks of the largest contiguous-run width is at least 63. There are 1,984 retained masks in these 84 separate count-vector antichains. The four- and five-high tables give:
- For sum c=4: M(c)=G(c), except c7=c10=0, when M(c)=G(c)-6c6.
- For sum c=5: M(c)=G(c), except c7=c10=0, when M(c)=G(c)+min(0,9-6c6).
- For sum c=2 with c10>=1, M(c)=G(c).

The tables for all smaller vectors, including those without a qualifying run, are in the JSON. Each of the displayed equalities is checked by the replay.

For any simple quotient cycle C of length at least 5, let h_i and l_i count high and low modules of port count i respectively. Write
```
W(C) = 5h6+7h7+10h8+28h10 - l3-3l4-l5.
```
If C contains at least six high modules, select any six as a seed and append every other menu. The resulting full interval has margin at least W(C). The same applies if it has at least two high modules including one 10-port, or four/five high modules with a zero-deficit seed in the table. A contiguous integer interval [a,b], a>=3, with b>=2a-2 contains a power of two >=4 (the next power above a is at most 2a-2 unless a itself is a power). Here a>=|C|. Thus avoidance implies the stronger necessary condition
```
W(C) <= -3
```
whenever such a seed exists. In particular for h>=6, the previous Pass 142 bound 5h-l3-3l4-l5<=23 is strengthened to **5h-l3-3l4-l5<=-3**, with further gains for 7/8/10 ports.

For the remaining cycles with h<=5, the same argument gives W(C)<=G(c)-M(c)-3 whenever M(c) is finite. Always W(C)<=G(c)-(|C|-h). Maximizing the minimum of these two bounds over the finite vector table (or using the universal -3 bound for h>=6) gives W(C)<=24 for all |C|>=5, W(C)<=0 for |C|>=40, and W(C)<=-3 for |C|>=48. For lengths greater than 50 these bounds persist by monotonicity of G(c)-(|C|-h) for all h<=5. The computed upper bounds are 1 at length 39, 0 at 40–45, -1 at 46, -2 at 47, -3 from 48. These are universal bounds, not claims that the extremal patterns are physically realizable cycles.

## 3. Exact small-return exclusions, beyond the interval bound

Pool all high and all low menus respectively, without tracking individual port counts. Recurse separately on their Minkowski-sum antichains. For h=1,...,10 the high-antichain sizes are
```
46 47 29 39 49 59 69 79 89 99.
```
For each h and l, test every pair of retained pooled masks for a dyadic member in their Minkowski sum. A zero avoiding-pair count certifies all physical menu choices for that count pair. Powers are enumerated through the largest possible total length in the scan. The output covers h=1,...,10 and l=0,...,16. Combined with the six-high weight bound for larger h, it gives the following necessary low-count bounds for every simple quotient cycle in the indicated ranges:
```
number h of high modules    necessary number l of low modules
h >= 4                      l >= 9
h >= 5                      l >= 14
h >= 6                      l >= 15
h >= 7                      l >= 16
h >= 8                      l >= 17
```
For example the h=4 masks give zero avoiding pairs at l=0,...,8 and four at l=9. For h>=5 and l<=13, check h=5,...,8 directly; h>=9 is forbidden by 5h-3l>=6. The other rows follow by the same exact scan for h through 10 and 5h-3l>=-2 for larger h. Also h>=2 with l=1 or 2 is forbidden (scan h=2,3 and use the first row for h>=4). Some scanned counts would not form a simple cycle of length at least 3; these harmless arithmetic checks are not graph assertions.

## 4. Structural consequence: high-tree compression has no duplicate contacts

Let Q0 be the quotient with the exceptional root omitted. Its old-module high subgraph is a forest by Pass 142. For a component T of that forest, every edge from T to an ordinary low vertex has a different low endpoint. Indeed, if a low vertex were adjacent to two distinct high vertices of T, the unique tree path between those endpoints and the two incident edges would form a simple cycle with h>=2 and l=1, excluded above. Two physical quotient edges to the same high vertex are already excluded by q-free simplicity. Thus the boundary map into the low vertices is injective.

The set N(T) of these low neighbors is independent in the low-induced graph. If two of them are adjacent, their attachments at the same high vertex make a triangle, already excluded; attachments at different high vertices make a cycle with h>=2,l=2, excluded by the scan.

Contract each high component T to one supervertex, retaining the low vertices. The resulting root-avoiding graph is **simple and triangle-free**: high supervertices are independent, each low vertex has at most one edge to each high component, and triangles through a high supervertex would contradict N(T) independence. A 4-cycle with two high supervertices is impossible as well: its two distinct tree paths (each may be a single high vertex) lift to a simple old quotient cycle with h>=2,l=2. This also shows that the bipartite incidence graph between high trees and low vertices is C4-free. An alternating 6-cycle of three high supervertices and three low vertices can lift only with exactly three high vertices, since h>=4,l=3 is excluded. In that case the two contacts of each participating high component are at the same high vertex. These are statements about actual simple quotient cycles, not arbitrary closed walks.

If t=|T| and r_T counts edges from T to the exceptional root in the original quotient, its distinct low boundary size is
```
B_T = sum_{v in T} b_v - 2(t-1) - r_T >= 4t+2-r_T.
```
Consequently if L is the number of ordinary low vertices,
```
sum_T binom(B_T,2) <= binom(L,2).
```
Any two distinct low vertices can occur in at most one such boundary set, by C4-freeness of the incidence graph. Root contacts are deliberately subtracted and the argument makes no assumption on how the exceptional root attaches.

Finally, for two low neighbors x,y of the same T, let their high attachments be u,v. If a simple low-only path from x to y uses l low vertices, it closes with the unique high tree path, having h=dist_T(u,v)+1 high vertices. Therefore:
- If the low-induced graph distance dist_L(x,y)<=7, then dist_T(u,v)<=2.
- If dist_T(u,v)>=4, then dist_L(x,y)>=13 (or no such path).
- If dist_T(u,v)>=5, then dist_L(x,y)>=14; the next two thresholds are >=15 for high distance >=6 and >=16 for high distance >=7.

In particular any set of low vertices at pairwise low-graph distance <=7, all attached to T, has its high attachments within a single radius-one tree ball: their pairwise tree distances are at most two, and a tree subset of diameter at most two has a center vertex at distance at most one from each. This metric constraint is independent of the size of T.

## Remaining obligation

The high-tree compression is not an operation known to preserve dyadic-freeness in the ordinary unweighted compressed graph. Physical cycle lengths still depend on the actual internal turn menus and tree paths. Neither a bound on the sizes of high components nor a guaranteed large qualifying core follows from these packing and metric inequalities alone. New square-generated module signatures are not covered by this old-catalogue calculation. The next step is to exploit the disjoint low contacts and restricted low-return geometry to obtain actual structural supply, or to extend the catalogue; an unrestricted proof has not been established.
