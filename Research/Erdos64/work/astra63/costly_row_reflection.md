# Charging a single true price for all its reflections at earlier forks

31 December 2026 UTC. This is a constraint on the entire [paired tree](plain_terminal_shadow.md) rather than just its bounded rungs. It permits the reflected companion price to change at **every** tested fork and to come from an earlier, larger occurrence. The finite binary calculation is a version of the forced-choice argument in [power mark entropy](power_mark_entropy.md).

## 1. Whole menus in a common frame

Use the full mixed unary/binary hierarchy of height h in [exponential pressure](exponential_plain_pressure.md). Use its original forks before any restriction to expensive ancestors. At a vertex v at depth j let A(v) be the entire genuine raw terminal menu and set
\[
                            T(v)=2j+A(v).
\]
The sets decrease down a branch because each continuing step has two real leads. At a binary vertex v of depth j with children b,c the sets \(T(b),T(c)\) cannot supply x,y respectively with
\[
                            x+y-4j=2^k,\qquad k\ge2.             \tag{1}
\]
Indeed the packets would be in distinct physical branches of that parallel opening and their union a simple cycle. At a unary vertex, the one child and any opposing price a at that vertex give the same test with the second entry \(2j+a\).

Take W to be an integer bound on all positive elements of all T sets. The root maximum suffices. In the application \(W=O(M\log^C(2M))\), \(h=\Theta(M)\). Choose a random downward ray by fair coin at each binary fork, always continuing at a unary site. For an integer x in \([1,W]\) count binary steps such that, at the child taken, x is still available and the other child does not offer x. Count these steps only along the initial interval where x persists, and put \(L_x=0\) if x is absent at the root. Then
\[
                \Pr(L_x\ge l)\le2^{-l},\qquad
                \Pr(\max_x L_x\ge l)\le W\,2^{-l}.                \tag{2}
\]
At a binary fork with both children able to carry x, the choice is free. When just one retains x, choosing otherwise kills it permanently. Conditional on reaching each next such decision with x present, its survival probability is one half. This proves both estimates, including if the final level cuts off the decisions.

Fix a ray \(v_0,\dots,v_h\) with all \(L_x\le l\), for instance with \(l=\lceil2\log_2(2W)\rceil\). **For every depth i and every \(x\in T(v_i)\) at once**, at most l earlier binary indices \(j<i\) have
\[
                4j+2^k-x\in T(v_j)\quad\text{for some } k\ge2.   \tag{3}
\]
To see this, the two children account for every price of a binary node. If the other child also carried x, the reflected element could be taken on one branch and x on the other, regardless of which branch supplied the reflection. The two genuine paths would violate (1). Thus such a j counts toward \(L_x\). This reasoning does not claim that x and the reflected price can be used twice at one node.

The assertion uses no prescription of a set of positions in advance. For any fixed integer l the expected number of prices violating this budget on a ray is at most \(W2^{-l-1}\). If prices are tested only in a fixed window of \(O(h)\) consecutive integers this bound uses that window size in place of W. Along a whole ray the expected sum of all \(L_x\) is at most W by (2). This is a simultaneous bound on collisions, not a sum over all pairs of prices.

## 2. A uniform logarithmic bound on an interval reflected into the tree

Let \(S_0\ge8\) be any fixed dyadic above the bounded rung cap J. In every interval of r positions on **every** ray there are at least
\[
                             (r-8S_0-6)/14
\]
binary indices, by [aligned service](mixed_aligned.md#counting-lemma) with the binary sites declared holes. Use a unit or a genuine power at least four at all the unary sites. If at depth i a price \(x\in T(v_i)\) is fixed, and for each j in a consecutive interval \(I\subseteq[0,i-1]\) a partner as in (3) exists, then
\[
                               |I|\le14l+8S_0+6 .                \tag{4}
\]
This applies, for example, to a step-four price progression in an earlier subtree that is reflected across one power relative to x.

In the same-node version take any \(a\in A(v_i)\). In the distance variable \(1\le r\le i\), a test at r asks whether some \(2^k-a-4r\) is in \(A(v_i)\). Any consecutive run of successes has length at most (4) since both choices lift by \(2r\) to the earlier node. Consequently at the bottom node, for any \([u,v]\) in its menu of step one or two and any attainable same-parity a in the step-two case, the overlap
\[
                          [u,v]\cap [2^k-a-4h,\,2^k-a-4]
\]
has diameter at most \(4(14l+8S_0+8)\). This version costs just the description of a **single** price, with the same upper bound for all intervals and powers. In particular any even price \(a\) in a run of even prices gives such an overlap test against the whole run, including self-reflection.

## 3. Consecutive runs anywhere, including at high price

On this ray at **every** depth \(i\ge h/2\), the longest consecutive integer interval of the whole menu has width \(O(\log M)\). There is no fixed position or chosen dyadic in this assertion. More generally the same bound holds for the smaller of the widths of two step-two runs of opposite parity with lower endpoints within \(i/10\) of each other.

Indeed write p for this node's maximum and u for the smaller lower endpoint. The [logical scale mesh](circumference_mesh.md#3-descent-and-scope) and [short minimum](shadow_prices.md#1-results-and-scope) on proper raw occurrences give an actual price within \(o(i)\) of **every** point of \([0,p]\). Use the uniform error on this one derivation. For an ordinary interval take just that interval. In the two-run case use both for now. Shorten the interval or runs from the right if necessary to width at most \(i/10\), rounding down on their own grids.

Take the least dyadic D at least \(u+i\), so \(i\le D-u\le2p+2i-u\) and more precisely \(D-u\le u+2i\le p+2i\). Clamp \(D-u-2i\) into \([0,p]\) and choose a in the actual menu within \(o(i)\) of this clamped value. Then
\[
                          i-o(i)\le D-u-a\le2i+o(i).
\]
In the two-run case choose the run matching the parity of a. The entire selected interval is inside \([D-a-4i,D-a-4]\) for large i, since its upper endpoint is at most \(u+i/5\). Section 2 bounds its width by \(O(l+S_0)\). As \(i\gg l+S_0\), this also bounds the original width in the single-interval case and the smaller original width in the two-run case.

There are **exponentially many disjoint terminal bodies** with this conclusion. The good rays have probability \(1-o(1)\) by (2). Every individual ray has probability \(2^{-\Omega(h)}\) by the binary count of §2 on the entire ray. At depth h the corresponding different bodies are disjoint as in [the exponential pressure argument](exponential_plain_pressure.md#3-what-is-under-the-last-layer). Their price maxima are still \(\Omega(M)\), with orders unrestricted. In particular one cannot hide all the expensive terminal runs high above the cheap residue window if one requires a consecutive interval wider than a large constant times \(\log M\).

## 4. A long run removes an entire reflected price window up to logarithmic exceptions

There is a stronger conclusion for a fixed run length. Choose a fixed integer \(m\ge 1000(S_0+1)\). In addition to the single-price tests, keep track of the events at any level i that its node admits all prices \(a,a+2,\ldots,a+2m\), for each possible a. Fix i,a for one test. As before, arriving at that event after d binary steps where only one child can lead to the event has probability at most \(2^{-d}\). There are at most \(hW+W\) tests. Thus on rays of probability \(1-o(1)\) each such event pays at most \(l'= \lceil4\log_2(2W+2h)\rceil\) forced directions. This and the earlier good-ray test can be imposed together.

Suppose the indicated run occurs. For each dyadic D form the set of **all** same-parity terminal prices b in \(A(v_i)\) with
\[
                         4\le D-a-b-2m,\qquad D-a-b\le4i .
\]
For each such b the integer distances r in
\[
                    4r\in[D-a-b-2m,D-a-b]
\]
make up an interval of at least \(\lfloor m/2\rfloor\) positions inside \([1,i]\). A binary fork at any corresponding depth \(i-r\) is forced for the single event. Otherwise another occurrence below the other child at the same depth i gives the required run price \(D-b-4r\). Combining it with the actual b at the chosen vertex makes D. This argument still uses only one child path on each side, even when the positions depend on different b.

The union of these distance intervals over **all** b and D has order \(O(l')\). Each component has length at least \(\lfloor m/2\rfloor\), so the aligned count supplies at least a fixed positive fraction of binary positions in each. All those positions are among the same \(l'\) forced directions. Consequently for every D,
\[
  |\{b\in A(v_i): b\equiv a\bmod2,\
               D-a-4i\le b\le D-a-2m-4\}|=O(\log M).             \tag{5}
\]
Indeed already the largest r in each interval has at most four preimages b at fixed D. The price windows in (5) are macroscopic at linear depth, and the count applies to the entire menu there, not just to the run used to find the window. These tests are nonvacuous on large descendants for both parities because [fixed terminal runs](terminal_runs.md) supplies the chosen fixed m, though it does not locate their starts.

## 5. Forced positions at several scales with a bounded description

Fix an event at level i specifying membership of **two** offsets \(a,b\) in the menu of the current node. If \(a+b\) is divisible by four, each earlier depth
\[
                      j=i+(a+b)/4-2^k\quad(0\le j<i)
\]
is either unary or requires a forced direction for that event. At a binary j if both children can lead to the event, take a from a successful continuation below one and b from one below the other. Their joint price \(a+b+4(i-j)=2^{k+2}\) is impossible. Hence the probability that the event occurs with at least d of these depths binary is at most \(2^{-d}\). This version does not need a cost for describing the absolute depth \(2i+a\). If j is unary with actual opposing price menu U, one additionally has
\[
                  \{\, (a+b)/2-u:u\in U\,\}\cap A(v_i)=\varnothing .
\]
In fact any such occurrence would close with u at cost \(2(i-j)+(a+b)/2=2^{k+1}\), a forbidden dyadic when \(k\ge1\). The case \(k=0\) cannot have \(j<i\) for positive prices summing to a multiple of four.

The same proof works for any fixed set of prices and the union of all indicated earlier positions. For any fixed bound on the offsets or size of a finite local pattern, the expected number of binary exceptions, counted only on occurrences of the pattern, is at most one **per pattern**, regardless of the number of dyadic scales. One may therefore test many directions at past levels of any repeated bounded pattern. The argument does not by itself prevent all the required positions from being unary.

## 6. Verification

The [control](check_costly_row_reflection.py) and [receipt](check_costly_row_reflection.txt) exercise (1)–(4) on finite matched trees, with several prices on a branch and independent placements. The probabilistic proof is finite. The application to physical bodies depends on the written matched-tree and mesh reductions. This result bounds runs and the number of earlier binary reflections. It does not bound the order of the underlying graph.
