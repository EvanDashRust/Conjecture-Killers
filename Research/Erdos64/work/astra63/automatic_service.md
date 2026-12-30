# Automatic extraction on a longest path after arbitrary vertex deletion

30 December 2026 UTC. Written synthesis of [the grouped tree bound](ordinary_log.md#counting-assigned-positions-before-using-any-minimality), [short changes](short_path_changes.md), [exact and narrow service](narrow_decorations.md), [joint pricing](shared_boundary.md), [Vivian 531](https://github.com/EvanDashRust/Conjecture-Killers/blob/c6a0d73e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-531.md) and [532](https://github.com/EvanDashRust/Conjecture-Killers/blob/608bfd80/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-532.md). We remove the supplied-arm, controlled-conflict and private-branch assumptions from the small ordinary menu application. All prices are true unit-edge lengths except for specified formal joins in the simultaneous count. No connectivity above that of the paths is required.

## 1. Statement

Take any finite simple dyadic-free G of order at most the one-defect minimum N. Let H consist of h arbitrary sites including all vertices of degree below three. Prescribe distinct connected ends in \(G-H\), a longest simple path P between them with t **sites**, and put
\[
            k=\#\{\text{simple path lengths between these ends in }G-H\}-1 .
\]
Allow \(H=\varnothing\) if all degrees are full.

More generally take \(r\ge1\) disjoint nonempty paths off H with t sites altogether. Concatenate them by \(r-1\) formal unit edges, orienting and ordering them before the test. Assume the concatenation P is longest between its two ends in \(G-H\) with these edges added. Count k there, allowing only simple paths. This hypothesis holds for any optimum of at most r paths in \(G-H\) using all r, maximizing total order. Indeed removing the formal links in any competing path gives at most r actual disjoint paths. Use \(r=1\) for the first statement. Parallel copies of an existing unit edge can always be treated as one in this path-length test.

Fix any \(\ell\ge4\) and **one** maximum-cardinality packing \(\mathcal P\) of vertex-disjoint cycles of length at least \(\ell\) in \(G-X\), where \(X\subseteq H\) includes all deficiencies of G. Take the fixed short cutoff R and error parameter \(B=B(\ell)\) of [shared boundary §2](shared_boundary.md#2-one-global-optimum), so \(B,R\le2^{C\ell^a}\) for absolute constants. Write u for the number of members of this optimum of length at most R lying wholly in the union of the components of \(G-H\) meeting the paths.

For every integer \(T\ge C_0 B\), with absolute unevaluated constants,
\[
          \boxed{\displaystyle
                 t\le C\{T(k+r+h\log_2(2T))+B u/T\}.}          \tag{1}
\]
In particular the result is local even if G is huge outside the indicated components. It uses no ambient logarithm, degree parameter, packing-size hypothesis, maximum order of an attached part or predicate on raw poles.

* If \(t\ge C_1B(k+r+h\log_2(2t))\), then
\[
                           u\ge c\,\frac{t^2}
                                 {B(k+r+h\log_2(2t))}.         \tag{2}
\]
Use T a sufficiently small multiple of \(t/(k+r+h\log_2(2t))\), rounded down.
* At fixed \(\ell\), if \(u=O(t)\) and \(h+r=o(t)\), the ordinary menu is **linear** in t. Choose T fixed large enough in (1) before taking the limit. Equivalently \(k+r+h=o(t)\) forces \(u/t\to\infty\). For example bounded total order per path site suffices, even for arbitrary deleted labels. At \(u=0\), (1) simply bounds t by \(O(B(k+r+h\log(2B)))\).

This does not assert a bound on the size of that packing in an unrestricted minimum. A large k is not a fixed interval and no conclusion here turns a formal link into a real cycle.

## 2. Remove the actual long returns

Take W to be a component of \(G-(H\cup V(P))\). Its feet are P sites adjacent to W. A passage of W joins two different feet with open interior in W. It avoids H. By longestness its price is at most its P span.

For any list of b such components the union of their foot sets has size at most
\[
                                Ck+4b .                         \tag{3}
\]
Indeed assign each foot to one member touching it. In each member connect the assigned sites as pendant leaves of a tree with open interior there. Use the [ordinary tree count](tree_normalization.md#an-ordinary-terminal-count) on disjoint groups of five consecutive assigned leaves within each tree. The first, third and fifth have all mutual turns strictly shorter than their spans, by longestness and the positive leg at the intermediate leaf. Each tree with f assigned feet therefore pays \(\lfloor f/5\rfloor\). This part needs neither a graph-order comparison nor a dyadic exclusion in the formal graph. In particular (3) also applies when some components have just one foot.

First discard every W admitting a passage of price above T. Choose one such path per discarded member, with no restriction on how often different passages have a common foot. We claim that their number b satisfies
\[
                             b\le C_2\{r+B(t+h+u)/T\} .              \tag{4}
\]
Here and below take the absolute threshold \(C_0\) sufficiently large. Apply [joint pricing](shared_boundary.md#2-one-global-optimum) at boundary \(H'=H\cup V(P)\) to just these components and their paths with prescribed H' endpoints. The paths have disjoint open interiors. Every component counted is contained in a component of \(G-H\) meeting P. The old X is contained in the enlarged boundary, so the given u is an upper bound on the relevant short count in that same optimum. We obtain intervals of actual path lengths at the indicated feet, with simultaneous supports off \(H'\), and
\[
           2l_i-u_i\le-\eta p_i+e_i,\qquad
               \sum_i e_i\le B(t+h+u+b),\qquad e_i\ge0 .
\]
Divide each **real** path separately into consecutive bins of at most \(\lfloor\eta T/4\rfloor\) sites. Project paths with \(e_i\le\eta T/2\) as edges on these bins. Their projection is a forest. In fact for any circuit, including a loop or a double edge, use the actual rail subpath within each visited bin between its two specified tips, possibly of length zero. Each bin is used just once, and every open path is private off the bins and all of \(H'\). This gives one simple cycle at every price in the sum interval translated by the bin costs. For a loop the two tips are distinct. The interval begins at least at three and has positive excess, since each variable passage pays more than its bin cost. This contradicts dyadic avoidance. Repetition of endpoints in the original list does not obstruct this test on one circuit.

Thus \(b=O(t/T+r)+2B(t+h+u+b)/(\eta T)\) as an upper bound. Absorb the b term to get (4). Discard the entire components and charge **all** their P feet as potential losses of degree, using (3). These are exceptions only. No such site has been removed from P or turned into an additional label.

## 3. Remove short changes

Discard chords with nonzero change, paying for all their endpoints by (1) of [short path changes](short_path_changes.md#1-bounded-changes-at-distinct-positions) with price one in both directions. An additional unit edge equal in endpoints to a formal join can be ignored by charging those endpoints, at cost \(2r\).

Next discard every remaining W with any passage differing from its P span. The number of **distinct P feet** lost at this step is
\[
                                O(Tk).                          \tag{5}
\]
For those with full span from first to last foot at most \(2T\), greedily pack disjoint closed spans. Each retained W offers a strict shortening, so the independent shortcuts give at least one excess value per retained span. The threefold enlargement, or simply expanding each end by \(2T\), covers all feet in that family. This costs \(O(Tk)\).

For those of span above \(2T\), every foot has a passage to one of the extreme feet changing its span, since at least one extreme is farther than T and every passage costs at most T. Assign each covered site to one W. As in (3), all W with five or more assignments cost \(O(k)\) sites. Choose one assigned foot per remaining occupied W and such a passage to the farther extreme. Group according to whether the assigned foot is the left or right tip. In each orientation use [short path changes](short_path_changes.md) once for the whole list of at most T distinct prices. This bounds the number chosen by \(O(Tk)\) and hence also their assignments, proving (5).

Every remaining W touching P has just one or two distinct feet. In fact three feet would give a tripod and its three tree distances cannot all equal the three coordinate distances, as the middle leg is positive. A two-foot W has span at most T and **all** its passages equal its span. In any subinterval retaining only whole pieces, take any passage between its ends before using H. A component meeting one site cannot contribute a jump. Each jump between different P positions costs their separation. Therefore the total price is the total variation of the successive P coordinates, at least the subinterval length. Substitution into P gives the reverse inequality by longestness. Hence every such passage has the original length, and all its jumps go forward.

Write
\[
                     Z=O\{r+Tk+B(t+h+u)/T\}                    \tag{6}
\]
for a bound on the total number of charged sites so far, including the ends of the actual paths. This estimate puts no price limit on a passage from a remaining foot to H.

## 4. Form actual windows before seeking power service

Choose a sufficiently large absolute integer A and take J equal to \(AT\). If \(t\le2J\), (1) follows from the r term. Otherwise on each physical rail take consecutive disjoint windows of J sites, leaving a remainder of fewer than J sites. Remainders cost at most \(rJ\). Keep in each complete window all its internal rail edges, all remaining W whose entire foot set belongs to it, and the actual incident H edges from these pieces and from its window sites. Ignore any unused edges. Include no H sites in the ordinary rail graph. No window uses any formal edge.

The windows have disjoint supports off H. Any retained W reaching a site of one window but lost by this last restriction could only touch its first or last T sites, because the two-foot spans are at most T. Count those \(2T\) sites per window as further possible losses, also counting the original charged sites (6). All other sites of these supports off H have full degree including their actual label edges. Put \(w\le t/J\) for the number of complete windows.

In each window separately identify every end in H to one fresh apex, omitting the apex if unused. This is a strict order comparison since the other path sites are absent. A duplicate edge gives a physical two-edge opening between different true labels. A new dyadic also opens to a path of its length between different true labels through the window, since the original G excludes a dyadic at a single label. These failed-window witnesses have private interiors off H. Through threshold \(T^2\) they cost \(O(h\log(2T))\) windows by [fixed-power projection](direct_split.md#two-elementary-counts). Above \(T^2\), use [Vivian 531 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/c6a0d73e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-531.md#3-a-weighted-route-ledger-allowing-actual-loops) at unit weights. Every touched component off H meets the corresponding physical path in G, even when the witness itself lies entirely inside a W.
Thus the same u suffices. In total the number of **sites of the original rails** lost to failed windows is
\[
                    O\{J(h\log(2T)+B u/T^2)\}.                \tag{7}
\]
The square in this witness threshold pays for discarding the entire window. Empty H has no failures.

## 5. A successful window supplies a rail, possibly a different one

Work in a successful window with a marks among its J rail sites, including its two ends. We claim there is a through path of J sites in the window before adding the apex, with all but at most \(C_3 a\) sites served by power spokes to the folded apex. The spokes meet the path only at their respective sites. They are private off the apex with possible conflicts within disjoint pairs. This is a finite use of the path construction of [narrow decorations §2](narrow_decorations.md#2-a-path-with-near-total-service). We detail its application including all new marks.

Keep the union F of simple paths between the two window ends, before putting in the apex. Its price is exactly \(J-1\) by §3. The graph is induced in the ordinary support and every discarded component has only one joint on F, by the terminal block chain. All marks are on the original rail in F. At an unmarked bivalent of F there is either a direct apex edge or a whole discarded side with full internal degrees up to its incidences to the joint and the apex. Such a side must reach the apex, since keeping just that side and its joint would otherwise contradict N, pruning a leaf if needed. Retain one such decoration at each required bivalent. They are private except at the apex. When there is no apex the same argument means there is no unmarked bivalent needing restoration.

For completeness the expected certificate cost is \(O(a)\). Split the terminal chain into its blocks and bridges. Every nonbridge block U with its two transit sites decomposes at the top into at least two parallel alternatives meeting only at the transit sites. To see this choose two internally disjoint paths between those sites. Neither is a single edge since both have equal length and the graph is simple. A link between their interiors missing both paths internally would give two exchanged paths whose lengths sum to twice the block price plus twice the link length. Thus deleting the two transit sites separates the interiors. Each component with its incidences to the two sites is a through alternative, since every site and edge lies on some simple passage. Each such alternative has the original price and all its open interior stars are inherited.

In every such block independently select one of two alternatives with equal probability and recurse through its entire chain. Recursion stops at bare edges. Call a split paid when the block has at least one interior mark. The expected total number of paid splits is at most \(2a\), because the expected number of interior marks passed to the next generation of nonbridge blocks is at most half the current number. Blocks selected after a split have disjoint interiors. Marks that become chain joints do not count again inside the corresponding blocks. Choose a realization with at most this many paid splits. Charge their two poles and all original marks, at most \(5a\) sites.

At each remaining split both the chosen and every unused alternative have at least two internal bare bivalents. A path alternative has length at least three by square exclusion. For a nonpath alternative a nonbridge block in it needs at least three bivalents other than its transit sites by the [fixed-pair step](fixed_two_spare_step.md), since it is exact. Those sites remain bivalent in the alternative. Thus restoring the decorations from two alternatives makes the folded apex full. In the restored block each pole has bare degree at least two. Neither can have degree at least three, or the strictly smaller one-defect comparison would fail. There are exactly two alternatives and each pole has just one incidence into each. If no apex exists such a split is impossible.

The unused side gives a power spoke to the apex from either pole, missing the other. Keep the side and decorations at its internal bivalents. Delete the far leaf and merge the near pole with the apex. A common neighbor supplies two. Otherwise the merged site has at least three incidences, and only the former neighbor of the removed leaf can be deficient, forcing the required spoke as in [unused-side service](large_gcd_service.md#assigning-the-arms). The near pole had just one available incidence before the merge, and the forced dyadic cannot be an old cycle.

Every uncharged internal site of the selected path is a pole of such a split or a bivalent in F. Indeed every bypassed incidence in the decomposition at a site belongs to an alternative at a split having that site as a pole. At an unmarked bivalent take its own decoration's power spoke, obtained by a direct edge, a common neighbor or merging the two ends. In the last case the merger has degree at least two and all other sites are full. Choose just one offered spoke per served site. Unused alternatives at different splits are private except at poles, and each chosen spoke inside one avoids its opposite pole. Directly used decorations at sites of the selected path do not meet the open unused sides. Thus the only possible open overlaps are within the pair coming from the same split. This proves the claim with \(C_3=5\).

Restore the separate true labels. Each chosen spoke ends at exactly one of them via its last edge. No ordinary rail in the successful window contains a label. The rail selected by the recursion is also an actual path and uses exactly J sites, though some original sites may have been bypassed. Distinct successful windows are disjoint off H.

## 6. The joint inequality

Let v be the summed order of these selected physical rails, and a now the **total** marks on the successful original windows. Then
\[
       t-v\le rJ+O(Jh\log(2T)+JB u/T^2),\qquad
                           a\le Z+2Tw .
\]

The service has \(s\ge v-5a\) stations in groups of size at most two, hence at least \(s/2\) groups and no image-rank loss. Use [Vivian 532, (2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/608bfd80/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-532.md#1-hypotheses-and-output) on the **actual** new rails with its power threshold between \(4T\) and \(8T\), larger than \(4T\). The short members counted there are among the given u, since every new rail is connected off H to its original one. The result gives
\[
               \tfrac32(v-5a)\le v+C_4\{T(w+h\log(2T))+B u/T\}.
\]
This inequality also holds with no service, no successful window or empty H. No two selections from the different applications of joint pricing have been wired together. Substitution of (6) and \(w\le t/J\) gives
\[
 t\le C_5\{Jr+Jh\log(2T)+JB u/T^2+Tk+B(t+h+u)/T+Tt/J\},
\]
with a constant independent of A. Choose A first large enough to absorb the last term, then \(C_0\) large enough to absorb \(C_5Bt/T\). This proves (1).

## 7. Separate components and a sparse menu without deletion

One may also take one longest terminal path separately in each of r **different** components of \(G-H\). Use the sum of the individual k counts in (1) and (2), with no formal links. Indeed (3) is then summed locally, with each off-path component assigned to one rail only. Likewise sum (5) and the chord count separately. The long-return bank of §2 is still priced jointly, as are the failed windows and the successful-window service. No extra factor of r enters at H. More generally the proof applies to separate families of formal paths in mutually separate components, counting the total number of original physical paths as r. In the case of one physical path the comparison in the opening statement applies with the terminals prescribed anywhere in that component.

For a longest path in the original G without deleting the low sites, [a different argument](sparse_short_demand.md) improves the dependence on k exponentially and enforces access quotas per component. The underlying [bounded-volume estimate](volume_spectrum.md) and [ordinary logarithmic count](ordinary_log.md) have no maximum-degree hypothesis even before [Vivian 534](https://github.com/EvanDashRust/Conjecture-Killers/blob/063e3398/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-534.md). Its separator is a further means of finding exact subintervals. Here joint pricing avoids an incidence cost at any separator and produces actual paths on successful windows.

## 8. Where the conclusion is used

The output separates a large **ordinary** menu in the components off the boundary from a short-cycle packing bill in the original graph. It applies inside any induced cut with the degree losses paid as labels, including cuts whose many returns used to require separate two-lead exceptions. The cost with \(k=0\) is particularly useful for exact pieces. The upper bound still contains u at the scale tested. It does not yet exclude arbitrary growth of both physical price and private cycle volume.

[Finite checks](check_automatic_service.py) and [receipt](check_automatic_service.txt) concern removal, intervals, exact windows and path routing, independently of the quantitative inputs. There is no new Lean verification of the theorem.
