# Shifted usable intervals with both parities

1 January 2027 UTC. We extend [rail-system sparsity](rail_system.md) to menus with positive nominal excess, without a cheap unit change, without a negligible minimum, and allowing actual variation of the common last segment. These three changes enter different parts of the proof.

## 1. Statement and arithmetic

Use the **physical** setting of [rail systems §1](rail_system.md#1-a-physical-statement), with L of total realized length \(O(m)\) and cycle rank \(O(m/P)\). It may be disconnected, need not be balanced, and has no bridges or isolated sites. Suppose z exterior labels are used. Each private arm offers a menu \(A_i\subseteq[l_i,u_i]\) satisfying, with fixed \(\gamma>0,C<\infty\),
\[
 \begin{gathered}
   u_i\to\infty,\quad u_i\le CP,\quad u_i-2l_i\ge\gamma u_i,\qquad
   |I\cap A_i|\ge |I|/2-o(u_i)\quad(I\subseteq[l_i,u_i]),\\
          A_i\text{ contains both parities}.
 \end{gathered}                                                    \tag{1}
\]
Then there are at most \(z+o(m)\) arms. All uniformities refer to the actual offered submenus. There is no restriction on larger prices of other paths in their physical supports.

Write \(p_i=\max A_i,\ d_i=\min A_i\). We freely use
\[
     p_i=u_i-o(u_i),\quad d_i=l_i+o(u_i),\quad
     p_i-2d_i\ge\nu p_i,\quad |A_i|-1\ge c p_i,\quad
                        \gcd(A_i-A_i)=1                          \tag{2}
\]
with fixed \(\nu,c>0\) for large minima of the maxima. The diameter is a fixed fraction of \(u_i\), and a set filling at least half of its interval up to little-oh cannot lie in a residue class modulo three or larger. Both parities give the gcd. Every internal gap is \(o(p_i)\). In particular the [annular fan theorem](annulus.md) applies by the choice of power in [nominal §1](nominal.md#1-a-smaller-test). The same is true of the sum of two such menus. For a sum of nominal intervals, any subinterval can be obtained by adding subintervals of the summands. Distribute the required span among the spans, and the lower displacement among their remaining capacities. First trim the target subinterval by the sum of the maximum hole lengths at either end, using trivial loss if it is too short. In the resulting allocation enlarge each assigned interval within its own nominal range by its own maximum hole length on both sides where available, so it hits an actual price. The sum of the enlarged intervals still lies in the original target. Cardinality minus one is superadditive on nonempty integer sets. The endpoint and count losses total little-oh of the summed maxima. This proves the moving estimate on the sum. Margins add and the difference gcd stays one.

For clarity, on a common label y in [shared stems](shared_stems.md) take as stem **the whole menu of a reserved arm of least maximum there**. At an ordinary traversal to the stem anchor the offered menu is \(A_i+A_{\mathrm{mate}}\). Its maximum is between \(p_i\) and \(2p_i\). On a direct turn between two arrivals at one label there is **no stem term**. This gives the ordered sparsity used there, by [annulus §5](annulus.md#5-ordered-shared-stems). To spell out the scale comparison, use lower prices \(p_i\) for the one-label estimate within a tied group, and the summed menu for the first and last guards against all other groups. They have comparable price scales, and both obey (1), so removing the small-relative-price members and making the final large translations works exactly as for a fixed shared segment. No price of a stem used elsewhere is fixed by this ordered test.

## 2. Two changes to the smoothing proof

We detail the changes to [the private-interval construction](reserve.md) and [the shortcut argument](shortcuts.md) to check all uses of a unit or a cheap minimum. All subpaths, closures and disjointness requirements are those of the corresponding proofs.

**Difference gcd.** For independent sums use [uneven interpolation](../astra63/uneven_sumsets.md) directly with (2). The [dense-ear bound on an arbitrary path](../astra63/dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path) still holds under (2). The unit assumption there is used just to obtain gcd one for the end prices of every nonempty subsystem. One entire variable ear with all other portions straight gives that gcd here. The cited one-cut bound and its diameter argument only require the stated linear cardinality. The same observation supplies gcd one on each occupied small interval for shortcuts. The signed-star count uses the same random conflict selection with (2).

In [the frequency test](reserve.md#3-damping-any-one-unbounded-frequency), where \(\lambda=1/\|k/N\|\) stays bounded, the fair price pair on an arm can still be chosen with modulus bounded away from one at that frequency. Here is a proof uniform for \(\|k/N\|\ge b>0\). For a set A of charges through p with linear cardinality and difference gcd one, suppose all differences have phase tending uniformly to one along some such sequence of frequencies \(\theta=k/N\). A bounded positive difference exists by spacing, so on a subsequence \(\theta\to a/d\bmod 1\) with fixed denominator \(d\ge2\) in lowest terms. Write \(\theta=a/d+e,\ e\to0\). Within some residue class modulo d are \(\Omega(p)\) prices. Their \(e x\bmod 1\) lie in one arc of length \(o(1)\). If \(|e|p\) were bounded below along a subsequence, the number of such integers would be at most
\[
                       (|e|p+2)(o(1)/|e|+2)=o(p),
\]
impossible. Hence \(|e|p\to0\). All differences must now be divisible by d, also impossible. Two prices with phases separated by a fixed amount suffice for the independent factors. The cases \(\lambda\to\infty\) in that proof use only cardinality and diameter in (2). The Fourier inversion and separate label allocations are unchanged.

**Location of the early interval.** Choose the small rail fraction \(\zeta\) of the cited proofs less than \(\min(10^{-4},\nu/10^5)\). On a scale w, with all arm maxima \(o(w)\) on this portion, the two constructions now supply a consecutive interval \([a,b]\) on the early passage, of width at least \(\rho w\) for a fixed \(\rho>0\), satisfying either
\[
                   b\le w/32,\qquad\text{or}\qquad
                   b-2a\ge \nu w/200 .                          \tag{3}
\]
The alternative is important when the minimum is a nonvanishing fraction of the maximum. For a route whose used maxima sum to \(W\ge w/100\), interpolate its independent menus. The width and excess before paying the straight steps are at least \(\nu W-o(w)\) by (2), since even the largest maximum is \(o(w)\). The rail costs at most \(\zeta w\). This gives the second choice. The total W is \(O(w)\) under the given private closure of cost \(O(w)\), since otherwise the same test already forces a dyadic. In a route using variable stems include those used stems as additional independent terms. They need no fixed price allowance. In the small W case every route costs below \(w/32\) and the remaining reserve proof with the gcd change above gives the first choice, just as does the small-interval subdivision in [shared stems §4](shared_stems.md#4-chords-on-one-rail). In that subdivision labels in different small intervals are disjoint and each occupied interval contains a whole traversal with gcd one.

## 3. Checks on the geometric sums

Here are the details at the uses of the early interval. The arguments on integer-coordinate rails also allow extension of any of the little-oh assertions along subsequences.

In [several hubs §3](several_hubs.md#3-the-interval-available-at-a-cheap-closure), the thinning to costs \(o(w)\) in the early piece works by (2). Installing any fixed t disjoint same-label detours of costs at least \(a_0w\), with distinct labels, gives excess at least \(\nu t a_0w-O(w)\) by interpolation with endpoint losses independent of t. The same choice of labels used to protect a later family of changes works. One can choose the constants in (3) uniformly for regular starts with a closing pair of maxima totalling at most \(2\theta_0 w\), for a fixed \(\theta_0<\zeta/100\). Indeed all uses of the closure there need only an upper bound on its cost and the regularity bound in the initial segment. The regular set in [§2 there](several_hubs.md#2-many-short-mates-near-a-regular-site) was chosen before the cheap-pair threshold. Thus \(\theta\le\theta_0\) can be decreased after fixing \(\rho\).

For the empty-bin argument on an interval of length w suppose every one of B equal bins has a regular contact at the same label y, of maximum at most \(\theta w\). The first and a contact near \(3w/4\) permit (3) on the first \(\zeta w\) steps after the first contact. In the first case of (3) choose a power \(D\in(w/4,w/2]\). A contact at distance
\[
                          D+l-(a+b)/2
\]
from the first up to \(2w/B+2\) is available, where l is the length of the section replaced. It lies beyond the early section. Since the two arm payments cost at most \(2\theta w\), this gives D by taking \(\theta<\rho/100\) and B sufficiently large. In the second case instead take a contact between \(2\zeta w\) and \(4\zeta w\) from the first. The outside payment is at most \((4\zeta+2\theta)w\), less than the excess. The same early path is used with a different closure at y, which was excluded from that path. This proves the uniform empty-bin bound and hence the power-law estimate on contacts at a label.

For the interval-cover contradiction both in [several hubs §3](several_hubs.md#two-consequences) and [shortcuts §4](shortcuts.md#4-geometric-summation), use the same family of disjoint small changes not conflicting with the early section. The unaltered outside bill is at least \((1-\zeta)w-O(1)\), and after the sweeps it is at most \(.4w\), by the same removals and small-cost bounds there. Each change decreases it by at most \(\epsilon w\) with \(\epsilon<\rho\). The price intervals with the early variation therefore cover every integer from the final lower endpoint to the initial upper endpoint. Their total top minus twice their bottom is at least
\[
                   b-2a+(1-\zeta-.8)w-O(1)>0
\]
in **both** cases of (3). This replaces any need for a small absolute upper end of the early interval. The entropy and geometric counting following the two contradictions use no additional price hypotheses.

For chords of comparable span in [the contraction argument](chords.md#3-summing-all-distances-without-losing-a-logarithm), use the two-rail local count with the present inputs. Suppose the small disjoint replacements cover at least \((1-\tau)w\) of a parent of span w. As there, lose at most \(2\epsilon w\) to avoid the parent endpoints. The replacements have summed maxima at least \(a_0(1-\tau-2\epsilon)w\) for the fixed lower price ratio \(a_0>0\), including any used stems. Their interval has excess at least \(\nu a_0(1-\tau-2\epsilon)w-O(\epsilon w)\) by (2). Its width is at least as large. Add **the whole parent menu**, whose internal gaps are \(o(w)\) by (1), so the translates overlap and excess increases. This also works for the parent's sum with its own stem. The still uncovered rail costs at most \((\tau+2\epsilon)w\). Choosing \(\tau,\epsilon\) small gives the contradiction. Here different closed spans have different anchors, so the parent and all replacements do have their simultaneous price menus.

## 4. Completing the physical proof

In [two rails](two_rails.md) use a fixed closing pair of guards at any allowed prices. For every actual end-to-end route through the intermediate free system the sum of used maxima, including used stems, is \(O(D)\) under the indicated \(O(D)\) closure. Otherwise (2) gives an interval of excess tending to infinity relative to D. It also bounds the sum of all chosen pivot and partner maxima in the inversion cycle, using **all** traversed stem menus and leaving out both stems at a common anchored turn. The band isolation bound by the two-interval transversal applies with one representative per label, and the remaining simple projection has bounded circumference by the same calculation, now using diameter at most \(\nu s/100\) for a band s. The several-label theorem used inside the free system has just been checked in §§2–3. The monotone case is §1. These are all the price uses in [shared stems §§2–3](shared_stems.md#2-ordered-arms).

On a single cycle the remaining short spans of [shared stems §4](shared_stems.md#4-chords-on-one-rail) cost \(o(L)\) by the disjoint changes there, now using the positive margin in (2) in place of negligible minima. Throughout the choices are on whole arms. On the contacts of [rail systems §3](rail_system.md#3-a-simultaneous-estimate-for-different-anchors) the simultaneous charge is still \(ks=O_\nu(l+t+s)\), including the unused rail bill t and using (2) on every traversed stem. All projected-cycle arguments use sufficiently small bin diameters in terms of \(\nu\). In [rail systems §4](rail_system.md#4-all-labels-together), the disjoint replacement bound on each selected cycle likewise follows by (2), and the isolation count is the same. Thus the only uncharged starts are at most one mate per label outside L. This proves §1.
