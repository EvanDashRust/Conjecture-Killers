# A uniform supply of variable blocks on long marked terminal paths

31 December 2026 UTC. This treats the one-ended obstruction in [no apex branching](no_apex_branching.md). The statement is a written proof with a finite rational covering certificate. It uses no one-defect comparison. In particular a finite two-terminal support below an attachment need not be licensed at the one-defect order.

## 1. Setting and conclusion

Use a finite connected base C, possibly the finite side of an infinite marked limit. Specify an entrance s in it. Mark a set T of sites other than s and put actual unit spokes from those sites to z, a common apex. Assume the following.

* Every cycle of C has length at most 40. The augmentation is simple and dyadic-free. Every site of C other than s has degree at least three counting the spokes.
* Whenever a finite test in [Sections 2–3 of the zero-defect argument](no_apex_branching.md#2-local-consequences) fuses the apex with one or both of the boundary sites of a region, the minimum-degree-three comparison there is licensed. In particular this holds in the marked limit of that note, or in a proper finite side at a minimum order among **zero-defect** examples whose deletion of some one vertex leaves circumference at most 40. In the latter case all compared graphs are smaller since the open side, s and the old apex have at most the order of the original graph and a fusion reduces it.

Take a longest s-to-z path via C, of length \(m+1\), with T nonempty. The base section goes from s to a mark at distance m on it. Every internal passage through a nonbridge block is maximizing for its two actual contacts, by substitution. Call it variable if that block offers more than one length between those same sites. All bridges cost one.

**Conclusion.** For some fixed \(\delta>0\), whenever m is sufficiently large this path uses at least \(\delta m\) variable blocks. Thus its true terminal price menu has an arithmetic progression **ending at its maximum** of at least \(\delta m/1600\) steps, of some positive integer difference at most 1600. Indeed choose the same positive saving in that many different blocks. All changes are on independent actual passages. The same assertion holds on any long suffix starting at a cut site, restricting to the direction of the terminal mark.

In the one-ended marked law this conclusion is not vacuous. One may take s farther and farther along the unique end, and include the finite side back toward an old fixed mark. The maximum costs then tend to infinity. The result rules out long trees whose longitudinal prices are exact at all but a vanishing fraction of blocks. It does not place the resulting progression at a dyadic or prescribe its difference.

## 2. Placement rules

Read the path from its last mark back to s, assigning coordinates \(0,\ldots,m\). On a segment made of complete exact blocks and bridges we may change passages within exact blocks at fixed length. A station on any such choice supplies a power arm to z with interior off that route, from the groups in the cited proof or from unused alternatives inside the block. At a joint between bridges take any such private power arm: either its direct edge, or the first incidence into a further component and the [finite-side fusion](no_apex_branching.md#2-local-consequences). The extra component avoids the chosen path except at its base. Use only internal joints. Each block uses only its own off-path groups, and uses no group based at an entrance or exit of that block. An arm from its pole can still use part of an unused route **inside** the block.

For an arm of cost p at i record a plus image \(i+p\) and a minus image \(i-p\). Its true price satisfies
\[
                              p\le i+1                            \tag{1}
\]
by substitution of the route from s as far as the site and then the arm. Two plus images on different blocks cannot coincide, nor can two minus images. Indeed equality at different positions closes to twice the larger power by the intervening path. At a shared endpoint two different arms of equal power also close to a dyadic or duplicate a unit edge. These rules use that any **two** station choices on different blocks can coexist on a single chosen path. The same applies to bridge-bridge joints. No simultaneous realization on all the different paths of one block is assumed.

Within one exact block count the **union** of the plus images attainable over its different routes. Do the same independently for the minus images. The counts in one sign deduplicate equal integer entries. In particular, if both routes are needed to obtain the displayed count for one sign, we use different physical tests for their comparisons with a different block. For a cross-sign collision
\[
                             i+p=j-p'+D,
\]
with D a power, \(p+p'\le3D/4\), and D sufficiently large, the two stations must be in different blocks or at different bridge joints: their separation is \(D-p-p'\ge D/4\), whereas every block used for the placement has bounded length. They can therefore close to D, impossible. This rule is valid for any individually attained entries at the two stations, without needing both signs simultaneously in the same block.

## 3. A gain at length three

An exact nonbridge block has two disjoint terminal paths of one length d. Thus \(2d\le40\), and \(3\le d\le20\) is not a power. Recursively use its series and parallel description as in [exact turns](exact_line.md#parallel-parts-and-the-unused-branch). Every traversed parallel part can use a power arm at one endpoint from an unused alternative by [three-way fusion](no_apex_branching.md#3-power-arms-with-multiplicity). It has length at least two, since the pole has no decorations **in that test**. The placement rules apply unchanged to different series children. Moreover a power arm from the unused alternative of a parallel part can be added to all the inside images of a chosen alternative, one at a time, since it meets their routes only at its own starting pole. Coincidence at a shared base would again be a doubled power.

At a length-three parallel part the two alternatives are three-edge paths. In fact there is no proper nontrivial parallel child of smaller length, and a serial branch has no extra vertex off its path. Use any two alternatives. At their internal positions 1,2 choose available power arms, using a direct unit when available. We prove **at least four different plus images**, and by reflection four minus. Each choice separately already gives three: two interior images and one from the unused alternative.

Suppose the plus union has just three elements. For each alternative B write its two interior prices as a,b and its two images as \(1+a,2+b\). The endpoint power arm through B (available when B is unused) has a unique plus image \(e_B\). Otherwise its two choices already give four together with the other alternative's interior pair. The endpoint arm cannot be available at both poles, since a power at the left pole is even and the right-pole image is odd. Also the endpoint images of the two alternatives are distinct: equality would require powers of equal cost at the same pole from disjoint alternatives. It follows that \(e_B\) must be one of B's **own** two interior images. Indeed when B is traversed it cannot be the other alternative's extra image.

If a right arm gives \(e_B=3+p\), then \(p\ge2\) is a power. The only possibility is \(p=2,\ a=4\), since \(1+a=3+p\) or \(2+b=3+p\). A two-edge arm from this pole requires a unit at position 2, so \(b=1\). Both alternatives cannot give this same right image. The other alternative must therefore have a left arm and must account for the value 3 in its own interior list. But a cost two at position 1 or one at position 2 would also supply a right arm, impossible.

With both arms on the left, the displayed equalities require costs 2 and 4, hence a unit at position 1 in the first alternative and a two at position 2 in the second. Equality of the remaining interior images requires \(2+b_{\rm first}=1+a_{\rm second}\). Powers differing by one here give \(b_{\rm first}=1\), again a right arm. This proves the gain.

## 4. The exact-block count

A directed lower bound \(M(d)\) for each sign at exact parallel length d is computed as follows. Set \(M(3)=4\). For the other candidate lengths up to 20, minimize
\[
                 1+\sum_{j=1}^k M(d_j)+\max(0,a-k-1)
\]
over \(k\ge0,\ a\ge0,\ a+k\ge2,\ a+\sum d_j=d\), with each \(d_j\) an earlier permissible length. This includes \(M(d)\le d\) from \(k=0\). Indeed in one branch we have a bare links and k parallel children in series. Each of the forced bare-bare junctions has its own power arm, and the other branch adds one endpoint arm. Distinctness and independence for the additions follow from Section 2. The resulting integers, in increasing order of d, are

| d | 3 | 5 | 6 | 7 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \(M(d)\) |4|5|6|6|7|8|8|9|9|10|11|11|12|12|13|

In particular \(M(d)\ge 3(d+1)/5\). Retain this many entries of each sign at one exact block. More precisely, first retain the joint list of pairs \((i,p)\) with \(p>40\), taking at most \(M(d)\) of them and ignoring physical duplicates at the same pair. For these large powers each image is unambiguous in either sign and cannot coincide with an image from a different pair in that sign, since two different powers with the larger above 40 differ by more than 20. If needed, fill out the counts independently with prices at most 40. Thus for all prices above 40 the two signs have the **same** lists of positions and prices, and the signs have equal total counts on each block. One can use the same convention at bridge-bridge joints.

In an interval of t consecutive coordinates the number of entries of either sign is therefore at least
\[
            \frac35 t - C (1+\text{number of variable blocks met}) .        \tag{2}
\]
For this, ignore the bounded end pieces. Each exact block pays for itself and one neighboring bridge. Every run of bridges beyond its first supplies its internal joints directly. Each variable block costs at most 1600 steps by the vine bound and may leave a neighboring bridge unpaid. The number of retained entries based in any bounded-length interval is bounded absolutely. This is a statement about their **positions**, not their images.


## 5. Logarithmic averaging of the image constraints

Suppose instead there are paths with \(m\to\infty\) and \(v=o(m)\) variable blocks. Average over all integer k in an interval with
\[
      k_{\rm hi}-k_{\rm lo}\to\infty,\quad
      1+v=o(2^{k_{\rm lo}}),\qquad 2^{k_{\rm hi}}=o(m).
\]
Such an interval exists by taking the middle half of the logarithmic range between \(1+v\) and m.

Use \(n=32,\ r=7\) as **fixed numerical parameters** for the table below. Write \(w_k=2^k/n\). Divide the shell \([2^k,2^{k+1})\) into n bins \([u w_k,(u+1)w_k)\), \(n\le u<2n\). At each bin classify entries according to
\[
  e=0,\ldots,r:\quad p=2^{k-e},\qquad
  e=r+1:\quad 0<p\le2^{k-r-1}.
\]
By (1) the only possible omitted price is \(2^{k+1}\) at the last integer of the shell. This costs a bounded number of entries. Count the entries in each bin and class divided by \(w_k\), average over k, and take a common convergent subsequence with limits \(X_{u,e}\ge0\). The limits are bounded by the local position count. They are identical for both signs: for the large prices this follows directly from the selection, and all unmatched small choices belong to the last class with equal counts in every full cell. The two partial end cells of a bin cost \(O(1)/w_k\). Also the limits are unchanged by any fixed offset of the averaging range, by the diverging number of scales. By (2),
\[
                           \sum_e X_{u,e}\ge 3/5                 \tag{3}
\]
for every u.

Take an interval \([a,b)\) measured in units of \(w_k\). For a sign \(\epsilon\in\{1,-1\}\), include, for any \(h=-8,\ldots,8\), the term \(2^h X_{u,e}\) whenever the entire normalized bin
\[
  [2^h u,2^h(u+1)) + \epsilon p_*,\qquad
          p_* = 2^h n / 2^e
\]
lies in \([a,b)\). For the last class require this containment for **all** shifts between zero and the displayed \(p_*\) with the same sign. Let \(F(a,b,\epsilon,c)\) be the sum of these terms with \(p_*\le c\). These are precisely lower counts from the shells \(k+h\) after averaging and renormalizing. Distinct h use disjoint positions. The lists might omit other entries, which only makes the inequalities easier.

For either sign,
\[
                         F(a,b,\epsilon,\infty)\le b-a .
\]
Also for \(D=n2^d\) with d any fixed integer and \((f,g)=(2,4)\) or \((4,2)\),
\[
             F(a,b,1,D/f)+F(a-D,b-D,-1,D/g)\le b-a .           \tag{4}
\]
Indeed \(D w_k=2^{k+d}\) is a true power. The two counts are the plus images and the translated minus images. The cross-sign test in Section 2 applies with sum of the prices at most three quarters of this power. The number of integers in the target interval is at most \((b-a)w_k+1\).

A [list of integer weights](pressure_dual.json) on 57 such inequalities contradicts (3). The [standalone checker](check_arm_pressure.py) takes the coefficient sum at each \((u,e)\) and the right-hand-side sum B, multiplying both by 256 to clear the shell denominators. For each u take the **least** coefficient over its price classes and sum these minima to A. The weighted bound gives a common lower density of at most
\[
                  B/A = 1812501552/3076923047 < 59/100 .
\]
This contradicts \(3/5\). Only nonnegative combinations and rational arithmetic enter this check. Rows named `quota` in the data are ignored; the positive covering weights are verified directly with the minima rule. The [receipt](check_arm_pressure.txt) includes the exact quotient and the independent checks of Section 4. A bounded check of the length-three alternatives is illustrative; the proof of that claim in Section 3 has no numerical cutoff on costs. No solver is needed for the replay.

This proves the asserted positive fraction by contradiction. Every calculation concerns genuine routes to z or genuine cycles, including a possible repeated position with several representative costs; no simultaneous traversal of alternative choices of one block was used.


## 6. The first mark is much closer than the maximum

In the same setting, let d be the shortest s-to-z price. Then
\[
                          d=o(m).
\]
This conclusion uses the bounded block lengths and power comparisons, independently of the covering certificate. We give the argument since it needs **no claim that a price at a particular contact can be chosen in both parities**. Instead we record the incoming parity in a palette.

Assume a sequence with \(d\ge\gamma m\), \(\gamma>0\) fixed. Use the tree of blocks and sites rooted at s. A state \((v,B)\) consists of a site v and a forward incident block B. Include v and the branch of \(C-v\) reached through B. This branch has at least two marks, by the two-defect floor applied after possibly pruning v and its unique marked neighbor if needed, as in [the finite side test](no_apex_branching.md#2-local-consequences). It offers a power price from v to z by fusion. Both assertions apply also to a bridge. At each state one may traverse B to any other site w of B with a forward block and continue at a state there. Every simple turn between those sites is permitted. The maximum step cost is \(P=1600\), by the vine bound.

Look only to depth
\[
                        h=\lfloor \gamma m/(5P)\rfloor .
\]
There are no marks there. Every continuation has another state, since every bivalent in an entered nonbridge block other than its entrance has a further incidence, and a reached bridge tip has at least two more incidences. Each true power price at a state is in \([\gamma m/2,m+1]\), since the preceding steps cost at most hP and any price extends using them. There are boundedly many powers, and the witnesses continue through all still available levels in this range. A forward route to z through B follows the block tree to its last mark.

At every such state with room, there is a nonbridge state within a bounded number of levels. Otherwise there are full branching trees of unit steps of arbitrarily large depth. Indeed at each vertex reached by a bridge with no nonbridge continuation, there are at least two forward bridges. Each forward direction has a power witness. Choose one power at every vertex, recording its actual branch. The midpoint argument of [the plain palette test](plain_terminal_shadow.md#4-a-grid-of-forbidden-powers) applies with unit cost in place of two, with one row per vertex depth. For clarity, between top row i and bottom row n of the same parity, a witness of color Q descends to the midpoint with price \(Q-(n-i)/2\) remaining. An occurrence of Q below the opposite branch in row n gives \(Q+(n-i)/2\) at the midpoint. They close to \(2Q\). The stabilization proof there uses only that the opposite branch has descendants to the requested row; more than two choices are harmless. The palette has bounded size, so any such full bare depth is bounded.

From any state with room one can therefore build a forward path of boundedly many levels carrying a step-two progression of **any prescribed fixed width**, with the bound on the levels depending on that width and \(\gamma\). At a nonbridge entrance use [the fixed-entrance theorem](fixed_mixed.md) with **all other bivalents** as allowed targets. The block has at least three bivalents by the two-defect screen. There are no excluded bivalents, so some turn has nonconstant menu of difference gcd one or two. Its target has an available continuation. Repeat at bounded spacing by the bare depth bound. The actual turns are independent, and [the elementary packet lemma](marked_aperture_diameter.md#2-an-elementary-additive-estimate) supplies the progression. This construction works down any sufficiently deep available cone. Its last state can be chosen before fixing the precise price inside the progression.

Here is the parity and recurrence argument. For a state and a finite horizon record every pair
\[
                       (Q,\ b\bmod 2)
\]
where Q is a power at a descendant state within the horizon, and b is **any** available cost of the passage to the entrance of that state. Include the state itself with cost zero. All horizons below are measured within the original first h levels. Pass to a sequence of cones of unbounded horizon for which this nonempty palette has the smallest possible cardinality. This is legitimate since the number of possible pairs per cone is bounded independently of m. Write H for the chosen horizon.

In the first \(H/3\) levels of these cones the entire top palette can be recovered within a fixed number k of further levels at every state, with its parity translated by **any** fixed prefix to that state. Otherwise choose failures at k tending to infinity, with the tested subhorizon still inside the original cone. Concatenating with a failing prefix shows that the smaller cones of those k levels have strictly fewer pairs, impossible. The same minimal-cardinality reasoning applies to any cones used below.

At the top take a power witness Q. Follow it for a number of levels tending to infinity but \(o(H)\), to a site w where another direction is available. Let r be the actual prefix cost there, so the rest of the witness costs \(Q-r\). More precisely if the last traversed block is a bridge, at the arrival site take a different forward block when possible. If that site has just one forward block, it is nonbridge, and we process this next block instead. In the nonbridge case let v be its entrance, w its witness exit, and u a third site which is bivalent in the block. Such a u exists, and has a further block. Go from w to u inside this block, then enter the different descendant direction at u. Choose the w,u cost c so that the walk from the top via w to u has the parity of a **simple** top-to-u prefix. In a bipartite block this is automatic; otherwise there are w,u paths of both parities by linking w and u disjointly to an odd cycle. No part of the earlier prefix before w will belong to the final cycle. In the bridge case put \(u=w,\ c=0\) and the same assertion holds.

From this other state at u we can reach a state carrying Q at precisely cost \(r-c\). Indeed first make a fixed progression of step two and width greater than \(4(k+2)P\), as above. Continue by arbitrary fixed forward turns until its middle price, increased by those turns, first reaches \(r-c\). The overshoot is at most \(P+1\), and all steps used are \(o(H)\). In the next k levels find Q with total prefix parity zero as at the top, by stabilization, using a simple prefix of the parity just established. The extra cost is at most kP. Thus the total cost from u to the occurrence of Q has parity \(r-c\), and its progression contains that integer. Fix that choice.

The resulting path from w through u to the apex costs \(c+(r-c)+Q=Q+r\). Its interior misses the witness suffix from w to z: the first connection uses only the block left by the suffix, and the remaining two directions are distinct in the block tree. We obtain the forbidden cycle \(2Q\). This proves the distance estimate, including uniformity over all the finite arms of the stated type.


## 7. Variable blocks must branch into further large arms

All but \(o(m)\) variable blocks on the maximal path have turn difference gcd **greater than two**. And for some absolute \(\eta>0\), at least \(\eta m\) of the variable blocks have a private attachment of terminal maximum at least \(\eta m\) at a site other than their two contacts. The attached pieces are disjoint off z including their distinct bases. They themselves have the setting of Section 1.

We first give a placement argument for one class of blocks. Suppose \(\Omega(m)\) variable blocks have the same full menu U between their two contacts, of minimum a and difference gcd g. Inside each take one selected passage of fixed length l with a common position i carrying an off-route arm to z of price \(c_j=o(m)\), all \(c_j\) congruent modulo g to c. The arms are private outside their own blocks and attached groups, reaching z once. Assume arbitrarily large powers are \(2c\bmod g\). The claim is that this is impossible.

Order the chosen blocks from the entrance side. Form coordinates \(F_j\) of their entrances by using cost a on each such block, and fixed original passages elsewhere. They are strictly increasing integers in \([0,m]\). From one selected arm to a later one, go by the suffix in the first designated passage and the prefix in the last, through ordinary choices at intermediate blocks. Thus for \(j<k\) we have genuine cycles with costs
\[
              c_j+c_k+F_k-F_j+(l-a)
                +\underbrace{(U-a)+\cdots+(U-a)}_{k-j-1}.
\]
Here the different meanings of i and j are important: i is the same internal position within the chosen passages, while j counts the selected blocks. The interval sum with \(r=k-j-1\) terms includes every multiple of g in \([C_0,\gamma_0r]\) for fixed \(C_0,\gamma_0>0\) and large r. Divide by g; fixed nonnegative sums of the remaining choices can cover all residues modulo their maximum because zero is available and their gcd is one. Then use that maximum and zero in the other copies.

For the endpoint choice, after the baselines \(F_j\) have been fixed, retain a positive fraction of indices in one class of \(F_j\bmod g\). Only the two endpoints will be chosen from this class. Keep **all** the original intermediate blocks and their choices, without renumbering. Now \(F_k-F_j\) and \(l-a\) are both zero modulo g for the permitted endpoint pairs. The same thinning works for two different prescribed residues on the arms, provided each retained block has both choices at its given station.

For detail on the choice of spacing, pass to a weak limit of the measures (on the retained endpoints only) \(m^{-1}\sum_j\delta_{F_j/m}\) on \([0,1]\). This limit has positive mass and density bounded by one by the integer spacing. Choose an interior Lebesgue point x of positive density \(\rho\) of its density function. Fix a small \(\theta>0\), less than both \(1/20\) and \(\gamma_0\rho/40\). For each sufficiently small d, the intervals \([x,x+\theta d]\) and \([x+(1-3\theta)d,x+(1-2\theta)d]\) have positive mass and their intervening gap has mass at least \(\rho d/2\), by differentiation. There is a sequence of dyadics D of the indicated residue with \(D/m\to d\) for some such positive small d after further restriction: the ratios of consecutive available powers are bounded, so first choose a fixed sufficiently small upper cutoff for \(D/m\) and then take the last power up to it. Use points j,k in the two intervals. Their separation is from \((1-4\theta)dm\) to \((1-2\theta)dm\). At least \(\rho dm/3\) selected items intervene for large m. Thus the positive gap to D after the two costs and the constant correction is in the indicated interval and is a multiple of g, impossible.

There are only boundedly many different block menus and choices of the length and position. At \(g=1,2\), select any interior bivalent, available by the two-defect screen, and take a route through it. Take its direct mark if present, otherwise a shortest arm in its finite group. Its maximum is at most \(m+1\) by comparison with the original s-to-z maximum, using an approach through the block to this site. Thus the chosen price is \(o(m)\) uniformly by Section 6, also when the group itself stays bounded. Thin to common data and residue. The placement argument excludes a positive density, proving the first assertion.

For arbitrary variable blocks let \(q=2^{v_2(g)}\). There is always an individual off-route power arm of length c with \(q\mid 2c\) on some passage. For \(q\le2\) use the same interior bivalent and its power. At \(q=4\), failure would mean every interior bivalent has a direct mark, so [clean strands](clean_strands.md#decomposition-and-clean-pieces) rules out the congruence. At \(q\ge8\) failure means every such power price is at most \(q/4\), so [the multiplicity slot lemma](no_apex_branching.md#4-congruent-slots-with-this-weaker-comparison) gives exactness, impossible. These tests use **no group at the two contacts**. A power arm supplied at a contact through an unused alternative must stay within the block and its own interior decorations. There is no use of an arm behind a preceding or succeeding block. If the activation starts at an endpoint of a block, first choose a sublist spaced by one intervening block so that no endpoints are repeated.

Now \(2c\) is recurrent modulo g since c is a power and the stated two-part divides its double. The placement argument excludes \(\Omega(m)\) of these offers of price \(o(m)\), regardless of their actual unbounded values. Hence a positive fraction of the variable blocks of Section 1 supply costs at least \(\eta' m\) for some absolute \(\eta'>0\), by diagonalization. A path within one block costs at most 1600. Such an arm must therefore enter an interior decoration of maximum at least \(\eta'm-1600\). This proves the second assertion with a smaller constant.

## 8. Consequence on the number of vertices

Iterate the last assertion at a fixed sufficiently large threshold, keeping each selected attachment as its own side. Its base is the sole possible exterior site in C, so all comparisons and the marked-degree conditions persist. Incomparable selected open pieces are disjoint. Up to decreasing the absolute constant \(\eta\in(0,1/2)\), a side of maximum m above threshold has at least \(\eta m\) such descendants of maximum at least \(\eta m\). At the first
\[
                 \left\lfloor\frac{\log m}{2\log(1/\eta)}\right\rfloor
\]
levels every side still has maximum at least \(\sqrt m\), and the number of children is at least \(\eta\sqrt m\). Counting the disjoint bottom pieces gives order \(\exp(\Omega(\log^2 m))\). This is a superpolynomial obstruction at fixed base circumference and an unlimited number of mark incidences. It leaves the possibility of very large finite branches with short nearest marks, sparse small power prices of the right residue, and nontrivial turn moduli.
