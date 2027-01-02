# How much order must lie behind one actual pair

2 January 2027 UTC. Conditional on [NoSharedTree §1](NoSharedTree.md#1-scope-and-order-of-constants) in addition to the finite inputs of [RelativeSquareLog](RelativeSquareLog.md). The new conclusion controls the **largest single** strict ordinary body with all its open stars still present. It also improves the order exponent at an actual rigid skeleton.

## 1. Statements

Use a simple dyadic-free physical graph X of order \(n\le 2N\), a nonempty set S of s sites covering all its low sites, and an upper bound \(L\ge3\) on all simple path lengths in \(X-S\). An eligible body Y with two distinct ports is a literal subgraph of X such that

* Y is 2-connected, of order strictly below N, its ports have degree two in Y and every other vertex has degree at least three there,
* every nonport vertex lies outside S and keeps **all its incidences in X**.

A port can be a member of S or can have other incidences in X. Put \(F=\max(\{2\}\cup\{|Y|:Y\text{ eligible}\})\). Then
\[
                    \boxed{\quad n\le sF\exp(o(\sqrt L)).\quad}    \tag{1}
\]
Here and below the little-oh is uniform under the stated hypotheses. For each fixed positive tolerance the eventual coefficient of \(\sqrt L\) is at most that tolerance. No exponent rate or numerical threshold is asserted.

Three consequences are useful.

1. If \(\ln(n/s)\ge\lambda\sqrt L\) for fixed \(\lambda>0\), \(L\to\infty\), then
\[
                           F\ge(n/s)^{1-o(1)}.                   \tag{2}
\]
For bounded s the body has order \(n^{1-o(1)}\). This is an exponent statement. Its order can be a vanishing fraction of n. The two genuine ports separate every internal vertex from the rest outside that body. There are exponentially many sites in this open part, all avoiding S.
2. Suppose there is a simple 3-connected host on the same vertex set with every incidence retained off S. For \(n/s\to\infty\), the maximum length off S satisfies
\[
                          L/\ln^2(n/s)\longrightarrow\infty.     \tag{3}
\]
This includes a 3-connected graph X itself. Pad S to three when needed, costing at most a factor three in s. The full host stars at the open vertices of an eligible body would give a set avoiding these three marks with at most two outside neighbors, impossible. So \(F=2\) for this enlarged cut. The original path cap still applies. Use (1) and the finite bound of RelativeSquareLog to ensure \(L\to\infty\).
3. At any ordinary rigid opening with physical terminal maximum p and logical skeleton R we have
\[
                            \ln(2+|R|)=o(\sqrt p).               \tag{4}
\]
This assertion concerns the opened logical sites. A single edge expansion can still have superpolynomial order in p.

## 2. The small-block argument with early stopping

Return to the encodings in [NarrowForks §§2–4](NarrowForks.md#2-retain-the-actual-weights). Use a common large scale L, true price cap \(M=O(L)\) on lifted simple **logical** paths and individual final tails, and small-block threshold \(R_0=\lceil L^{2/3}\rceil\). Here it suffices to have the cap for paths in the original marked network of each calculation, including the last edge into the cut. A free path starting within a private logical slot and ending inside another is unnecessary. Stop an occurrence tree at the **first** nonexceptional occurrence with zero exterior incidence count \(a_U\), including that occurrence as a single stop. Pay its actual volume separately. No descendants of a stop are counted yet.

The log cost, before the volume of stops, is \(o(\sqrt L)\), after extracting the single factor \(s_i+b\) in the simultaneous physical use for b blocks at a current cut of size \(s_i\). This counts bags before a stop, sites of their skeletons and the number of stops. To make the use of the inverse explicit, (3) of NarrowForks covers all the nonbinary instructions and exceptions at this threshold. A line still reaching count one or two has at most one exceptional stretch and one exit from it. Charge a last step into count zero and a possible final branching choice separately. The binary portion remaining has only counts at least three. For fixed \(\tau>0\) the ranges below \(\tau\sqrt L\) and above \(\sqrt L/\tau\) cost \(O(\tau\sqrt L+1)\) bits by the physical payment. In the middle, a log cost bounded below by a fixed positive multiple of \(\sqrt L\) in a band of ratio 1.05 would give a marked subdivision of depth \(\delta q\) for some fixed \(\delta>0\) at \(q\asymp_\tau\sqrt L\), by NarrowForks §§4–5. Its individual tails have cost \(O(L)=O_\tau(q^2)\). NoSharedTree excludes this. Use finitely many bands at fixed \(\tau\) and then let \(\tau\downarrow0\).

A child of a counted exceptional node can itself already be a stop. Those children are included in the initial count by [JointBlockCount §§4–6](JointBlockCount.md#4-flag-high-sites-and-obstructions-jointly) or LocalBlockCount §4. If count one or two has many zero children, their indices at the exit are covered by the same skeleton bound used for a large drop. No bound on the degrees of the initial cut sites enters the log cost.

## 3. A logical graph in a 3-connected completion

Use the network of [SquareLog §2](SquareLog.md#2-logical-nodes-with-a-polynomial-parameter-allowance), with the same polynomial mark allowance, path cap \(O(L)\) and the additional physical cap of §2 on whole-slot lifts of logical paths. Pad to at least three marks. All underlying graphs are simple and all lost logical incidences in the original 3-connected completion are at marks. Inside a block D of any puncture, a zero stop containing **any** open logical site is impossible. Include with those sites all their ordinary hanging components off D at the open sites. The resulting set avoids the current cut, has no contact to it by count zero, and has no other exterior neighbors except the two poles. It keeps the full incidences of the completion since only marks can have missing ones. At least three complement sites remain. This contradicts 3-connectivity. A stop with no internal logical site costs only its two poles, regardless of the order of a physical slot there.

Consequently the logarithm of every small-block order in this calculation is \(o(\sqrt L)\). In the stage recurrence of SquareLog §2 repeat the threshold \(R_0\) for j successive scales with j fixed. Paid steps in each stage cost \(O((1+L/R_0)\ln(2L))=o(\sqrt L)\) in the logarithm. A light-side restart has just three marks with the original incidence property, and all genuine lifts remain in the initial graph. At the remaining cap \(O(0.95^j L)\) the earlier finite logical estimate gives \(O(0.95^{j/2}\sqrt L)\), with an absolute implied coefficient for a fixed initial cap and polynomial exponent, independent of fixed j for sufficiently large L. One may use a larger polynomial exponent once because this remaining cap can be set above \(\sqrt L\). Let j tend to infinity after taking the upper limit in L. The entire logical order is thus \(\exp(o(\sqrt L))\).

For (4) take the simple opening minus its marker and mark its ends. The required cap on whole-slot lifts is \(5p\). Indeed each marker cycle opens to a terminal route and every other logical cycle has total maximum through \(2p\) by independent lifts and the two first approaches. Give the marker weight zero. Locke's cover by cycles retaining at least two fifths of the weight of a path in a simple 3-connected graph gives the cap, as in [PriceAccess §2](PriceAccess.md#2-absolute-path-cap-and-bounded-cost-bridges-between-the-two-scales). Only this geometric part of that note is needed. During later cuts and restarts a tail ending in the merged v splits to a logical path to its original single name, hence has the same cap. Thus (4) follows. This also covers the use of an opening inside a much larger physical derivation.

## 4. Physical volume at one strict light side

At a current cut \(S_i\supseteq S\) of the physical graph, take a maximal light side of open order below \(N/2\) as in [RelativeSquareLog §2](RelativeSquareLog.md#2-one-step-on-the-actual-components). Restore just its actual exterior incidences to its entrance and the at most two other contacts. Mark **all** these contacts even when they have high degree, then pad to four. At large N the restored graph is strict. Every open site avoids S and retains its entire X star. Every free path costs at most \(3L+4\), splitting at the at most two cut names.

Use the maximal two-contact construction of SquareLog §3 at these marks. Its remaining logical network satisfies §3 here, with physical cap \(3L+4\) by actual path lifts. Thus there are \(\exp(o(\sqrt L))\) logical sites and at most the square of that many slots. Each slot has at most \(3L+4\) blocks along its terminal chain. Each nonbridge block is eligible for F. The two chain contacts alone can have omitted incidences. The interior avoided **all** the marked contacts, including those put there independently of their degree. A bridge has order two. Thus the entire light side costs at most
\[
                               F\exp(o(\sqrt L)).                \tag{5}
\]

## 5. One factor of F over the entire graph

Follow the simultaneous physical cut calculation in RelativeSquareLog §2 with threshold \(R_0\). Apply §2 above to all candidate blocks before the cuts selected at this round. The initial count is \(s_i L^{O(1)}\) for these blocks. Every unmarked stop has all X stars at its open sites, with the two poles restored. There can be no hanging part there at an open site, by the strict one-joint comparison and zero incidence. Its connected two-terminal side has at most L blocks on its chain. Its nonbridge terms are eligible for F. All of its sites can therefore be paid by \(LF\). Adding the costs before stops, we have charged at most
\[
                            s_i F\exp(o(\sqrt L))                \tag{6}
\]
for these blocks.

For the extra light sides of (5), it is essential not to multiply (6) by (5). Every such side sends an incidence into \(S_i\), since otherwise it contradicts strict comparison on restoring just its entrance, pruning it if needed. If it attaches at an open site of any zero stop in its parent block, the hanging material there would supply a positive incidence to that stop. This is impossible. All actual attachment sites before the selected cuts are therefore among the component entrances and the sites counted **before** stops, including stop poles. Their number is at most \(s_i\exp(o(\sqrt L))\). Temporarily adding these sites to the cut separates all the maximal small light sides in question as different whole components. They are disjoint and contain no other such attachment site openly by maximality and the block tree. By the linear component bound their **number** has the same estimate. Multiplying this estimate by (5) costs only (6) again.

The few large-order light sides are already handled as lists of candidate blocks, as in RelativeSquareLog. A paid cut adds at most \(s_i L^{O(1)}\) sites, and the surviving components admit the saved path extension there. There are at most \(1+2L/R_0\) rounds. Their total multiplicative cost in the cut sizes has logarithm \(o(\sqrt L)\), independent of F. Summing the charges proves (1). Small bounded N can be treated directly.

The proof uses the original X to define eligibility throughout. An abstract dyadic-free graph of similar order produced by identifying names would give no such factor. This is the reason for excluding the marked tree separately before returning to the physical count.
