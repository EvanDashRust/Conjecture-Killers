# Logical localization without any raw interval assumption

30 December 2026 UTC. Written consequence of [mixed-score ordering](mixed_score_ladders.md), [the six-port links](linear_word.md), [long windows](long_ear_windows.md), the [bare order bound](embedded_loss.md) and the original physical comparisons. We use the actual score-maximizing circuit C of the first reference, in a proper or otherwise qualified opening with a logical circuit of length at least \(cM\), c fixed and positive.

## 1. Statements

At bounded maximum logical degree \(\Delta\) of the chosen opening, any family of vertex-disjoint C-ears with at least h **logical edges** each has size
\[
                           O_{\Delta,c}(M h^{-1/100}) .         \tag{1}
\]
Every statement involving a matching includes the tips. This bound allows entirely bare paths. It does not include a family of direct chords of high price on the strength of their price alone.

In particular for every fixed \(\epsilon>0\) there are logical regions U containing all but at most \(\epsilon M\) sites of C, with at most \(\epsilon M\) vertices adjacent from outside and with order at most \(C_{\epsilon,\Delta,c} M\). The regions can be chosen entirely within a fixed logical distance from C. Moreover at uniform C roots the logical local limit almost surely has every off-line edge on a **finite** path between different line sites, open interior off the lines. The two line sites can be on the same line.

## 2. A cut for cost ladders, without bounded degree

First consider disjoint C-ears of score at least H, each with a nonbare slot. Use H sufficiently large and at most a constant times M. From [mixed score ladders](mixed_score_ladders.md) we lose \(O_c(M H^{-1/100})\) and obtain that many ordered ladders with all rails disjoint. Split the ladders into shorter windows by cutting each rail into successive bins of score diameter at most \(B=\lfloor H^{1/4}\rfloor\).
 Each bin pair in a ladder is a consecutive list, and can be trimmed to the hulls of just this list. The number p of windows is \(O_c(M H^{-1/100}+M/B)\), since each transition advances on one side or both and the score cost of the rails is \(O_c(M)\). Drop lists of fewer than forty rungs at a cost of \(O(p)\). All the remaining windows have disjoint rail intervals.

There is a set S of \(O_c(M H^{-1/100})\) actual sites, including both marker ends, such that after ignoring \(O_c(M H^{-1/100})\) more rungs we have the following.

* Each remaining rung misses S. If its open interior is nonempty, it lies in one component E off \(C\cup S\). All these E are different, and their contacts on \(C-S\) are confined to the two rails of their own window.
* Direct chords need no component in this assertion. The claim is about contacts with the rim, not distances to S.

Here are the details of the transfer from [the off-rim cut](long_ear_windows.md#a-cut-of-actual-vertices). No two rungs with open interiors in one window have interiors in the same off-C component. Otherwise take a trimmed link between them. With the appropriate tails of the rungs this gives two separate proper same-rail ear tests. Their score sum is at least \(2H\), yet maximality of C bounds it by \(2B\). The same argument applies when either of the two designated rungs has a single interior vertex.

A disjoint list of links from distinct rungs to C outside their respective windows costs \(O_c(M/H+p)\) under the conditions of that cut. Each starts at a rung tip using a part of the rung, and meets at most two further designated rung interiors, each in another window. Thin source ranks to spacing and end margins of sixteen. Activate each window with probability one half, asking the start window to be active, all other windows used to be passive and the destination not on active rails. A constant fraction survives.
 Delete the retained source rungs from the active rung lists and keep their link portions as chosen. The [six-port selection](linear_word.md#3-ladders-on-a-rim-or-an-optimal-packing) applies since all other rung interiors in active windows miss the surviving links, and the margins after deletion exceed six. Each full rung used on the resulting simple circuit costs at least H in score. This proves the link bound.

Now mark one interior site of each nondirect rung. In the graph off C every packing of disjoint paths between distinct marks has size \(O_c(M/H+p)\). Indeed trim from an oriented start up to the first hit on another rung and start the resulting segment at the last visit to the initial rung. Keep by coloring a constant fraction going from red to blue rungs. Extend at the red start to a tip. At a blue target with one arrival extend also to a tip, and at one with multiple arrivals pair consecutive hits on the blue path, dropping at most one hit. All involved rungs of one new link are in different windows by the component assertion above. The link test therefore applies, including when the target is another red tip. The [marked-leaf forest proof](long_ear_windows.md#a-cut-of-actual-vertices) gives \(O_c(M/H+p)\) deleted actual sites off C separating all surviving marks. Include the two marker ends and discard hit rungs. It is also harmless to discard windows now below forty intact rungs for the next test, at cost \(O(p)\).

For the distinct surviving off-rim components, make the bipartite graph to their surviving contacts on C **outside their own rail pairs**. Any matching gives disjoint links to such contacts up to a factor three, by avoiding the conflicts between distinct sources and distinct destinations at C. The approach to a rung stops at its first hit. No other surviving rung is met internally. Earlier discarded rungs are no longer designated. The same link test bounds the matching. Take both ends of a maximal matching, adding the C sites to S, discarding matched source rungs and rungs with a tip hit. This proves both cut claims with the stated size.

## 3. Long rungs at bounded logical degree

Now suppose logical degrees are bounded by \(\Delta\) and every ear in the matching has at least h logical edges. First keep only the ones with some nonbare slot and apply §2 at \(H=h\). For large h all survivors have interiors. Every surviving component E touches S by the [middle-site argument](long_ear_windows.md#each-surviving-component-reaches-a-label). We recall it because the score differs from the logical length.

Otherwise from a middle site w of the original rung take a three-fan in the completion to C with distinct first contacts. Its paths stay in E until the contacts, since E has no S neighbor and the marker ends are in S. Two reach the same window rail. The resulting proper passage Q through w has score at most B by maximality, hence length at most B. Suppose this rail contains the a tip of the original rung P. From one endpoint of Q to the first hit of P the hit is at most B steps along P from a. Indeed if the endpoint is a this is immediate, and otherwise joining to the P prefix gives another same-rail ear. Between consecutive common sites in P order the P segment has at most B steps, since it can replace the corresponding portion of Q, reversing if necessary. Its interior misses Q. Each test still has only its two ends on C. Thus w lies within \(B+B^2\) of a by \(|V(Q)|\le B+1\). This contradicts the distance from the middle to either tip, at least \(\lfloor h/2\rfloor\).

So there are at most \(\Delta|S|\) surviving rungs, proving (1) for all such adjustable paths.

For entirely bare paths apply the method of [the two-rail tail bound](two_rail_tails.md#3-a-long-bare-family-pays-by-activation-or-damage), with the **whole of C** deleted instead of two rails. We give the changes. At one dyadic length class \([D,2D)\) with k such paths, middle sites stay \(d=\lfloor\theta D\rfloor\) from their tips. Pay \(M+2kd\) for the deletion of C and the exterior portions.
 In the residual graph let t be the maximum packing of paths between distinct middle sites, with open interiors off those sites, using a nonbare slot. At least \(t/(4D+1)\) such paths give disjoint C-ears of length at least \(2d\) with a nonbare slot. We use the same two exterior portions of a single old path when both contacts are on it. For contacts on two paths take one exterior portion at either end. The old paths are disjoint, so the final tips are always distinct. Thus
\[
                   t\le C_1D M(2d)^{-1/100}.
\]
Cut at most \(2t\) sites by the same marked-path transversal, including deleted logical terminals if necessary, and add the marker ends. The bare core count (6) there yields
\[
                    kD/2\le C_2\Delta (M+kd+t).
\]
Choose fixed \(\theta>0\) small enough, then sum \(k=O_{\Delta,c}(M D^{-1/100})\) over the dyadic floors. This proves (1).

## 4. Localization and visible paths

Let h be large and fixed. Use as marks all logical vertices at distance at least h from C, and use all sites of C as terminals. By (1) and the [marked-path transversal](https://arxiv.org/pdf/2009.12230v2#page=3) some \(O_{\Delta,c}(M h^{-1/100})\) sites meet all terminal paths visiting such a mark. Add the two marker ends. Take the induced return core on all surviving C sites after this deletion, including singletons. Every nonterminal retained lies on a C-ear avoiding the deletion, by cutting at successive terminal hits. Thus the retained set U is within distance h of C, and has order \(O_{\Delta,h}(M)\). Every outside component in the remainder touching U has just one joint there, so has an incidence to the deletion by 3-connectivity. Their number is at most \(\Delta\) times the deletion size. Hence the outside vertex boundary of U, as well as the count of sites of U with incomplete stars, is \(O_{\Delta,c}(M h^{-1/100})\). Increase h to meet any prescribed tolerance.

Take a local limit rooted at a uniform C site, with oriented C and all these region flags at a sequence of tolerances tending to zero. Bounded degree gives subsequences and the surviving C sites form a system of disjoint lines. Root transport between all their sites holds by finite counting, as in [the line-root transfer](line_tight.md#transfer-of-the-elementary-limit-tests). For any nonempty finite set there are at least three distinct outside neighbors, since the bounded neighborhood transferring it misses the marker ends almost surely and the completion has other sites outside. This applies throughout the component.

Write V for the union of the line sites and all finite paths between different line sites. Every component outside V has just one joint on V, and every edge within V is used on some such path. These are the finite return-core properties also in this locally finite graph. Indeed for any finite number of the witnesses one can use their finite union and any disputed extra path for the disjoint-approach test. Every component outside V must be infinite by the preceding neighbor test.

To rule out such components use [line intensity](line_intensity.md). Assign sites to their nearest line sites, splitting ties. For each fixed h, the intensities of U and its outside boundary are bounded by the respective limiting finite counts divided by m, by truncated local transfer. In particular boundary intensity tends to zero and every fixed ball at the root lies inside U with probability tending to one. Every site of U is within h of a line site by the finite distance bound.

Any joint in V incident with a component outside V and lying in U must therefore have an outside-boundary site in that component. Indeed all paths to line sites from the component pass through that joint, and the infinite component reaches arbitrarily far from it. Distinct joints use disjoint components. By all-vertex transport, sending a unit to each such joint from the nearest eligible boundary sites within one chosen incident component (using independent tie-breaks), their intensity is at most the boundary intensity. Thus with probability tending to one no joint of this kind lies in any fixed ball at the root. This rules out every component outside V. Cutting paths at consecutive line visits proves the asserted edge property.

This proves localization in the logical graph. It is not yet a finite mean bound on physical volume over an entire neighborhood. In particular slots of unbounded order on very short chords need separate treatment.
