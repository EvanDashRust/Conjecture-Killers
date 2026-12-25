# Pass 143 addendum — The high/low incidence graph is a cactus

**Conditional on the same old cubic one-defect quotient and exact catalogue as Passes 140–143. Not an unrestricted proof.** The exceptional root is excluded from the incidence graph. This addendum strengthens the previous C4-free incidence consequence to an absolute cycle-block classification and a new exact density certificate.

## 1. Only alternating hexagons can survive

Let B be the bipartite incidence graph whose left vertices are the high forest components T and whose right vertices are all ordinary low modules. The edge Tx denotes the unique connector from T to x, proved unique in Pass 143. A simple cycle in B of length 2k has k distinct high trees and k distinct low vertices. For each participating T take the unique path between its two attached high vertices (possibly a single high vertex). As the trees are disjoint, this gives a simple actual old-quotient cycle with l=k and h>=k.

There is no k=2 by Pass 143. For k=4 or 5, the exact short-return exclusions h>=4,l<=8 forbid it. For k>=6, the six-high weighted seed implies W<=-3, while W>=5h-3l>=2k, impossible. Therefore **every cycle of B has length exactly six**. In a six-cycle, h>=3 and l=3; h>=4 is impossible. Thus each high tree is crossed at exactly one actual high module, using two different ports of that module.

## 2. The unique narrow turns in an alternating six-cycle

The degree-specific antichain scan in [ShortMixedCycleScan.js](ShortMixedCycleScan.js) fixes the high and low degree multisets, then pins each individual raw menu and tests the minimum antichains of all remaining menus. This is exact: a pinned raw menu is compatible if and only if some actual retained sum avoids a dyadic length with it. The results in [ShortMixedCycleData.json](ShortMixedCycleData.json) include:
- h=2,l=3: only high (6,7) or (6,8), low (3,3,3); every low turn is {0}, hence each of those three ordinary low modules is the singleton S. The possible high menus are listed in the data, not inferred from interval hulls.
- h=3,l=3: only high (6,6,6), low (4,4,4). Every actual high turn is exactly {3,4,12,13,14,15}, every actual low turn is exactly {3,4}. Both singleton turn lists are pinned against the complete remaining degree-specific antichains.
- h=2,l=4: only high (6,6), (6,7), or (6,8), all four lows degree4 with exact turn {3,4}.
- h=3,l=4: no compatible choices.

Now rerun the full corrected ordered four-/five-/six-port signature enumeration, not merely the pooled menu list. The 36 four-port states have exactly ONE state containing the eligible low turn {3,4}; that state has order6, and exactly one unordered pair of ports has this turn. The 118 six-port states have exactly THREE states containing the eligible high turn {3,4,12,13,14,15}; all three have order18, and in each state exactly one unordered pair of ports has this turn. These counts were obtained by replaying the full signature construction again to degree6 and scanning each of the six/fifteen individual port pairs. [NarrowTurnsReplay.js](NarrowTurnsReplay.js) preserves the corrected underlying construction and extracts this profile (the wrapper syntax was checked; the underlying truncated construction and the profile scan were executed). Exact representative pair indices are in the JSON, only uniqueness is needed below.

So every alternating hexagon of B must use a low order-six four-port module at each right vertex and an actual high order-eighteen six-port module at each left crossing; at any such actual module, the pair of cycle connectors is uniquely specified by the full catalogue state.

## 3. Cactus and disjoint physical hexagon support

A theta consists of three internally disjoint paths with the same distinct endpoints. Because all cycles of B have length6, if a theta existed its three path lengths p,q,r would satisfy
```
p+q=p+r=q+r=6,
```
hence p=q=r=3. The endpoints are opposite bipartition classes. At the endpoint that is a low module, the three distinct first edges of the paths would have to form all three unordered pairs as turns on the three alternating hexagons. This contradicts the unique eligible port pair just proved. Thus B has no theta.

Any two distinct cycles sharing at least two vertices yield a theta: take a segment of one cycle outside the other, joining two distinct vertices of the other with no internal vertices on it, and the two arcs of the other cycle. Therefore distinct cycles of B share at most one vertex, i.e. B is a cactus (possibly disconnected, including isolated vertices). Each low vertex lies on at most one hexagon: two hexagons using it would use its same unique pair of connectors, sharing edges. At a high supervertex, different hexagons are possible, but they cannot cross the same actual high module of its tree, since that module's unique eligible pair would again force shared edges. Hence the hexagons use **pairwise disjoint actual high crossing modules and pairwise disjoint low modules**.

Let H be the number of ordinary high modules, C the number of their forest components, L the number of ordinary low modules, c the number of connected components of B (including isolates), z its number of hexagons, and r the number of high connectors to the omitted root. Let H18 count high six-port modules of order18 (including even those not having the special turn), and L6 count low four-port modules of order6. Then
```
3z <= H18,   3z <= L6.
```
By deleting one edge per cycle of the cactus we obtain a forest on the same components, so
```
|E(B)|=C+L-c+z.
```
On the other hand, summing the tree boundary identity over all high trees gives
```
|E(B)| = sum_high(b_i-2)+2C-r.
```
Combining:
```
sum_high(b_i-2) + C + c = L + z + r
                         <= L + min(H18,L6)/3 + r.
```
In the canonical rooted partition the exceptional root has at most two incident connectors, so r<=2. If H>0, then C+c>=2; if H=0 the following inequality is automatic. In either case,
```
sum_high 3(b_i-2) - H18 <= 3L.
```
For example, even if every high module is a six-port order18 module, this forces 11H<=3L, or high fraction <=3/14 among ordinary modules. In general the higher ports cost more than this: the coefficients on high six-port order18, other six-port, seven-port, eight-port, ten-port modules are respectively 11,12,15,18,24 per vertex, versus three per low vertex. This is substantially stronger than the degree-weighted forest cut bound alone. The identity with C,c,r,z holds without imposing r<=2.

## 4. Sharper exact mean-order and mean-port bounds

Reuse the ordinary-module weighted turn density gamma_X of Pass 142 (defined via fractional perfect matching on the actual port turn surpluses). Under its cubic 2-factor hypotheses, sum_X gamma_X <= -7. No new assumption on the physical cycles used in that argument is made here.

For each ordinary module define the integer charge
```
A'_X = -3                           if b_X<6,
       3(b_X-2) - 1_{b_X=6,n_X=18} if b_X>=6.
```
The cactus computation just proved sum_X A'_X<=0. The 34 exact degree/order minima of gamma in [PortDensityBounds.json](PortDensityBounds.json) certify the following integer inequalities (larger gamma only helps because its coefficient is positive):
```
2439 n_X <= 60360 + 405 gamma_X + 1694 A'_X,
575 b_X  <= 3166  + 4 gamma_X   +   85 A'_X.
```
The first inequality is tight at (b,n,gamma)=(4,22,-4),(7,35,-1),(10,64,136); the second at (5,15,-9),(8,30,-24),(10,64,136). Exact integer scan checked all 34 rows, with minimum slack zero, maximum slack 51624/1254 respectively and no violations. See [HighIncidenceDensityCheck.js](HighIncidenceDensityCheck.js).

Summing over m ordinary modules,
```
2439 sum_X n_X <= 60360m-2835,
575 sum_X b_X  <= 3166m-28.
```
Thus mean physical order is strictly below 60360/2439 ≈ **24.748**, and mean quotient port count strictly below 3166/575 ≈ **5.5061**. This improves the prior conditional means 28.262 and 6.506. The root is a separate bounded module as before.

## 5. Limits and next step

This is a strong restriction on the old high/low interface, not a proof that the old residual quotient contains a large qualifying truncated-degree core, nor a proof that contraction preserves unweighted cycle lengths. Low-low edges are not included in B and can form substantial additional structure. New square-produced module signatures could invalidate either the exact short-cycle menu classification or the unique-pair property. The next useful task is to exploit the cactus interface and the guaranteed predominance of ordinary low modules to force an actual obstruction or a large qualifying core, while preserving the physical root and exact turn lengths. The unrestricted Erdős problem remains open.
