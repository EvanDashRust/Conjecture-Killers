# Three separated rails force a terminal correction

30 December 2026 UTC. This removes the close-pair requirement for short bare tripods with a unit leg. The geometric step uses three actual rail intervals on one terminal path. No common ordering of a large family or bound on the arm prices is needed for that step.

## 1. A configuration of five tripods

Use the maximizing stopping path A of [the placement](far_bare_returns.md#1-result-and-placement). Close it by one formal link between its ends for testing connectedness. Preserve that link and the reserved real slot f at level zero. Elsewhere use the independent exterior unit as in that placement.

On three disjoint unprotected intervals of A take five disjoint tripods in the allowed domain, with one foot on each interval and no other visit to A. Assume the feet occur in the same order \(1,2,3,4,5\) independently orienting the three intervals. They have genuine fixed physical arm lengths. Call the beginning and end of each interval its left and right port in its chosen direction. The six ports can be trimmed to the extreme feet. Let the central tripod have arm lengths \(a_1,a_2,a_3\), numbered by the three intervals. Suppose \(a_i=1\) for at least one i.

Whatever the exterior pairing of the six ports, we can join two left ports by a path at tripod 1, two right ports by a path at tripod 5 and the remaining left and right ports by **one moving path**, giving one circuit with the outside. Indeed choose which left and which right port are to be on that path. There are nine possibilities. At most one left pair and one right pair belong to the exterior matching, excluding at most three choices each. If neither is present, the chosen two caps cannot agree with exterior pairs, and just the at most three cross matches need be avoided. Otherwise both a left and a right pair are present, leaving only one cross match, so at most seven choices are excluded. With no common pair, the two perfect matchings on six vertices unite to a single cycle. This remains true if one of the exterior connections is the formal link.

Suppose the moving path starts on rail p and ends on rail q. At tripod 2 it can move to any chosen rail r, staying straight if \(r=p\). At tripod 4 it can move from any chosen rail s to q. At tripod 3 take the actual r,s turn, staying straight for \(r=s\). The caps meet none of this path. Every such path is simple by its increasing rank and the fact that each tripod is used at most once. The total price, including the caps and the two fixed portions, has the form
\[
                    M_{rs}=L_r+R_s+c_{rs},\qquad
        c_{rr}=0,\qquad c_{rs}=a_r+a_s\quad (r\ne s).
\]
The old rail gaps and earlier and later turns can be arbitrary. For distinct \(i,j,k\),
\[
                    (M_{ij}-M_{ii})+(M_{ki}-M_{kj})=2a_i .     \tag{1}
\]
Thus a unit leg yields the [two-role identity](module_progression.md#a-full-progression), even with a different initial and final rail. No sum in (1) uses two incompatible layouts physically.

For configurations disjoint in their rail intervals and tripod supports, fix the port pairing on each one successively against the current exterior. The one circuit persists. Untouched intervals of later configurations still occur whole. All nine variations in each chosen pairing now combine freely. Open the formal link. Every individual difference in (1) has magnitude polynomial in m by the [physical path bound](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). The progression argument and exterior unit therefore bound the number of disjoint configurations by
\[
                             O(w+\log(2m)),                   \tag{2}
\]
where w is the terminal interval width. At no stage was an edge added to the physical graph.

## 2. A saving as a function of the shortest separation

Let \(b=m^{o(1)}\) tend to infinity with \(\log m=b^{o(1)}\). Take pairwise disjoint bare tripods, each with one unit leg, of maximum pair price at most \(2b\) and with **all three** pair separations on A at least b logical steps. Then their number is
\[
                             O(m b^{-.00025}).                 \tag{3}
\]
As throughout, a tripod has its three feet on A, its open parts off A and no rail edge. The price and separation conditions are imposed on the given tripod, with no condition on other connections in the graph. The count of logical sites in A is \(O(m)\) by the choice of X at level zero or the whole interior price otherwise.

Break into consecutive disjoint bins of \(\lfloor b/4\rfloor\) sites. Discard tripods meeting bins with a protected or nonbare step or an initial power-saving deletion. The loss is \(O(bm^{1-\lambda})\) for some \(\lambda>0\). The \(t=O(m/b)\) remaining bins are physical paths, and all three feet are in different bins. Set \(B=\lceil 2b\rceil\), \(h=\lfloor B^{3/4}\rfloor\). A bin pair is heavy if used by more than h tripods. If a tripod has a foot neither of whose pairs is heavy, label that foot I and use [one-foot signed projection](one_foot_signed.md#1-statement). The logarithm condition holds by hypothesis. These tripods cost \(O(tB(B/h)^{-.001})\) in all.

Every other triple of bins has at least two heavy pairs. Heavy degree is at most \(2B/h\) since each contact accounts for only two comparisons. There are therefore \(O(t(B/h)^2)\) possible triples. Those supporting at most 256 tripods cost \(O(m/\sqrt b)\).

Whenever a triple supports 257 tripods, five have the order of §1. Sort by the first bin. The second order has a monotone subsequence of length 17 since \(257>16^2\). Within it the third order has one of length five since \(17>4^2\). This follows by labeling each entry by the longest increasing and decreasing subsequence lengths ending there, since those pairs of labels are distinct. Reverse each other bin as needed. Choose a maximal disjoint collection of such **bin triples**. Each gives one configuration and hence by (2) there are \(O(w+\log(2m))\) of them. Their bins meet at most \(O(b(w+\log(2m)))\) tripods because feet are disjoint. Every omitted large triple meets a selected bin. This finishes (3), as w has a fixed power saving and \(b=m^{o(1)}\).

## 3. A two-edge leg with its own nonbare last slot

One can use (3) also when the designated leg has length **two**, provided it is the true second-test stub of [the first-inner reduction](first_bare_rung.md#6-removing-the-single-extra-unit-by-a-second-rank-test). Explicitly each designated leg is \(x,u,v\), with v the tripod center and u having a direct nonbare slot ending at some label in a given set H. Assume all tripod supports including feet miss H. The open slots are private and unused elsewhere. They lie in the permitted terminal domain including their actual endpoints. If \(h=|H|\), the new bound is
\[
                      O(m b^{-.00025}+bh).                      \tag{4}
\]
This permits arbitrary repetitions of the last label.

Discard the bins meeting H first, at cost \(O(bh)\) records, so no label is inside any selected configuration. The light estimate still holds since two is a power. Choose the same disjoint five-tripod configurations and fix the same successful port pairings. We show their number N is \(O(w+b+h+1)\). In this section N denotes a configuration count only.

All nine moving options in §1 have diameter \(O(b)\), since the three bin lengths and all pair prices are bounded at that scale. Their difference gcd divides four by (1). If at least a third of the configurations have gcd one or two, take a most numerous of those two gcds. Normalize by translating the menus and dividing by that gcd. At count larger than a sufficiently large constant times b, [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) gives a true progression of width at least a fixed fraction of the count. With the reserved unit this costs \(O(w+b)\) configurations. Otherwise keep the more than two thirds with gcd four. Fix all caps and one moving traversal of the others. Open at the formal link and order the retained moving paths along this one terminal route. A test reaching a moving path from the other side uses its reflected matrix.

For a central tripod in this class let i name its stub leg of length \(a_i=2\). All three \(a_j\) are even by (1). In the moving traversal we may stop at u, leaving through its nonbare slot. If entering from the earlier end of that moving traversal, the options to reach u include
\[
                    L_i+1,\qquad L_j+a_j+1 \quad(j\ne i),
\]
up to the same constant. Their difference is two modulo four. Indeed \(M_{ji}-M_{ii}=L_j-L_i+a_j+2\equiv0\bmod4\). The corresponding column calculation applies when entering from the later end instead. Both routes use only the moving portion and its unused material on the side of entry. They miss the fixed caps. The same last slot supplies a change of **one**, independently of either choice. Thus a truncated moving path can supply all four residues, with range of these particular costs \(O(b)\) after choosing the unit pair on the slot. Its common additive price can be large.

Take the central half of the ordered list of moving paths with gcd four. If any of their specified labels lies on the chosen terminal traversal, omit the portion between that label and the indicated moving path, connecting instead by the truncated traversal and its slot. Enter the moving path from the side opposite the omitted portion. The label is outside every configuration, so at least a quarter of the moving paths, up to rounding, survive intact. If no central label lies on the traversal and the central list has more than h terms, two have the same label. Omit the interval between those two moving paths and use the two truncated paths and slots, joining at that previously unoccupied label. Fix all choices on the second truncated portion. Again at least a quarter survive.

Both replacements are genuine terminal paths. Failing to retain f in this particular price test is harmless since the new slot supplies the needed unit. The nonzero-level test stays inside the original domain. Even if a cap was among the omitted portions, each surviving moving path still uses its own fixed two ports, and the availability of its nine choices is unchanged. The untouched configurations give, by normalization and the same interpolation argument, a progression of step four and width \(\Omega(N)\) when \(N/b\) is large. The four residues of the one truncated path overlap in an integer interval of width \(\Omega(N)-O(b)\). This proves the count and (4). No assertion about a new maximizing route is needed.

## 4. All short unit tripods with a far pair

Take \(d=2^{(\log_2 m)^a}\) for fixed \(0<a<1\), \(F=2^{(\log_2 d)^{10^{-23}}}\). A disjoint family of bare tripods missing the preliminary cut and protected sites with one **unit** leg, all legs of length at most F, and at least one pair at separation d or greater, has fewer than \(m/F\) members for large m.

Indeed put \(b=2^{(\log_2 d)^{10^{-21}}}\). Those with minimum separation at least b cost \(o(m/F)\) by (3). On every remaining tripod the closest two tips are within b steps and the third is at distance at least \(d-b\) from both. Apply [the close-pair theorem §5](private_tripod_windows.md#5-removing-the-component-multiplicity-condition) at \(d'=2^{(\log_2 m)^{a/2}}\). Its permissible footprint and price bound \(2^{(\log_2 d')^{10^{-20}}}\) dominates b and F. This costs \(o(m/F)\) as well. This last transfer is stated for the unit leg. For a two-step stub, (4) still needs an additional argument when two feet are very close.

The [checks](check_three_rail_caps.py) and [receipt](check_three_rail_caps.txt) cover all exterior pairings, the five layers, incidence counts, the row and column corrections and the dyadic signs on small examples. The combinatorial and asymptotic claims are written proofs.
