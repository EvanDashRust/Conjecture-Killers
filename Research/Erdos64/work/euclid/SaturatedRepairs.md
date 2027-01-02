# A physical obstruction to every new bounded connector price

2 January 2027 UTC. **Constructive negative result at Level 4.** This attacks the idea that the phase dependencies in [Vivian 983–985](https://github.com/EvanDashRust/Conjecture-Killers/tree/701cf54a8a1764e18bca74e6587c1307f72394a6/Research/Erdos64/Vivian_Campaign_2026-12-25) plus a rich list of true arm lengths must force a permissible repair. The examples are actual simple dyadic-free graphs with disjoint arms. They have many degree-two sites **inside** the arms. No minimum comparison is applied to them.

## 1. Uniform construction at any specified price cap

Fix a finite simple dyadic-free core C with at least two distinct designated sites \(w_1,\ldots,w_t\). Write \(M_{ij}\) for **all** simple core path lengths between these sites. Take any integer cap \(B\ge |V(C)|+4\). There is a new hub x with one connected private arm to each gate. Open supports are disjoint, each contact incidence count is one and each open vertex has degree two or three. Each arm is through-complete. The resulting graph is dyadic-free. Put \(L_i\) for its actual x-to-gate prices.

For every integer \(-4\le d\le B\) one has
\[
 \begin{array}{ll}
   (d+L_i)\cap\{4,8,16,\ldots\}\ne\varnothing
                       & \text{for every i},\\[2pt]
   (d+L_i+L_j)\cap\{4,8,16,\ldots\}\ne\varnothing
                       & \text{if and only if }d\notin M_{ij}
                                             \quad(i<j).
 \end{array}                                                   \tag{1}
\]
The negative d values will record contractions, never negative physical edges. All pair exclusions in the second line can be realized at **one common dyadic**, by truly private arms. Different tests do not have to select the same price in a given arm.

The least arm price m is an arbitrarily large common power of two, and each arm contains \(m,m+1,m+2\). Its maximum p and ratio \(p/m\) can be made arbitrarily large, with at least \(p/9\) consecutive true prices up to rounding. The open order can be made \(\Omega(p^2)\). In particular forcing a consecutive pair, the direct power, the two neighboring phases after pruning both leaves, a fixed positive density of prices, and divergence of the detour ratio would not suffice for exclusion.

## 2. Menus at different powers

Use the following integer parameters:
\[
  s_i=32(B+5)(t+1+i),\quad m\ge 2^{14}(B+5)(t+1)
                   \text{ a power of two},\quad P=2m .
\]
At every i use a lowest interval \([m,m+2]\). At the single power P give arm i the solitary price \(P+s_i\), and give arm j for each \(i<j\) the individual prices
\[
                          P-s_i-d
           \quad(-4\le d\le B,\ d\notin M_{ij}).
\]
In arm i alone use the interval \([Q_i-B,Q_i+4]\), with \(Q_i=2^{i+1}m\). Choose a power \(U\ge 8Q_t\), as large as desired. In every arm use a padding group at \(U/2\) as specified in §3 and the top interval \([U,U+U/8]\). There are no other prices.

All prices at a level V are between \(0.98V\) and \(1.125V\) by the choice of m. Two prices from different levels plus a genuine core length lie strictly between the larger level and twice it. Indeed the lower price is at least m, the negative deviation at a larger level is at most \(s_t+B\ll m\), and the upper sum is at most \(1.125(1+1/2)V+B<2V\). At m, \(U/2\) or U, two same-level prices plus a positive core length are strictly above twice the level and below four times it. No two arms use the same \(Q_i\).

At P, two positive offsets cannot yield a power on adding a positive core price, and two negative offsets stay below \(2P\). With one key \(s_i\) and one negative offset \(-s_j-d\), equality to \(2P\) requires the joining length to be \(d+s_j-s_i\). Different keys are spaced more than \(2B+4\) apart. At the same key, equality is precisely the absent original price. No other dyadic is in range. This proves that the actual old cross-arm cycles are safe. It also proves the exclusion direction of (1). For its positive direction use the two matching P prices, and for its first line use \(Q_i-d\).

## 3. Literal unit-edge realization

For each arm use two disjoint paths with sites \(a_j,b_j\) at depth \(j+1\) from x and its gate respectively, \(j=0,\ldots,r-1\). Each outer contact meets just the first site on its side. Give level j a private cross path of length
\[
                                    L-2(j+1)
\]
for the desired solitary price L or interval bottom L. For an interval \([L,L+k]\) equip k mutually vertex-disjoint internal edges of this path with private triangle tips, keeping the original edges. Unit increments on the k different edges are independent. Use the stated order of the menus, with the P key first at its level, then the negative-offset prices individually. After the \(Q_i\) interval insert \(\lfloor U/100\rfloor\) identical cross paths in successive positions, each giving total through price \(U/2\). End with the top interval. The number of positions before padding is at most \(3+t(B+5)\). The length formula leaves room for every triangle, even on the final path. In particular all triangle endpoints are internal to their own cross path. No vertex in an arm interior has degree more than three.

Each two-edge cut between successive positions separates the two outer terminals on the **same** side. A simple through route entering a deeper part has to cross this cut once each way. In the outermost position it must either take the whole cross path immediately or use both leads to the next pair, since the contact vertices have just these options after the terminal edges. Repeating proves every through price uses exactly one cross path. Conversely every declared option occurs. All open sites are on through routes.

A simple cycle not using the two outer contacts is either a triangle or uses exactly two cross paths at positions \(j<k\). This follows by starting at the shallowest position touched and using the same two-edge cuts. If their corresponding through prices are u,v the cycle has length
\[
                                  u+v-4(j+1).
\]
At different power levels it is strictly between the larger power and twice it. If the earlier position precedes padding, \(4(j+1)\le4(3+t(B+5))\) is far smaller than the earlier price minus the possible negative deviation at the later level. If the earlier position is a padding position and the later one is at U, the subtraction is at most \(4(3+t(B+5)+U/100)<U/4\). At the repeated padding level the value is strictly between \(U/2\) and U. At P two negative offsets stay strictly below \(2P\) and above P. With the positive key first, its partner comes from an earlier gate index i than the key's index. The positive difference of the two keys exceeds \(B+8\), so even after the subtraction of eight at \(j=1\) the value is strictly above \(2P\) and below \(4P\). Other levels have only one position per arm.

Thus no arm has an internal dyadic. Any remaining cycle using an arm must use exactly two arms, through x, with a genuine C connector. This is precisely §2's check. The top interval alone gives cardinality at least \(p/9\), \(p=9U/8\). The padding positions contain \(\Omega(U^2)\) different degree-two sites. This proves the stated level of realizability.

## 4. All bounded core surgeries at once

Replace the exterior of a sublist of retained arms by any simple graph R of order at most \(B+1\), with x and distinct sites for their gates. No open arm site is in R. Keep each retained arm at its original site pair, allowing contraction of zero, one or both of its two original terminal leads into its new contacts. Write \(t_i\in\{0,1,2\}\) for this cost decrease. These lead operations preserve simplicity and leave the real menus \(L_i-t_i\). The resulting graph is dyadic-free **if and only if** all the following hold:

1. R itself is dyadic-free.
2. No retained gate is connected to x by an R path.
3. For every pair of retained gates, every R path between them of length d has \(d-t_i-t_j\in M_{ij}\).

Indeed any R-only violation is already a cycle. A simple x-to-gate R path closes the single retained arm by (1), using \(d-t_i\). In its absence any connecting path between retained gates avoids x and (1) applies with \(d-t_i-t_j\). In the converse direction a cycle using a retained arm can use one or two such arms only, since they all meet at x. With two, when the effective cost belongs to \(M_{ij}\), the original price was already safe. Thus this test is simultaneous over an **entire family** of smaller core graphs of the stated size, including repairs by an arbitrary matching or a fresh bounded tree at removed gates. It makes no assertion that a novel core price in an arbitrary real minimum must in fact cause a dyadic. That is exactly what these particular menus can enforce.

## 5. Blocking every joint hub phase

For example let C be a cycle of any nonpower order \(n\ge9\) with one distinguished site q and the other \(n-1\) sites as W. There are no direct x neighbors in C. This gives a 2-connected graph with \(\deg x=n-1\), \(\deg q=2\), all gates cubic, all ordinary open sites of degree two or three and one genuine common defect block in the deletion of x. Here “defect block” refers to the block containing q, **not** a one-defect assumption on the whole graph.

Use any combination at W of retaining an original arm, contracting one or both leads, shortening to the unit edge or folding its gate into x. In an admissible comparison q must still have degree at least two and all surviving gates degree at least three. If there is a retained arm and any fold or shortcut, R connects x to a retained gate by connectedness of the original cycle after these core identifications. This is impossible by §4. If all arms remain but any lead is contracted, take a core edge from such a gate to another gate. The effective cost is at most zero, absent in the original core menu. Again (1) gives a real dyadic.

If no arm remains, a mix of folds and shortcuts has an adjacency along the connected gate path between a folded and a shortcut gate. The shortcut gate loses an incidence on simplification and cannot be full. With all folds q has degree at most one, and with all shortcuts three consecutive gates give an actual four-cycle through x. The original graph therefore withstands all these tests, even without using the open-site degree losses to explain **why an edit is rejected**.

This includes the joint Horn tests of [HubClosure](HubClosure.md). The artificial model deliberately fails the full-star condition and does not automatically withstand different edits inside its open arms. In a true comparison, any degree-valid surgery satisfying the three menu-preserving properties of §4 would be fatal whenever it reduced the order. Those properties are a useful target for a surgery independent of the internal menus. A phase contradiction based solely on density, large price ratios, power offers and these exterior edits would wrongly eliminate this family.
