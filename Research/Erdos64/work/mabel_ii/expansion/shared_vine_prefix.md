# A short real prefix in a branch of arbitrary small relative spread

2 January 2027 UTC. We now keep the ordinary terminal decoration that supplies the final price at the common real hub. This extends [the exact approach reduction](shared_same_power.md) to arbitrary \(W=o(m)\). The path whose prefix is changed is a **given** power path. In a nonexact branch no canonical unit coordinate on the parallel decomposition is assumed.

## 1. An elementary vine lemma

Let V be a finite simple connected graph with terminals x,y, every edge on a simple x,y path, and all such path lengths in \([b-h,b]\), with b the maximum and h a nonnegative integer. Take any simple path R from x to r avoiding y. Then there is a family of independent positive shortenings of R, with savings \(d_j\), such that
\[
 \boxed{\displaystyle
      |E(R)|\le 12 b+\sum_j d_j,\qquad
      d_j\le4b,\qquad
      \max_{d\ge1}\#\{j:d_j=d\}\le h+1.}                      \tag{1}
\]
Every subset of the replacements gives a simple x,r path in V avoiding y. This lemma has no order, minimum-degree or forbidden-cycle assumption.

We can suppose R has length at least two. Adjoin a marker edge xy if absent. The completion is 2-connected by the through hypothesis. Its circumference is at most \(2b\). A cycle using xy costs at most \(b+1\); for a cycle missing it take disjoint approaches from x and y to different cycle sites and use either arc. The approaches avoid the marker since both ends of the marker are used by separate paths. The cases of a one-edge graph or a trivial R require no argument.

Use [the elementary vine](../../astra63/vine_triples.md#a-vine-and-the-path-intervals-it-omits) on R in the completion. We specify the details. Label the R positions \(0,\ldots,l\) in order. Take bypasses \(E_i\) from \(s_i\) to \(t_i\), missing R internally and using no R edge, starting at \(s_1=0\) with greatest possible \(t_1\). While \(t_i<l\) take \(s_{i+1}<t_i\) maximizing \(t_{i+1}\). The latter is strictly larger by avoiding \(t_i\) in the 2-connected completion. We end at \(t_k=l\), with \(s_2>0\) if present and \(s_{i+2}\ge t_i\) when defined. All bypass interiors are disjoint, since a meeting gives a bypass from the earlier left end to the later right end.

Use these bypasses with the R portions from 0 to \(s_2\), from \(t_i\) to \(s_{i+2}\), and from \(t_{k-1}\) to l. This gives a cycle through x and r with arcs A and B, both oriented x to r. At \(k=1\) simply close the whole path, proving the bound. Otherwise the omitted R portions are the intervals
\[
                       J_i=[s_{i+1},t_i]\quad(1\le i<k),
                           \qquad j_i=t_i-s_{i+1}.
\]
Their interiors miss both arcs and one another. Each has one tip on each arc, at respective arc distances \(u_i,v_i\) from x. These coordinates are nondecreasing with i, strictly increasing on each parity class of i. The directions of traversing the \(J_i\) in R alternate between A-to-B and B-to-A. Each \(j_i\le2b\) by closing with an arc segment on the cycle. All R edges outside these portions number at most \(2b\).

## 2. The two sides of the access from y

If y is on the cycle, take y itself as the access end. Otherwise reach the cycle or R from y avoiding x, stopping at first contact. If this is inside a \(J_i\), continue along that \(J_i\) to one of its tips and set that one interval aside. This costs at most \(2b\) of the R length being estimated. The resulting access meets the cycle only at its last site, meets no other omitted interval internally, and avoids x. In the zero-length access case any marker on the cycle has one end at y. Name as B the arc with the access end, of coordinate v, and let w be the access length. We have \(0<v<|B|\), counting edges along B, except possibly when the access reaches r. In that case \(v=|B|\). Neither x nor r lies inside an omitted interval.

For the intervals with \(v_i\le v\), take each parity class in increasing order. The retained list at that parity can be traversed on a single x,y path. Start on that arc which makes the last turn end on B, take each indicated \(J_i\) across, move forward along the intervening arc to the next tip, and at the end continue on B to the access and use it to y. Strict increase at both tips in this class and internal disjointness prove simplicity. If the marker xy is on B, then y is its neighbor at coordinate one. The only possible examined interval would then have B tip y, impossible since R avoids y. This also checks the marker when xy was already present. Thus these earlier intervals together cost at most \(2b\).

If an access entered through one \(J_i\), its v equals that interval's B tip, so all strictly later-coordinate intervals are untouched. For **every** remaining \(J_i\) with \(v_i>v\), take A from x to its tip, then \(J_i\), then B backwards to the access end, and the access to y. This is a simple terminal path avoiding the marker. Therefore
\[
                  b-h+v-w\ \le\ c_i:=u_i+v_i+j_i
                                             \le b+v-w .        \tag{2}
\]
The common width h in (2) is the only approximation used below. No two different x,y paths in this calculation have to be used together.

## 3. Disjoint omissions on the actual R

The intervals with \(v_i>v\) form a suffix. Pair consecutive ones in order, losing at most one \(J_i\) of cost at most \(2b\). In each pair \(i,i+1\), the R portion from \(s_{i+1}\) to \(t_{i+1}\) contains both \(J_i,J_{i+1}\) and the intervening straight connector. Its alternative is the actual bypass \(E_{i+1}\). Keep precisely the positive savings from these alternatives.

The tested R portions on this list have disjoint interiors, allowing a shared consecutive endpoint. Their bypasses have disjoint interiors off R. None visits y. If y lies on the cycle, each B portion involved is strictly after the access end, while A misses y. No bypass here uses a marker. Thus every choice of replacements gives the stated simple path and no new intersection. In fact each saving is at most \(2b\), by the cycle formed by the bypass and its replaced portion. The sum of the retained savings is at least the sum of the paired \(j_i\) less the total cost of the indicated bypasses, itself at most \(2b\). Counting the earlier and omitted parts proves the length inequality of (1).

For the multiplicity bound assume the first member of each pair is traversed along R from A to B. The other orientation interchanges u and v below. Then the signed saving is
\[
  j_i+j_{i+1}+(v_{i+1}-v_i)-(u_{i+1}-u_i)
                             =c_i+c_{i+1}-2(v_i+u_{i+1}).       \tag{3}
\]
Indeed the connector is on B and the bypass on A. The orientation is the same at the first member of every pair. The integers \(v_i+u_{i+1}\) strictly increase. By (2), at a fixed saving they can lie in only one interval of length h. This proves (1). In particular there is no extra loss proportional to the lengths of the connectors in (3).

## 4. Selecting the station scales

Apply this to [the linear-power station list at sublinear headroom](shared_fair_poles.md#4-selecting-a-common-large-power). Write m for the original maximum price, P for the service rail and \(P_*\asymp m\) for the common actual arm power to real q. Choose one witness path for this power in its original source at each station. At a free split this path uses the unused side V up to a final decoration base r, then that decoration to q. It avoids the opposite leaf y. At an original bivalent the initial portion is empty.

We record the scale choices in this nonexact construction. On a retained linear list of stations, whenever the source is a good free split U one can ensure
\[
              b_U\ll\sqrt m,\qquad
                  h_U\ll \frac{W}{m} b_U .                       \tag{4}
\]
More precisely, with constants chosen sufficiently large in terms of the original station density, these failures together cost at most a fixed small fraction of the list. Original bivalent stations need neither estimate. All selected constants below can depend on the initial gap fraction.

* Each such split has its span on P between \(b_U-h_U\) and \(b_U\). At positive spread \(b_U>1200h_U\) by [the fair recursion](shared_fair_core.md#3-a-fair-choice-in-the-bare-graph). In a doubling band \([D,2D)\) of **spans** there are \(O(m/D)\) maximal intervals. Inside one, selected splits in this band form a single chain, since two disjoint interiors of span at least D cannot fit. Distinct nested good splits have both ends strictly nested. Indeed at a good split the selected side uses only one incidence at each pole, so no nonbridge descendant can use one of those poles. As in [the zigzag proof](shared_fair_poles.md#2-split-the-requests-by-opposite-pole-count), consecutive pairs in a chain use the spare passages to make one simple physical path costing at least D per used split, with skeleton ends by [the skeleton check](shared_fair_core.md#6-checking-skeleton-sites-after-the-choice). There are \(O(1+m/D)\) members. Summing over doubling bands above a fixed multiple of \(\sqrt m\) gives \(O(m/C_0^2)\) exceptions at \(b_U>C_0\sqrt m\).
* For any \(\lambda>0\), take maximal selected intervals with \(h_U>\lambda b_U\). They are incomparable and have disjoint interiors. Their summed spread is at most W by independent substitution on P. Their total span is at most \(W/\lambda\). All exceptional requests have their distinct sites in these closed intervals, giving at most \(2W/\lambda\) requested sites. Use \(\lambda=C_1 W/m\) when \(W>0\), and at \(W=0\) there is no exception.

This argument uses the actual spreads of the chosen subgraphs. It does not deduce small relative spread of every subgraph from (1) of the fair construction.

## 5. A real approach estimate without exactness

At a split satisfying (4), use (1) in V from the station x to the last decoration base r on the given power path. Its through maximum equals \(b_U\) and its spread is at most \(h_U\). Every shortening concatenates with the **same chosen decoration traversal** to q and misses y. All the resulting arms stay in that station's private source and meet the service rail only at their start. Therefore their subset sums are forbidden offsets as in [the pair count](shared_pair_sums.md#2-consequences-at-a-common-powered-hub).

Take one fixed \(T=\lceil4C_0\sqrt m\rceil\) and retain a linear list with \(B_i(T)=O_\epsilon(T)\) by (1) there. By the multiplicity bound in (1) here and the square estimate in (2) of the pair count, the number of independent positive shortenings supplied by the vine is
\[
                            O_\epsilon(\sqrt{T(h_U+1)}).
\]
Each costs at most \(4b_U\). Thus, including empty approaches, the actual prefix lengths \(u_i\) obey
\[
                 \boxed{\quad
                 u_i\ll_\epsilon m^{3/4}+\sqrt{m W}=o(m).\quad}    \tag{5}
\]
No normalization of the actual terminal price to an extremum was made. In particular the estimate holds without paying for the volume of an unused branch.

## 6. Earlier conclusions at the new headroom

At each of these stations the last decoration is now a full ordinary two-terminal comparison \(F_i\) with endpoint labels from the bounded real set Q folded in one successful strict test. It has at most two incidences at the fold, by strict comparison in the decoration alone. Restoring q only, omitting the other possible label edge, gives a connected true source \(E_i\) with at most one internal bivalent. The folded source contains no temporary labels. Thus the full conclusions of [the same-label result](shared_same_power.md#1-statement) hold at **every \(W=o(m)\)**, with the actual rail price within W of the original maximum. Indeed the true decoration supplies price \(P_*-u_i=\Omega(m)\) to this very q. Apply ordinary cardinality and the one-spare unit result as there. The small self-sum and least-power exclusions were already imposed in the new selection. For \(\min(u_i+\mathcal L(E_i))=o(m)\) use the same additional signed input as there.

The [whole ordinary comparison](shared_folded_half.md) likewise holds at every \(W=o(m)\). In its notation \(B_i=A_i\) since there are no temporary labels on these sources. In particular with its stated dependencies each of linearly many private ordinary terminal decorations has a logical circuit of true minimum \(\Omega(m)\), and with its stronger minimum-pricing input one with \(\Omega(m)\) bare positions. The strict order hypotheses are all inside the individual comparisons of the fair construction. These deductions do not force such a gap to occur in the first place.

[Finite controls](shared_fair_check.py) and [receipt](shared_fair_check.txt) cover 2,406 actual vines, 18,550 simultaneous substitutions, 1,386 nested zigzags and 1,767 power openings in folded tests. These check selected finite operations independently of the asymptotic graph inputs.
