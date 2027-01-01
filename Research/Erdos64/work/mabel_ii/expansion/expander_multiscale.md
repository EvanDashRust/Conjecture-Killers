# Expansion at the scale of two short routing costs

1 January 2027 UTC. This sharpens [the first power improvement](expander_power.md). The new ingredients are the [simultaneous source packing and short fans](expander_short_fans.md), [avoidance of long linkages](expander_hazard.md), a two-image bound *inside one successful fold*, and localization by a vertex cut instead of one metric sphere. There is a [divergent defect ratio for expanding blocks](expander_escape.md) and a [partition at the same exponent](expander_steeper_partition.md). See also the [logarithmic endpoint](expander_endpoint.md), [direct block input](expander_block_input.md) and [network audit and replay](expander_network_review.md).

## 1. Setting

Let \(\delta>0\) be the exponent of [the all-scale disjoint path estimate](../../astra63/all_scale_paths.md#1-the-result), decreased to at most \(1/10\). Fix
\[
    0<\sigma<2\delta,\qquad a=1/(3-\sigma),\qquad
    \sigma/2<\rho<\delta,\qquad
    0<\eta<\min(2\rho-\sigma,\delta-\rho).
\]
Use the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction) N, possibly infinite. Every simple dyadic-free graph of order \(2\le u\le2N\) with d sites of degree below three satisfies
\[
                 \boxed{\operatorname{exp}(X)
                      \le C_\sigma(d/u+u^{-a}).}                  \tag{1}
\]
Expansion counts outside vertices at sets of order at most half. In particular an ordinary global minimum of order n satisfies the upper bound \(O_\sigma(n^{-a})\), since \(n\le2N-1\). Dependence on the all-scale estimate remains unevaluated.

The structural proof first uses a **2-connected** X of order \(u\le2N\), marked at all low sites and possibly elsewhere. Assume
\[
  u^{1/4}\le t\le C_0 u^a,\qquad
  \operatorname{exp}(X)\ge1/t,\qquad d\le C_1 u/t,
\]
where now d counts all marks, and \(C_0,C_1\) are arbitrary fixed positive constants. Take \(t\) integral. Write
\[
   L=\lceil\log_2(2u)\rceil,\quad r=\lceil t^{1-\rho}\rceil,\quad
       f=\lceil u/t^{1+\eta}\rceil.
\]
All estimates below are for growing u. In particular \(L=O(\log t)\),
\[
  r^2=o(f),\quad t^{3/2}L=o(r^2),\quad
  fL^2=o(u/t),\quad u\gtrsim t^{3-\sigma}.
\]
We retain the distinction between actual supports of costs \(O(r)\) and the few operations with cost \(O(tL)\).

## 2. Individual starts and long disjoint paths

Every family of \(O(u/t)\) disjoint simple paths in any subgraph of X has total order \(O(u t^{-\delta})\). Apply the all-scale estimate to the **original** 2-connected X, since \(1/N\le2/u\). In particular any family of disjoint paths each of order at least \(r/2\) has size
\[
                         O(u/t^{1+\delta-\rho}).                  \tag{2}
\]
First it has fewer than \(\lceil u/t\rceil\) paths eventually by testing just that many, since \(r\gg t^{1-\delta}\). Now divide the all-scale estimate by \(r/2\).

Use any subgraph of order \(v\ge0.8u\) and expansion at least \(c/t\), c fixed positive. Repeat [the individual averaging proof](expander_sparse_buffers.md#2-a-near-uniform-endpoint-from-most-individual-starts) on this subgraph. The sign and median argument uses \(O_c(tL^3)\) rounds. Each round has only \(O(u/t)\) disjoint paths. Total expected length summed over all initial particles is therefore \(O_c(u t^{1-\delta}L^3)\), while total visits to any one site are \(O_c(tL^3)\). Endpoints from each individual start before truncation have probability within \(u^{-2}\) of \(1/v\) at each site. Erase loops and call a start good if its expected length is at most \(r/100\). All but \(O_c(u t^{\rho-\delta}L^3)=o(u)\) starts are good. Condition at the good starts on length at most r. These individual laws have
\[
 \begin{split}
 &\Pr(\text{end}=y)\le 3/u,\qquad
        \sum_{x\ {\rm good}}\Pr_x(y\text{ visited})\le C_c tL^3,\\
 &\Pr_x(\text{end in }S)\ge |S|/v-1/100-1/u
                         \quad\text{for every set }S
                         \text{ in the subgraph}.
 \end{split}                                                     \tag{3}
\]
For a start minimizing the untruncated expected length the radius-r ball misses \(o(u)\) sites of this subgraph, by the same argument. There is no assertion about the diameter of every such subgraph.

## 3. The trees

For a graph I of order at least \(0.95u\) and expansion at least \(c/t\) use the [preorder construction](expander_sparse_buffers.md#3-compressing-the-supports-without-losing-the-endpoint-law) with windows of \(b=\lceil tr L^6\rceil\) and \(k_0=\lceil rL^4\rceil\) sampled good starts per eligible window. For nonnegative weights of total \(Y\le10(r+1)\) this yields a connected buffer B with
\[
 \begin{split}
      &|B|=o(r^2),\quad \operatorname{diam}_B(B)\le2r,\quad
                                    w(B)=o(1),\\
      &\Pr(y\text{ visited})\le 1/(rL^2),\quad
       \Pr(\text{end}=y)\le3/u,\quad \text{length}\le r
 \end{split}                                                      \tag{4}
\]
for its mixed law of paths from B in I.

Indeed delete the \(\lfloor cu/(2^{12}t)\rfloor\) heaviest sites and quarter-prune as in the earlier construction, decreasing c to at most one. Keep just the breadth-first tree on a radius-r ball missing \(o(u)\) further sites there, by §2. Its order exceeds \(0.8u\), its weights are bounded by \(O_c(tY/u)\), and its height is at most r. The good starts and path laws still refer to the **original I**. Many full windows have at least \(b/2\) good starts and weight at most \(10bY/u\). Sample each start with replacement among these good sites. By (3) the mean of its visit probability at one site is \(O_c(tL^3/b)=O_c(1/(rL^3))\). The [exponential moment test](expander_sparse_buffers.md#3-compressing-the-supports-without-losing-the-endpoint-law) at threshold \(k_0/(rL^2)\ge L^2\) gives the simultaneous bound in (4) for an equal mixture of \(k_0\) complete individual laws.

The portions of their ancestor trees inside all chosen windows split into \(O((u/b)k_0)=O(u/t)\) disjoint paths, by the leaves of the individual window forests. Thus some window costs \(O_c(b t^{-\delta})=o(r^2)\) sites there. Add its at most r shared ancestor sites. The weight of this whole tree is
\[
             O_c((b+rt)Y/u)=O_c(t r^2 L^6/u)=o(1).
\]
This gives (4). Multiple choices use fresh quarter-rate pruning off the earlier new trees, with weights the sum of the earlier laws' visit probabilities including those of the two old held trees. Up to four new trees and these earlier laws fit in the weight bound. Losing \(O(t r^2)=o(u)\) sites in those auxiliary prunings is harmless. Each earlier law meets any new tree with probability \(o(1)\). All laws here concern paths from **some** tree site. To use one from the actual held contact, trim its path to its last tree visit and reach that last visit internally before taking the remaining suffix.

## 4. The stable trial

Use the [central construction and link integer](expander_finite.md#2-geometry-and-the-integer) for each working induced graph of order \(u-o(u)\) after cumulative pruning at the fixed floor \(1/(4t)\). The open parts of the links and the hanging groups have order at most \(8t\), the skeleton T is 3-connected with at least \(u/(32t)\) anchors, and those anchors are inherited under subsequent working restrictions. The integer H is at most \(16t+2\), increases by divisibility, and is the gcd of all actual lifts of simple skeleton cycles. A single labeling \(\phi\), \(2\phi=0\bmod H\), gives length \(\phi(x)+\phi(y)\) modulo H for every simple path between distinct anchors in the current graph.

Stabilize H by allowing f explicit deletions per operation with cumulative pruning in arbitrary batches. Each operation strictly raising H at least doubles it. The [quarter-rate proof](expander_finite.md#3-a-budget-depending-on-the-modulus) gives, through stabilization to E and **one further trial from E**, explicit losses Q, implicit losses U, and their remaining neighbors Z for U with
\[
 q=|Q|=O(fL),\quad |U|\le4tq/3=o(u),\quad |Z|\le q/3,\quad
                              qL=o(u/t).                          \tag{5}
\]
The stopping choice ensures the same H in every permitted trial, with the E potential inherited. Comparisons within a trial use the same f. New trials start afresh with E's earlier history.

### A ball with the correct gcd

Start at any working graph I of the trial with \(o(f)\) explicit sites spent since E. In I choose a radius-r ball missing \(o(u)\) sites and recenter at an anchor o, doubling its radius. A connected set missing every anchor has order at most \(8t\), so an anchor exists there. In the I skeleton take the graph \(T_0\) on anchors at I distance at most \(4r\) from o, with just link options of cost at most \(4r\). Its minimum-cost diameter is at most \(8r\) by projection of shortest paths from o.

Use vertex Menger between the closed \(2r\) ball and sites outside the \(4r\) ball. The disjoint paths all have length greater than \(2r\), so by (2) there is a separating set of \(O(u/t^{1+\delta-\rho})=o(f)\) sites, allowing terminals. Also delete both poles of every link with an actual transit above r. Their number has the same bound, applying (2) to one open path per such link. Prune cumulatively, obtaining \(I'\) of order \(u-o(u)\). It meets the closed \(2r\) ball and is connected, hence belongs to the \(4r\) ball.

The [series-class lattice proof](expander_series.md#1-arbitrary-connected-graph) now gives
\[
    \gcd\{\,p:\ p\le512r\text{ is a lifted simple cycle price of }T_0\,\}=H .
                                                                    \tag{6}
\]
Indeed every lifted simple skeleton cycle of \(I'\) visits at least three I anchors, projects to \(T_0\) and keeps its exact cost. The short lattice contains their price span. Thus the gcd divides \(H(I')\), while \(H(I)\) divides it. Stability gives equality. In particular \(H\le512r\) by first applying this to \(I=E\). The test graph can have separating pairs. Its cycles are used as actual simple cycles in I, before this last extra deletion.

### Ordinary switch opportunities

At a current stage with two old held buffers delete them and all earlier reservations F from E and prune. Select three new trees there by (4), then delete them and prune to K. These exclusions cost \(o(f)\) as verified in §5. Use [the short fan proof](expander_short_fans.md) on K, taking as ordinary W all of E off F and the five trees, with three terminal gates at the new trees. Its legal suffix hypothesis follows from (4), the choice of fresh trees and the fact that their laws were made off F and the old trees. After \(o(f)\) further explicit sites and cumulative pruning it gives \(I=K_1\) whose anchors admit short three-fans in W. Apply the ball comparison to this I, all still within the one trial. Every individual short cycle in (6) has three disjoint exits in W of total cost \(O(r)\), using the three actual new trees, with last visits at distinct cycle sites. Nothing requires the exits to stay in I.

## 5. Returns and the arithmetic

Select four fresh buffers in E and delete them and prune to J. For an initial query choose distinct J anchors x,y and one actual omitted x,y passage P of length at most \(10r\) in at most two whole J link or joint groups, possibly through one site of \(X-J\). Its open interior must use no other sites. Require the joint giant test after suppressing those groups. This means that after any one further site loss at least one of x,y remains in the giant. A single closing link has this property by three-connectivity. For two links use [the four-choice proof](../two_links.md#1-a-finite-four-choice-theorem) whenever the two orientation choices are available. Here \(u/t\gg t\), so the required anchor counts dominate the off-giant bound \(O(t)\). With one joint group and one link it suffices to choose distinct starts. The term group here includes the whole open link at a pair or the full union hanging at an anchor.

Use [the initial-pair construction](expander_hazard.md#2-physical-application-to-an-omitted-passage), with no R, into two of the fresh trees. It costs \(O(tL)\). Reserve just the actual P with its ends against further steps and the actual paths to the initial contacts. This allows a site of P to be in E but outside J. An extra label outside E is already inaccessible on the return. Keep two disjoint moving tips in their untouched trees A,B.

### Physical renewals

Use the [moving-contact construction](expander_finite.md#5-one-path-and-the-scaled-switch-bound) with the following costs and checks.

* At an ordinary switch use §4. Keep any two exits from its short cycle, to new trees U,V. Join A to U, take its tree passage to its exit, traverse the exit, either of the two cycle arcs, and the second exit up to its first V contact. This renews the first tip. Join B to the third new tree W, stopping at its first contact, to renew the second tip. The third exit was used to certify three distinct contacts. It is never put into the current path.
* An optional visit of §6 instead uses the [long-pair proof with R](expander_hazard.md#2-physical-application-to-an-omitted-passage) for two exits. The two choices on that cycle have exactly the same outside contacts. A long batch, including the initial pair, costs \(O(tL)\). A law at a held or fresh buffer retains probability \(1-o(1)\) of avoiding this batch by that proof. This uses a minimum-cost flow in the full allowed graph, even though its feasibility bound was proved in the smaller suppressed graph.
* At any other renewal use two new trees and two joins, without a switch. Such an extension needs only a fresh quarter-pruning of E off F and the two old buffers for the new selections. At the final join use the two held trees.

For every join take a fresh quarter-pruning of E off F, all the current trees and all off-buffer material of the present step, including any previous join of that step. The explicit total during the short construction is \(o(u/t)\) and later at most \(2^{-30}u/t\), as checked below. Thus the pruned graph has expansion at least \(1/(16t)\) and misses at most \(2^{-24}u\) sites of X eventually. In it take a radius-r ball missing \(o(u)\) further sites by §2. Each required law can end there and miss all other trees and all off-buffer exclusions. Indeed it avoids all previous F by construction except its most recent batch, whose cost in probability is \(o(1)\) by the long-pair estimate or (4). New trees were selected against earlier laws by weight. The current batch has the same avoidance, and any previous join of this step uses \(O(r)\) off-tree sites. The terminal probability bound of (4) handles the missing endpoints. Connect the two selected endpoints inside the ball. Use internal buffer passages at the old contacts and erase loops to obtain one simple join, stopping on first arrival at any newly held tree. For a retired entrance tree U continue in U to the designated exit. The second join avoids the off-tree sites of the first. These joins have length at most \(20r\) each, using at most four tree passages of cost at most \(2r\), the two sampled paths and the ball route. The stored alternatives and old material meet the two held trees only at the two actual contacts. Reserve **both** alternatives and the common supports, recording only the used parts of retired trees. Fresh laws are never conditioned on a particular earlier sample. Each law therefore needs to survive only its own batch and the next renewal.

### Divisibility of changes

Take \(D=2^{20}r\). For an ordinary test cycle of price p the arc lengths \(a_i\) between consecutive contacts of its three exits give the offers \(|p-2a_i|\). Their signed versions sum to p. The gcd of all positive offers at this step divides H by (6). Each individual offer is divisible by H. Execute that update provisionally, disabling any earlier optional exterior visits by their alternatives inside E, and join up immediately. The two arcs give simple x,y paths in E, with the same anchor residue. This test works even at contacts internal to a link and is separate for each given candidate. Thus the positive offers divided by H have gcd one and size at most \(\lfloor D/H\rfloor\). There is at least one positive offer.

Apply [adaptive switching](../linear_switches.md#2-obtaining-the-exact-required-step-online). Within \(71\lfloor D/H\rfloor\) switches we have a baseline and increases through \(5\lfloor D/H\rfloor\) in scaled units. These include all multiples of H through \(4D\) in original units, since \(H\le512r\). There is no need to extend this progression to a width comparable to \(tL\). The last no-switch renewal and the final join cost less than D separately.

### Budget and return interval

Allow up to \(C_2\sqrt t\) optional visits of §6 for a fixed constant \(C_2\), before the ordinary switches. The ordinary steps each cost \(O(r)\), including all supports and both alternatives. All prefixes including the initial pair and any provisional completion cost
\[
          O(r^2+t^{3/2}L)=O(r^2)=o(f).                           \tag{7}
\]
This proves the trial budget by induction, with at most five additional buffers and the extra fan and ball cuts, all \(o(f)\). Every time a new trial is needed it restarts from E with only the actual reservations. The other comparison cuts and their implicit losses are not permanent reservations.

Without optional visits every integer M satisfying
\[
                C_3 r^2\le M\le2^{-32}u/t,\qquad
                       M=\phi(x)+\phi(y)\pmod H                  \tag{8}
\]
occurs as the length of a simple x,y path in E avoiding P except at the ends. Choose \(C_3\) sufficiently large relative to (7). At the baseline extend both tips by no-switch renewals until first reaching \(M-4D\), then add the final join. Each renewal has positive cost strictly below D. The remaining gap is a nonnegative multiple of H of size at most \(4D\). Use the independent switches on this one path. During extension the total reservation is at most \(2^{-32}u/t+O(r^2+tL)\) plus a bounded number of buffers of size \(o(r^2)\), which justifies the auxiliary pruning bound. Extension requires no H-stability operation.

Some single J link has a passage of price at most r, by (2) on long open transits and the anchor count. Close against this actual link. This gives all multiples of H in
\[
                       [\,2C_3r^2,\ 2^{-32}u/t\,].             \tag{9}
\]
The ratio tends to infinity, so H has a nontrivial odd part. This deduction precedes any use of optional visits.

## 6. Paying for the large modulus

Use the individual fold and damage tests of [the earlier escape proof §§2–3](../third_escape.md#2-the-individual-folds) on any current working K. We spell out changes in the price cutoff. Remove as exceptional anchors both ends of all links meeting Z in the open part, then both ends of a maximal matching of failed folds to Q. These cost \(O(qL)\). Indeed a failed fold opens to a true power path between two different labels in Q. On a matching the paths are disjoint off Q, so at each fixed power the projection is simple and dyadic-free. It has at most \(2q\) edges by the strict order comparison. Here \(q<N,\ 8t+3<N\), by (5) and \(u\le2N\). The latter bound handles each individual fold test. No comparison of an artificial graph on nearly u sites has been made.

Also remove the poles of every link with a true transit longer than r or an allowed power arm longer than r. An arm is from an internal station of a true passage to one exterior site of \(X-K\), otherwise inside the open link, meeting the passage only at its station. A witness to either exclusion leaves a path of order at least \(r/2\) inside the open link after dropping exterior sites or poles. Different links supply disjoint paths even at a common anchor. Thus (2) costs only \(O(u/t^{1+\delta-\rho})=o(f)\) further exceptional anchors.

For an absolute sufficiently large \(h_0\) and sufficiently small \(\lambda>0\), take \(H>h_0\) and call a link charged when it has at least \(\lambda H\) marks in its open part. Every surviving uncharged link gives a true passage of length \(p\ge H/2\) with power offers at at least \(0.9p\) internal stations. Their arms in its **individual successful fold** miss the passage off their own bases and are disjoint off the common folded site except for a matching of possible conflicts. This is [damaged congruence service, assertion 1](../../astra63/damaged_gcd_service.md#setting). The missing decorations are paid privately by the marks on that open link, as in [the fold test](../third_escape.md#2-the-individual-folds). The lower bound follows there from \(p-1-110p/H-C(d_e+1)\) with \(d_e<\lambda H\).

### A quadratic volume bound inside one fold

At least \(p/10\) of these offers have length at least \(p/100\). Otherwise keep at least \(0.8p\) with power lengths \(w_i<p/100\). Let R be the first dyadic above \(2p/100\), at most \(p/25\). Use both entries
\[
                          i+w_i,\qquad i-w_i+R .
\]
Any coincidence at different sites off the conflict matching gives a simple dyadic in this very fold, since both arms end at its one folded site. Like-sign coincidences give twice the larger power and opposite signs give R. A like-sign coincidence has unequal powers and hence cycle length at least four. No entry coincides at its own site, and a conflicting pair has at most one coincidence, since like-sign gaps are below \(p/100\) and mixed gaps exceed that bound when R exceeds \(3p/100\). For the case \(2p/100<R\le3p/100\) the same conclusion follows directly: simultaneous mixed and like-sign equalities would give \(R=2\max(w_i,w_j)\), impossible. Removing one entry per conflict coincidence leaves at least \(1.2p\) distinct integers in at most \(p+R+1\) places, impossible for large p.

Take at least \(p/20\) long arms without conflicts. Dropping the common folded end leaves at least \(p^2/2000\) different open sites, counting the stations. Hence
\[
                       p^2\le16000t,\qquad H\le256\sqrt t .       \tag{10}
\]
If \(H>256\sqrt t\), **every** surviving link is charged and the conclusion below holds already. There is no need to install any optional visit. Otherwise use \(C_2=256\) in (7).

### Installing a bounded number of long visits

Use [the optional visits](expander_finite.md#6-optional-visits-at-distinct-omitted-labels), now requiring the whole witnessing through passage and power arm each to have length at most r. The omitted path P is at most \(4r\) between distinct starting anchors of the two links. Its two arms meet only at the actual label. The [four-choice test](../two_links.md#1-a-finite-four-choice-theorem) allows opposite approaches to a repeated signature \((v,w,\phi(x)+i\bmod H)\). Thus its price corrected by the endpoint potentials is \(2w\bmod H\). The label v is outside E since otherwise this would be an E path between anchors and H would divide \(2w\). Install this one optional visit by the long-pair construction with R in §5, never reusing v. Cut any final cycle at the ends of the chosen exterior paths. All intervening paths are actual E paths between anchors and the closing link is between anchors. Consequently the cycle residue is the sum of the chosen \(2w\) terms modulo H, with residue zero in the absence of visits.

Fix a dyadic in \([2^{-35}u/t,2^{-34}u/t]\). If its residue is attained use §5 with the chosen visits and the actual closing link included in the baseline, yielding that forbidden physical length. Otherwise each new visit increases the number of residues. Invariance under adding \(2w\) would supply all multiples modulo H of \(\gcd(2w,H)\), a power of two dividing the target. Hence in fewer than H visits some trial K has no repeated allowable signature on different links at labels outside a set Y of fewer than H used names. This is exactly the [residue argument](../fresh_labels.md#3-growing-the-set-of-residues), with (10) ensuring the new cost bound even for the history with the most visits.

Apply the opening charges of §6 to this K. All the stations of the surviving uncharged passages qualify for the smaller cutoff. At most \(O(qL)\) more links have \(p/10\) or more offers to names outside Y. Indeed the number of available signatures is at most \(qHL\), each such link supplies at least \(H/30\) of them, and different links cannot share them. Remove their ends as exceptional. Every remaining uncharged T path has \(O(r)\) edges by [the two-image count](expander_finite.md#7-paying-for-all-original-low-sites). On the true lift with at least \(0.8\) of its length served to Y use the first dyadic above \(2r\), at most \(4r\), in the two images. Disjoint projection costs at most \(2H\) per power. The resulting physical length is \(O(Hr)\), and each passage costs at least \(H/2\). This is a charge on one path at a time. It supplies no simultaneous use of conflicting arms.

## 7. Bounded modulus and the structural conclusion

At \(H\le h\) for **any fixed h** use J of §5 as the last graph K. Apply the same individual fold and long-link charges of §6, and charge all links with any mark in their open part. On every remaining clean link [bounded spokes](../../astra63/bounded_spoke.md) gives a power w with \(2^{\nu_2(H)}\mid2w\), at an internal station. Both w and the through passage are at most r by the exclusion. Two such links with the same label, position residue and \(w\bmod H\) give a path P as in §6 of corrected price \(2w\bmod H\). Their orientation passes the joint giant test. This residue occurs among dyadics with exponent period at most h beyond the two-part threshold. Take one in (9) and subtract the length of P, at most \(4r\). The residual amount satisfies (8), yielding a forbidden cycle. Thus at most \(qh^2\) such links occur. Add both their poles to the exceptional set.

Combining the cases, for \(H\le h_0\) the only surviving links off exceptional anchors are charged at one mark. For \(H>h_0\) every simple T path off the exceptional anchors and avoiding charged links has \(O(r)\) edges, and a charged link uses at least \(\lambda H\) marks. Enlarge \(h_0\) to ensure \(\lambda h_0\ge1\). In either case (5) holds and there are \(o(u/t)\) exceptional anchors. The structural conclusion uses no upper bound on the number of newly low sites after pruning. The original mark assumption was used only for §2.

In fact a matching of \(\Omega(u/t)\) charged links exists off the exceptional anchors. Remove the exceptional anchors and both ends of a maximal such matching. The remaining anchor graph has a depth-first forest of height \(O(r+1)\). Restore each private open part and anchor group on its own short chain of at most \(8t\) under the deeper surviving anchor if two survive, the survivor if one, or separately if none. Every graph edge now has comparable ends. A path to the last larger-than-half subtree separates the resulting forest with all components of order at most half. This gives a balanced separator of K costing at most twice the matching size plus \(o(u/t)+O(t)\). Expansion of K requires at least \(|K|/(16t)\) by grouping components to a size between a quarter and half. In particular for all large u
\[
                 d\ \ge\ \frac{u}{128t}\,
              \begin{cases}1&H\le h_0,\\
                       \lambda H&H>h_0 .
              \end{cases}                                        \tag{11}
\]
The bounded-H branch is sharpened to a contradiction in [the block escape proof](expander_escape.md).

## 8. General graphs

For \(u^{1/4}\le t\le 2u^a\), if X has expansion at least \(1/t\) but fewer than \(u/(1000t)\) actual low sites, take the large 2-connected block as in [the block reduction](expander_power.md#5-removing-the-block-assumption). Every single-joint group has order at most t and contains an original low site, by strict comparison at the one contact. The block has order at least \(0.999u\), at most d low sites and expansion at least \(1/(2t)\). Apply (11) there, enlarging \(C_0\) to 8 and using \(2t\) as parameter. This is impossible. At \(t<u^{1/4}\) use [the explicit estimate](expander_finite.md#1-the-finite-result) since \(t^3L^3=o(u)\). Taking \(t=\lceil1/\min(1,\operatorname{exp}(X))\rceil\) when expansion exceeds \(u^{-a}\) proves (1), after enlarging the constant at finitely many orders.

This is an upper bound on expansion at the stated comparison orders. The unrestricted implication remains consistent with regions whose expansion is smaller than this upper bound. No lower bound on expansion of ordinary minima, or on every extremal region inside them, is used or proved here.
