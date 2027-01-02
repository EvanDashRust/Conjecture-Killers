# Long paths after deleting an arbitrary single vertex

2 January 2027 UTC. **Conditional theorem.** The scale used here is the order bound h. All local graphs have real unit lengths. This combines [Mabel's decomposition of a specified path](https://github.com/EvanDashRust/Conjecture-Killers/blob/183f2213e1f34dd7067d42e2abe523aa5914585d/Research/Erdos64/work/mabel_ii/expansion/path_sections.md), [EndAccessChain](EndAccessChain.md) and an order descent. This version permits both cutvertices and a loss of arbitrarily many incidences at one site.

## 1. The claim and its interpretation

Let F be finite, simple and connected with different s,t. Add a vertex x, possibly isolated, and specified edges to F, obtaining a simple dyadic-free graph of order at most h and at most \(2N\). Write

* \(d,p\) for the minimum and maximum simple s,t lengths in F,
* \(c=\max(3,\operatorname{circ} F)\),
* z for the number of sites of F below degree three **with their x incidences counted**.

For each fixed \(\sigma>0\), along any such sequence with \(h\to\infty\) and
\[
                            p\ge h^\sigma c(1+z),               \tag{1}
\]
the actual F menu contains a full interval \([l,u]\) with
\[
            l\le d+o(p),\qquad u\ge p-o(p),\qquad
                                 u-2l\ge\alpha p               \tag{2}
\]
for some fixed \(\alpha>0\) independent of \(\sigma\). In particular if there is a genuine exterior of price \(b=o(p)\) for s,t, in the same dyadic-free host, (1) is impossible. The exterior may use x. This statement does not assume any uniform constant for a growing choice of the exponent.

Use the geometry of path_sections §§1–3, the local damaged slope, unit and linear cardinality estimates of LongPathSurplus §2, and **all** matching, service and arithmetic inputs in EndAccessChain with the grid join specified below. The conclusion goes beyond applying a price estimate after counting x itself as one low site. The actual output paths avoid x entirely.

## 2. Parameters and genuine sections

It suffices to use \(0<\sigma<1/4\). Keep the original h throughout. Set
\[
       q=\sigma/4,\qquad \omega=q^2/100,\qquad
                    J=\lceil3/q\rceil .
\]
We may be in a descendant of the initial problem, at depth j through J. Its connected graph is a subgraph of the initial F with the same available apex x, current low count at most \(z+4j\), and terminal maximum \(p'\ge p h^{-2j\omega}\). In the following calculation use P for a **current** longest path, \(m=p'\), \(d'\) the current distance, and c from (1), still an upper bound for the current circumference. Set
\[
                  H=\lceil m h^{-q}\rceil,\qquad
                  T=\lceil m h^{-\omega}\rceil .
\]
In particular \(c(1+z+4J)=o(H)\), \(T\ge 4H\) eventually and \(T=o(m)\). The exponent check is \(2J\omega+q<\sigma/2\). The number of steps of descent is bounded before taking limits.

Use the path panels of path_sections §1 on this graph, at these terminals. Take successive pairs of split transitions on P about H apart, with about \(20c\) space between consecutive pairs. For instance use targets
\[
      10c+i(H+20c),\quad 10c+i(H+20c)+H\quad(i=0,1,\ldots)
\]
stopping when the second target exceeds \(m-10c\), taking the first transition at or above each target within \(3c\). Each section \(F_i\) consists of the whole middle strip of panels for that pair, retaining all their actual edges. Its poles are the first P visit to the earlier boundary and the last to the later boundary.

By path_sections §§1–3 the following hold for the **same** list:
1. Each section is connected. They are vertex-disjoint. All choices of through transits concatenate to a simple path using the intervening fixed P pieces. The latter, including both end remainders, cost \(O(H+mc/H)=o(m)\). The original P portion need not be inside its section.
2. Each through maximum \(b_i\) satisfies \(b_i=H+O(c)\). The minima \(a_i\) have \(\sum a_i\le d'+O(mc/H)\). Indeed use the portion of an actual shortest path between its two transitions, adding costs at most c at either boundary by the true two-site connection inside the strip. The transition intervals on that shortest path are ordered and nonoverlapping.
3. Each section with the original x incidences, omitting any at its two poles, has at most \(z+4j+6\) sites needing payment outside x. Only the two boundaries of size at most two can lose incidences to other panels. The same boundary bound four holds on every union of consecutive whole panels, including any intervening strip. The two further payments above allow both local poles.
4. A section can be used with a partial access from a pole to x. The fixed intervening part of P avoids both neighboring sections except at its two contacts, by the first and last visit rule. If the other pole happens to be visited in such an access, this causes no contact with the **intervening** P portion on the one side being used.

There are \((1+o(1))h^q\) sections. At most four can have order plus one at least N, by disjointness and total order at most \(2N\), at large h in a sequence satisfying (1). Indeed (1) forces \(N\to\infty\). Leave these unchanged or at their actual maximum and do not use their comparison estimates.

## 3. Large access forces a much smaller problem

A long access is a simple path in a section from either pole to the omitted site x, costing more than T using an actual last incidence. Its last ordinary site v is internal to the section. It cannot be the other pole because the through maximum is \(H+O(c)\). From **either** pole to v within this section the maximum is at least \(T-1-b_i\), by the triangle inequality for longest paths on a connected graph.

If a fixed positive fraction of the sections admit long access, pair them consecutively in their order, using disjoint pairs. For a pair take the connected strip from the first section's left split through the second's right split, with all intermediate panels. In this strip connect their two chosen last sites by taking the first long choice from v to its right pole, the original P gap to the second left pole and then the second long choice to its last site. When there are intermediate panels the P gap may also use their untouched P spans. The gap stays in the strip by panel monotonicity and avoids both chosen sections internally. Thus this is a genuine simple path costing at least \(T\) eventually. The terminals have the true two-edge exterior through x.

These strips are mutually vertex-disjoint by the transition gaps. Keep one of minimum order, retaining every actual incidence to x inside it. It has at most \(h^{-q/2}\) times the current order off x for large h. Its terminal maximum is at least \(m h^{-2\omega}\), its circumference is no larger and its count below three has risen by at most four. Thus it is a valid next problem with a **two-edge real return**. No long access from that strip is being used to restore its stars. All incidences were retained in taking the entire strip.

It remains to prove (2) at the current scale when only \(o(h^q)\) sections have long access. Keep those and the comparison exceptions at arbitrary fixed through maxima. Their total cost is \(o(m)\). Everywhere else EndAccessChain applies, since \(b_i\asymp H\), \(H\ge h^q\) eventually and \(c(1+z+4J)=o(H)\). Use a fixed \(\eta<\omega/10\) for that note. Choose one baseline path per section. Use its offered traversal in the offers case and a longest path otherwise. All those choices are independent. The whole baseline length W is between \(0.98m\) and m eventually. Record the baseline coordinates of the starts of the sections, which are spaced by at least \(H/2\).

## 4. The spacing fact used twice

Suppose there are at least \(\delta m/H\) indicated sites at coordinates in \([0,m]\) with spacing at least \(H/2\), for fixed \(\delta>0\). Fix a residue recurring at arbitrarily large powers modulo a fixed positive g. For every sufficiently small fixed \(\theta>0\) we can find two indicated sites at distance \(\Delta\) and an eligible power P* with
\[
        P^*\gtrsim_{\delta,\theta,g}m,\qquad
                    P^*+\theta P^*\le\Delta\le P^*+6\theta P^*
\]
and at least \(\delta' P^*/H\) indicated sites strictly between them. Here \(\delta'>0\) is independent of sufficiently small \(\theta\) and may depend on \(\delta,g\).

For detail choose a dyadic integer A with \(4/A\in[\theta,2\theta)\) and use the two cells with indices zero and \(A/4+2\) in a partition of a length \(4P^*\) interval into A equal half-open cells. The distance of any points in the two cells lies in the required range. To find such an interval start with an eligible power whose fourfold length covers \([0,m]\) with bounded excess factor depending only on g. Eligible powers recur with bounded exponent gaps by eventual periodicity modulo g. Density means count times H divided by length. The initial density is at least some fixed \(\delta_0>0\) depending only on \(\delta,g\).

Whenever a cell has density above \(1+1/(2A)\) times its parent, pass to that cell and then to a subcell of maximal density at the next smaller eligible fourfold length, choosing the largest that fits. This partitions exactly by dyadic divisibility. The length factor is bounded at every step for fixed A and g. The number of steps is bounded in terms of those fixed constants because density at such macroscopic lengths is at most three by spacing. More explicitly after a fixed number of increases the formal lower bound would exceed three while the interval is still of length at least a fixed positive multiple of m. Thus at some step all cells have density at most \(1+1/(2A)\) times the parent. Their average forces each to have at least half its density. Use the two indicated cells. The intervening cells give the rank bound with, for example, \(\delta'=\delta_0/3\). In applications choose \(\theta\) small after all density and width coefficients, then use \(T=o(m)\) even at this fixed small length fraction.

## 5. No positive proportion of the changing-end sections

Suppose a fixed positive fraction belongs to the changing-end alternative. Use [radial_long_chain §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/183f2213e1f34dd7067d42e2abe523aa5914585d/Research/Erdos64/work/mabel_ii/expansion/radial_long_chain.md#5-joining-the-grid-at-a-scale-much-larger-than-one-piece) with the local data already verified in EndAccessChain §4. We specify the selection and the only global requirements here.

Keep a common dyadic \(B\le b_i<2B\), dyadic span S, orientation of the end correction, difference gcd \(g<2000\), recurring residue \(l_i+r_i'-b_i\bmod g\), and initial-position-plus-left-access residue modulo g. For the latter use positions measured from the end matching the chosen orientation, reversing the entire chain if necessary. This retains \(\gtrsim m/(B L^2)\) sections with \(L=\lceil\log_2(4+h)\rceil\). The positions are spaced by at least B since the indicated sections use their maxima. The height parameter \(M=W/B\) is polynomial in h and at least \(h^{q/2}\). Also \(W/T\ge h^{\omega/2}\).

The residue growth scan of [Astra apex_grid_join §§2–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/apex_grid_join.md) uses only the local alternatives, not the end sizes. In blocks of \(\lceil L^{90}\rceil\) indicated terms it keeps an end with earlier helpers producing a grid of width \(S L^{499}\), step at most \(4L^{60}\), at cost within \([-O(S L^{90}),T+O(S L^{90})]\). Other blocks supply intermediate savings and the reserved residue representatives. Consequently for retained ends i before j at retained rank gap \(u\ge L^{1000}\), with starting-position difference \(\Delta\), every price in the common recurring residue in
\[
                       [\Delta-u B/L^{182},\ \Delta-T L^{511}]
\]
occurs on a true cycle through x. This is the T version of the grid extension in the cited Mabel §5. All unselected baseline prices between those ends are fixed inside \(\Delta\). In particular the intervening lengths need not consist primarily of changing-end terms.

The dyadic spacing argument in that same section applies: the retained count is at least \(M/L^{192}\), and even after \(O(\log L)\) rounds with scale shrinkage polynomial in L per round the scale is \(W\exp(-O((\log L)^2))\gg T L^{1200}\). Thus an eligible power is attained, a contradiction. The small total of fixed portions in the original long-chain theorem is used there to obtain many matching terms in its §3. We started this case with an explicit positive fraction, so do not reapply that counting inference.

## 6. No positive proportion of dense sections with a station

Otherwise suppose a fixed positive fraction has dense menus and a station as in EndAccessChain §1. Fix a common g, recurring residue and initial-position-plus-left-access residue. These cost fixed factors. The baseline is at maximum in these sections. The closing price via two such stations is the difference of start coordinates plus \(r_i'-b_i+l_j\) at the ends, with any intermediate baseline changes added. Its residue is the recurring one when those changes are multiples of g.

For any indicated pair at distance \(\Delta\gtrsim m\) and rank gap \(k\gtrsim m/H\), the intermediate indicated menus have widths \(\gtrsim H\). Subtract their maxima and take savings, then divide by g. The resulting sets generate the integers, have widths at most \(2H\) and their three-positive one-negative signed cardinalities exceed a fixed multiple of \(H^{1-\eta}\). The sum fills its integer hull up to \(o(m)\) loss at either end. Here is the numerical justification. For every modulus \(2\le v\le2H\), the residues of three differences of any one such set occupy \(\gtrsim v/H^\eta\) classes by the range bound, since they include a translate of its indicated signed set. By [mode_reserve §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/mode_reserve.md#2-common-modulus-reduction), before half coverage the occupancy grows per addition by a constant times the smaller of current occupancy and \(v/H^\eta\). Thus \(O(H^\eta+\log(2H))\) additions exceed half coverage simultaneously for every modulus. Two such batches give full coverage. Take four batches for the two sides of the ordinary interpolation argument, assigning the other menus to balance widths. Each added menu then increases cardinality by its normalized width via its two extreme options and the residue representatives. Each side has \(O(H(H^\eta+\log(2H)))=o(m)\) holes. Adding the two sides fills the asserted middle by counting representations. There are enough intermediate indices since \(\eta<q\).

This gives the full recurring residue from \(\Delta-\rho kH\) through \(\Delta-o(m)\), for a fixed \(\rho>0\), since the two end costs are \(O(T)=o(m)\). Use §4, taking \(6\theta<\rho\delta'/2\). The resulting power contradicts dyadic freeness. The signed cardinality is used only for the integer growth argument.

## 7. The offers cannot fill a long stretch

It remains to rule out a positive fraction of the offers sections. The dense and changing-end exceptions and the fixed exceptional sections now number \(o(m/H)\). Call the other, non-offer sections ordinary. Consider **any** interval in the baseline of length \(w\gtrsim m\), dropping the at most two sections straddling its ends. Each complete offers section there supplies at least \(0.9\) times its actual baseline length in offers. The groups of possible size two have disjoint supports off the baseline and x. Open arms cannot use another pole or another section; all preserved connectors miss the interiors.

At an offer of power p at position i put the two integers \(i+p,\ i-p+U\) with U a power strictly above \(4T\) and at most \(8T\). A collision from different groups gives a real dyadic using either twice the larger power or U, as in radial_long_chain §3. At the same position and price two distinct groups cannot both use the same direct edge. Within one group at least three images remain for two offers. Thus there are at most \(2(w+U+1)/3\) offers here. Since \(U=o(m)\), the complete offers sections cover at most \(0.75 w\) at large h. Apart from \(o(m)\) lost price in all the other exceptions, connectors and end sections, a fixed positive fraction of every such interval must therefore be in ordinary sections. The bound is uniform for each prescribed positive lower fraction of m.

If a positive fraction of sections supplies offers, take their starting coordinates as the points in §4 with modulus one. Choose one offer on each of the two resulting end sections. Use the corresponding accesses to x, with both prices through T (at a pole one may use the full traversal and the arm). This changes the baseline difference by \(O(T+H)=o(m)\). The intervening ordinary sections have combined width at least a fixed multiple of \(\Delta\), since each has width a fixed fraction of its maximum and they carry a fixed fraction of that length. By the linear cardinalities and unit steps, uneven interpolation loses only \(O(H)=o(m)\) at the ends. These ordinary options alone therefore give **every** integer from \(\Delta-\rho'\Delta\) to \(\Delta-o(m)\) for a fixed \(\rho'>0\). Choose \(6\theta<\rho'/2\). Again the indicated power is attained. This step avoids assuming that a global fraction of armed sites supplies near-total service on an arbitrary subsequence.

## 8. End the descent

Only \(o(m/H)\) sections are now outside the ordinary alternative. Keep all exceptional ones at their maxima. The ordinary sections have summed maxima \(m-o(m)\) and summed minima at most \(d'+o(m)\). Their through menus have linear cardinality and unit steps. Uneven interpolation, since individual maxima are \(O(H)\), gives an interval from their summed minima up to the sum of their maxima with \(O(H)\) endpoint losses. They have \(b_i-2a_i\ge\delta b_i\) for a fixed \(\delta>0\). Reattaching the fixed sections and connectors proves (2) at the current problem with any sufficiently small fixed \(\alpha\), for example \(\delta/4\).

In a denial sequence choose a subsequence at each stage with either a positive fraction of long accesses or a vanishing fraction. In the vanishing case §8 contradicts denial at the original problem, or gives a dyadic via the actual two-edge exterior of a descendant. In the positive case §3 gives the next problem at a reduction factor \(h^{q/2}\) in order and loss at most \(h^{2\omega}\) in maximum price. After J such steps the order would be less than one, impossible. The comparisons were always at the individual sections below N, and the physical order limit \(2N\) was used only to discard at most four sections per generation.

This proves (1)–(2) with no assumption on the degree of the omitted vertex. The small-circumference condition is essential to the section construction and the representative-transit bound. Large internal cycles of the order of the terminal price can evade both.
