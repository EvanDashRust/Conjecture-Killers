# Many occupied hub names from true slot choices on regular switch paths

30 December 2026 UTC. Written consequence of [occupied return entropy](occupied_switch_hubs.md), the [joint donor construction](donor_trim.md) and the fresh comparisons at the one-defect order N. We use only one chosen occurrence of an arm in a physical test. Its donor copies do not occur in that test.

## 1. The setting and conclusion

Take the switch path and t different regular positions of [occupied switch hubs](occupied_switch_hubs.md#1-statement), with regularity constant A, midpoint length L, and \(t\ge\delta(1+L)\) for fixed \(\delta>0\). At each position take a private arm to one of h prescribed vertices Y, allowing repeated and occupied vertices in Y. Assume the same privacy for the **whole supports** of the arms: they miss all switch supports except at their own start and end, miss all other labels, and meet one another only at a common end. The starts are outside Y.

Use arms each made of at most G genuine logical steps in a specified simple path, with all physical slots available independently. Here G can vary. A direct logical edge has \(G=1\). Write p for an upper bound on all their physical maxima and
\[
                               u=\frac{1+L}{h+1}.
\]
Assume an unbounded sequence strictly below N, so \(N=\infty\), or that the separate donor comparisons below fit strictly below N. The ambient graph avoids simple dyadic cycles.

The following bounds hold, with constants depending on A, the density and the fixed donor:
\[
                 \log_2\!\left(2+\frac{u}{G+1}\right)
                         \le C \log_2\!\left(2+\frac p u\right).       \tag{1}
\]
Consequently if \(G\le u^{1-\epsilon}\) for fixed \(\epsilon>0\) and \(u\to\infty\), some arms need prices at least \(u^{1+c}\), for fixed \(c>0\). Indeed this is necessary on a positive fraction of the arms by reapplying the bound after discarding a small fraction, with h still an upper bound. If \(L=\Theta(M)\) and \(p\le M\log^{O(1)}(2M)\) as for simple paths in a [qualified opening](clipped_routes.md), then for fixed G
\[
                             h\ge M^{c'}
\]
eventually for some \(c'>0\). This conclusion also holds for the indicated sublinear power bound on G in u. No inference of linear h from this result alone is intended.

## 2. The scale tests

All sufficiently short minimum prices can first be discarded. More precisely, choose \(c_0>0\) sufficiently small depending only on A and \(\delta\). There are fewer than \(t/2\) arms with minimum below \(c_0 u\). Otherwise retain these arms at their individual minima and apply [the occupied estimate](occupied_switch_hubs.md), with the longest retained price per label as its bound. Their summed bill is at most \(h c_0 u\le c_0(1+L)\), impossible. The same proof works if the admissible h count is an overestimate. We may suppose \(u/(G+1)\) is large compared with \(1/c_0\); otherwise (1) is trivial with an enlarged constant.

At each remaining site x write \(A_x\) for its actual arm menu. For every integer \(s\ge\max(3,G)\) there is a price in \(A_x\) of the form
\[
                    Q-r,\qquad Q\text{ dyadic},\qquad
                                    s\le r\le v s,                  \tag{2}
\]
where v is the order of a single fixed ordinary donor. In fact expose the arm as k actual ordinary raw terms plus b units with \(b-k\le G\). There is a nonbare term, since an all-bare arm costs at most G. Form a fresh ring of these k terms and s copies of the donor, choosing \(\min(b,k)+s\) ordinary joins and identifying the other pairs of successive poles. There are at least three terms, each with two distinct poles; every site is full. The order needed is
\[
               \sum_{\nu=1}^k(|V(B_\nu)|-1)+\min(b,k)+s v ,
\]
where the \(B_\nu\) are the arm's raw constituents. This is the individual license in the statement. A forced dyadic traverses every term, so \(r=\sum_{j=1}^s(1+l_j)-(b-k)_+\) for donor lengths \(l_j\ge1\), \(1+l_j\le v\). Thus (2) holds without selecting the same prices at different s.

Use scales with \(s\le u\). All Q then belong to \([c_0 u,p+v u]\). A color specifies Q and the parity of the arm price plus the path's lower-price phase at x. The number q of possible colors is at most \(C_1\log_2(2+p/u)\). At scale s define \(X_c(s)\) to contain a retained x if that color c occurs there for **any** offer \(Q-r'\), with
\[
                                  0\le r'\le s/(16A).
\]
These sets increase with s. If a donor color of (2) at scale s is not already in this set at x, call its choice new.

## 3. A missing cell for a recurring color

Fix an integer \(W>8(v+1)\) and a power of two \(P>64AW\). Use scales \(s_j=s_0 P^j,\ s_0=\max(3,\lceil G\rceil)\). Partition the whole integer axis into aligned half-open parent cells of length \(W s_j\) and divide each into P children of length \(W s_{j-1}\), for \(j\ge1\). Intersect the marked subset with these cells, without moving the empty positions. Fix one donor offer per retained position at each scale. At each site a chosen color can be new at most once, since its discount is at most \(v s_j<s_{j+1}/(16A)\).

Discard at this level the cells containing a hub coordinate in the switch support. Assign one coordinate per such hub as in [the occupied theorem](occupied_switch_hubs.md#1-statement); an interval of positions in a cell avoiding that coordinate cannot traverse the hub in any of its steps. For x in a remaining cell and its chosen discount r, place a target at \(x+r\) or \(x-r\), taking the direction with more room in the cell. The whole child containing that target is in the parent. If another site z in the child belongs to \(X_c(s_j)\) for x's chosen color, the two arms and the true intervening switch path can have total price \(2Q\). Indeed the required passage price is \(r+r'\). Its parity is correct by the common color, and the midpoint difference differs from it by at most \(s_j/(8A)\), well within the available radius. The two positions differ since the child length is less than \(s_j/(64A)\).

One such hit either gives a dyadic immediately at a common label or a power path between distinct labels with open interior off all of Y. Choose one hit per parent cell admitting any hit. At one fixed Q the paths are private off Y over these disjoint cells. The projected graph on Y is simple since two parallel paths would give a dyadic. It has no dyadic cycle since every projected edge uses the same power \(2Q\). By the [fixed-price comparison](many_hub_fans.md#charging-witnesses-on-different-hubs) there are at most \(2h\) paths at this Q. The total lost sites in discarded cells and in cells with hits is therefore at most
\[
                              C_2 h q\,s_j.                       \tag{3}
\]
For this comparison at finite N require also \(h<N\), automatic for physical labels in a graph of order strictly below N.

At every retained parent cell, a chosen color c at one or more of its positions therefore leaves at least one child **empty of \(X_c(s_j)\)**. Empty portions beyond the endpoints of the midpoint axis count as empty children too.

## 4. Entropy accounting

For \(0\le n\le a\) put \(\phi(n,a)=n\log_2(ea/n)\) when \(n>0\), zero otherwise, with e the base of natural logarithms. This function is nondecreasing in n. For each color take the sum of \(\phi\) on level-j cells, with n the count of \(X_c(s_j)\) there and a the cell length. The potential is nonnegative and at most \(C_3(1+L)\) for \(s_j\le u\), since the entire parent cells meeting the axis have total length \(O(1+L)\). We include the full sets \(X_c(s_j)\), not their deletions for (3).

Each increase in j first adds sites to the older finer cells and then groups the finer cells into parents. Neither operation decreases this potential. For grouping, if the parent has n points and child proportions \(\rho_i=n_i/n\), the gain is
\[
                        n\left(\log_2 P+\sum_i\rho_i\log_2\rho_i\right).
\]
This is nonnegative by the entropy bound on P outcomes. If one child is empty it is at least \(n\log_2(P/(P-1))\). At a good parent the number of sites choosing color c **not new** is at most n. The missing-child conclusion therefore pays a positive constant per such site. Summing all potential gains over all colors and levels pays for \(O(q(1+L))\) nonnew choices. New choices cost at most \(qt\) altogether. Finally the losses (3) sum to \(O(hqu)=O(q(1+L))\) by geometric growth of the scales. Thus
\[
                  (t/2)\#\{j\ge1:s_j\le u\}
                                         \le C_4 q(1+L).
\]
This proves (1). In particular the charging of lost cells used a geometric series in their widths, not a separate loss of h times the number of powers at every individual contact.

The proof uses the real disjoint switch path and arm choices. It does not permit passing twice through an occupied hub. There is no test at a pair of arbitrary nonregular origins or a claim that the switch path is already present at the remaining high-contact starts.
