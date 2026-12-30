# Linear terminal count with bounded multiplicity of exterior components

30 December 2026 UTC. This combines [power crossings](power_rail_count.md), [tripods](tripod_rails.md), [the existing grouped count](ordinary_log.md#counting-assigned-positions-before-using-any-minimality) and a divisor test on one entire off-path component. The bound counts ordinary individual lengths. It does not require a price cap, a bound on the number of feet per component, or a bound on how many incidences one component has at a fixed foot.

## 1. Statement

Take a finite simple dyadic-free graph G of order at most the [one-defect minimum](terminal_comparison.md) N. Fix distinct connected terminals and a longest simple terminal path P of m edges. Let K be the set of savings from m over all simple terminal paths, and let z count the vertices of G below degree three. Say an exterior component W, a connected component of \(G-V(P)\), has a foot at a site of P if there is any edge from that site into W. Put
\[
     D=\max\left(1,\ \max_{x\in P}
                         \#\{W:\ x\text{ is a foot of }W\}\right).
\]
Then, for an absolute C,
\[
                        m\le C\big(z+1+D(|K|-1)\big).            \tag{1}
\]
In particular bounded D suffices to guarantee linearly many lengths when \(z=o(m)\). The parameter D can be taken over only the retained supports in §3. Chords do not count toward D. High multiplicities **within** a single component are harmless throughout. Many different components meeting a common foot still cost D at the cut.

The argument uses the [site inequality](site_deficit.md) with its earlier written and computational inputs. The new order comparisons all use strictly smaller graphs even if \(|G|=N\).

## 2. A bounded divisor on one component

Let \(z_W\) be the number of sites below degree three in W **as measured in G**. Retain W with its incidences to its t distinct feet, and permit every simple ear through W with different feet. An ear of length p on feet \(i<j\) saves \(j-i-p\ge0\).

**Divisor lemma.** If \(t\ge z_W+3\), every positive integer g dividing all the ear savings divides two.

For an interior foot y (neither extreme), fix one neighbor w in W. Seek two paths from w to a left foot and a right foot, not visiting P internally and disjoint except at w. If they exist, with lengths r and s and ends \(x<y<z'\), the three ear prices between the three pairs are \(r+1,s+1,r+s\). Thus the extreme-pair saving minus the sum of the other two is two. In particular \(g\mid2\).

Otherwise there is a vertex \(h_y\in W-\{w\}\) separating w from all the other feet, when no use of y or of P edges is allowed. To see this merge the left terminal contacts into one sink and the right contacts into another, coalescing parallel terminal incidences for the single path test. Both sinks are reachable through W separately. The two-fan test at w gives either the desired pair or a one-site separator. That separator cannot be one of the sinks since the other is reachable without it. Let \(C_y\) be the component of \(W-h_y\) containing w. Its only neighbors outside in G are \(h_y,y\). It sees each, and no other foot.

If all sites of \(C_y\) are full, the piece with these two ends, keeping all incidences from \(C_y\) and omitting a possible direct edge between the ends, is a genuine nontrivial [two-terminal chain](general_pole_geometry.md#physical-bodies-and-decomposition). Indeed an off-chain piece and its one joint would violate the one-defect comparison, pruning a leaf if necessary. Internal bivalents cannot occur between successive bridges. A nonbridge block is needed since the open piece is nonempty and full. Each such block gives a [unit step](unit_passage.md), so there is a unit step from y to \(h_y\). Extend by one fixed passage through W from \(h_y\) to any other foot missing \(C_y\), possible by the separation and connectivity of W. Thus \(g=1\). The comparison is strict by omission of at least one site of P.

For distinct interior feet y and v with failed linkage tests, the open sets \(C_y,C_v\) are disjoint. Otherwise, since \(C_y\) contains a neighbor of y but \(C_v\) has none, connectivity inside \(C_y\) implies \(h_v\in C_y\). Likewise \(h_y\in C_v\). Their union then has no neighbor elsewhere in W, so is W, impossible as there is a third foot. Thus if none of the tests succeeds, the \(t-2\) interiors contain at least \(t-2>z_W\) distinct low sites, a contradiction.

For \(t=2,\ z_W=0\) the same conclusion holds, indeed \(g=1\), from the whole nontrivial chain between the two feet. These are the only two-foot components needed below.

### Saving a fraction of the span

Let S be the distance between the extreme feet. When \(t\ge2\) and \(t>64z_W\), some ear saves at least \(S/10\). For \(z_W=0\) this is [the full-component estimate](terminal_difference_measure.md#a-fixed-fraction-on-the-hull-of-any-full-component). We give the check with damage.

An extreme-to-extreme ear of greatest length has length \(S-\Delta\). Write M for the greatest saving of such an ear, so \(\Delta\le M\). By [the contact argument](two_band.md#a-contact-estimate-allowing-arbitrary-multiplicities), there are at most \(\Delta+1\) internal sites of the chosen ear reachable from intermediate feet without another visit to this ear. Indeed for an access of length r from foot j to index i, with x the left extreme, one has \(r\le j-x-i\le \Delta-r\). Assign each reachable index its least possible label j. Distinct assigned labels have disjoint open approaches, otherwise one could transfer the smaller label. For two different assigned labels their differences \(j-x-i\) increase strictly by longestness on the ear connecting those labels. Within one label the index itself distinguishes the differences.

Keep the chosen ear and all components of its complement **in W** seeing no intermediate foot, with every possible edge from them to retained sites. Keep all further edges on these sites except the direct edge of the two extreme feet if present. Each site off the chosen ear retains its original degree. On the ear at most \(\Delta+1\) interiors lose incidence, each keeping degree at least two. The total deficit of [the connected site comparison](site_deficit.md) is at most \(\Delta+3+3z_W\), including the two extremes. This graph is connected and strictly below N, since \(m\ge S\ge2\) and the only retained P sites are the two ends. The comparison gives
\[
       S-\Delta\ge2(S-M)+1-\tfrac32(\Delta+3+3z_W),\qquad
                  5M\ge 2S-7-9z_W.
\]
This suffices for \(S\ge5\), using \(S\ge64 z_W\) if \(z_W>0\). For smaller S, W is full. The [power comparison](power_ear_count.md#2-a-physical-application-including-arbitrary-two-contact-sides) gives a power-priced ear on some two feet. Its saving is positive, since equality would close a dyadic. This proves the assertion.

## 3. Marking and normalization

First apply [(3) of the ordinary spectrum count](ordinary_log.md#counting-assigned-positions-before-using-any-minimality), including its chord estimate. More precisely, at most \(O(|K|-1)\) P sites have a chord. Apart from the two terminal sites and at most z low sites, assign each remaining site to one component to which it has an incidence. If \(a_W\) sites are assigned to W, the cited tree count on assigned leaves gives
\[
                          \sum_W\lfloor a_W/5\rfloor
                                     \le 10^{84}(|K|-1).
\]
Hence components with \(a_W\ge5\) account for \(O(|K|-1)\) sites by \(a_W\le9\lfloor a_W/5\rfloor\) there. The components with a low vertex and at most four assignments account for at most \(4z\) more sites.

Retain just the **full** components with one to four assignments. All have two or more distinct feet, since a single-foot component together with the foot, pruning it if it is a leaf, contradicts N. Give each retained component one of its assignments as a mark. Marks are distinct. In a subfamily use P and the whole retained components with **all** their P edges, not just the edges at the marks. Include no other chord or component. Put Q equal to the savings set in this subsystem, \(q=|Q|-1\), and e equal to the number of marks in it.

In every nonempty subfamily \(q\ge1\) and
\[
                         \max Q/\gcd Q\ge e/80.                  \tag{2}
\]
In fact \(\gcd Q\) divides two by §2 applied at any one of the retained components. Greedily take disjoint closed spans of extreme feet in decreasing order of length. The other spans dropped on choosing a span of length S lie in its threefold enlargement, with at most \(3S+1\le4S\) sites. Thus the sum of selected S is at least \(e/4\). Take the individual savings of at least \(S/10\) in those spans, which add by physical disjointness. This proves (2). The damaged versions in §2 also permit assigning marks with an explicit local debit of \(64z_W\). We do not need that variant for (1).

## 4. A cut and the mark induction

Cut P at an edge. Use its left and right pieces as disjoint rails X and Y, with ends prescribed at the original terminals. A retained component straddles if its full span crosses the cut. Let the number of straddlers in a given subfamily be b and choose one power-priced ear in each by [the merger comparison](power_ear_count.md#2-a-physical-application-including-arbitrary-two-contact-sides).

* For those whose chosen power crosses the cut, choose one per distinct left tip. The [unequal-power rail estimate](power_rail_count.md) gives at most \(O(q+1)\) such representatives, so \(O(D(q+1))\) of these components.
* If the power has both feet on the same rail, choose an additional foot on the opposite rail. Reach a first interior site of the power ear from that foot, through W, obtaining a physical tripod. The same-rail leg price is different from its span by the dyadic exclusion. Separate the two possible orientations, then greedily choose tripods with disjoint feet, losing a factor at most \(3D\). The [two-rail tripod count](tripod_rails.md#arbitrary-tripods-with-two-x-feet) gives \(O(q+1)\) chosen tripods per orientation. In both tests any simple path in the chosen subsystem is still available in the full subsystem.

Thus \(b=O(Dq)\) since \(q\ge1\) in any nonempty subfamily. Apply the [mark induction](volume_spectrum.md#an-induction-on-marked-positions) with \(F=C_1D\), using (2) and this cut count. In detail a smallest violation of \(e\le100Fq\) has a cut after its median mark. Less than \(e/100\) marks belong to straddling supports, so two smaller systems with at least \(0.48e\) marks each remain. Their savings add physically by the fixed cut edge. The residue argument of the cited proof applies to these two sets, since their normalized diameters are at least \(0.48e/F\) by (2). This excludes the violation. Each retained component paid for at most four assigned sites. Adding the sites paid before marking gives (1).

## 5. More precise multiplicity scope

One needs D only at the cut, and different choices of footprints are possible at different cuts, even within the same subfamily. It suffices to partition the straddlers into \(O(D)\) classes distinguished by a crossing power with distinct first tips or a strict tripod with distinct feet. This is where the proof still needs control of many components touching one vertex.

For example (1) gives a linear count on every ordinary body with bounded D on one longest terminal path. When applying [width descent](hereditary_width.md) to a class with such a uniform bound, condition 1 there is automatic at all sufficiently large prices after reducing \(\alpha\). Without that bound, a sparse-menu growing sequence must have unbounded numbers of **different** exterior components at some path positions. This does not itself force marked branches of macroscopic price.
