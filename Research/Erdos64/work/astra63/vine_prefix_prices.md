# Price savings on an arbitrary long prefix, including variable terminal lengths

30 December 2026 UTC. This removes exactness from [the prefix unwinding test](unwinding_station.md) at a cost governed by the number of pair sums in the through menu. It also gives a trade between the count at one **real** receiver and the count at the original opposite pole.

## 1. Statement on a single path

Let F be a connected unweighted simple two-terminal through graph with poles x,v, meaning every edge is on a simple x,v path. Let K be its set of simple x,v path lengths and \(s=\max K\). Define \(B=|K+K|\). Fix a simple prefix R in F from x to a site r, of length p. For \(p>30s\) there are positive integer gains
\[
           1\le g_i\le 6s,\qquad
           \sum_i g_i\ge p-20s,\qquad
           \max_a\#\{i:g_i=a\}\le B.                          \tag{1}
\]
Every subcollection can be **subtracted** from p on an actual simple x,r prefix using only F. If R avoids v, every selected prefix can avoid v as well. The sum \(K+K\) in the multiplicity bound is numerical only. There is no condition on degree, cycle lengths or the number of missing incidences.

### Locating the opposite pole on a vine

The block chain of F is between the terminals. The part of R before its final block costs at most s, since it extends by taking any remaining through passages. The final block cannot be a bridge. Call its chain poles a,b in order from x, and its part of R the path P from a to r, of length \(l\ge p-s\). Every simple a,b path in this block has length at most s. Every cycle in it has length at most \(2s\), using two disjoint approaches from a,b to that cycle.

Use the [elementary vine construction](vine_triples.md#a-vine-and-the-path-intervals-it-omits) on P with its integer coordinates from a. Recall the bypasses \(E_i\) between indices \(x_i,y_i\), starting at \(x_1=0\), ending at \(y_m=l\), with disjoint interiors off P. They have \(x_i<x_{i+1}<y_i<y_{i+1}\) and \(y_i\le x_{i+2}\) where defined. Each bypass and its P interval form a cycle, so \(y_i-x_i\le2s\). Their vine cycle C uses all bypasses and all remaining P gaps except the open pieces
\[
                         J_i=P[x_{i+1},y_i]\quad(1\le i<m).
\]
Here the edges of each \(J_i\) are omitted, including the single edge if its ends are consecutive. These pieces have positive lengths \(l_i\le2s\); their closed intervals can share an endpoint. The cycle consists of two a,r arcs U,V with P indices increasing along each, and each \(J_i\) joins one arc to the other, with its interior off C. In order along P, their directions of crossing alternate. These properties follow by following the odd and even bypasses respectively, with the joining P sections, allowing zero length at a common endpoint. The case of only one bypass would contradict \(l>2s\).

Approach \(C\cup P\) from b avoiding a and stopping at first hit, using a trivial approach when applicable. Such an approach exists by 2-connectivity. If it hits P at index t then \(t\le s\), by following P up to that hit and going to b. A hit in an open \(J_i\) may be extended along that piece to one end, now a vertex of C of index at most \(3s\) different from a. If the first hit is in a bypass interior, \(x_i\le s\) by travelling along P to \(x_i\), then on the bypass to the hit and on to b. Thus the hit precedes \(y_i\le3s\) on the indicated arc. The resulting approach to C meets it just at a point c different from a. It avoids all \(J_i\) with first index greater than \(4s\). Call the a,r arc containing c the arc U. In particular c precedes every such late \(J_i\) on U.

### Independent savings

Use just the \(J_i\)'s whose initial index on P is greater than \(4s\). The total P length not in these pieces is at most \(8s\): all the earlier pieces end by \(6s\) and the rest of the vine cycle costs at most \(2s\). Pair the remaining pieces successively, dropping at most one more of length at most \(2s\). Name the arc running from the **start** of the first piece of each pair to the **end** of the second W, and the other arc W'. These names may interchange the roles of U and V, but are constant through the pairing because directions alternate. Let \(u_i,v_i\) denote increasing arc coordinates of the two ends of \(J_i\) on W and W' respectively. Both sequences are nondecreasing. For a pair \(i,i+1\), \(u_{i+1}>u_i\): the actual path P strictly advances from the starting point of the pair to its ending point. The intervening gap on W' may be a single site.

On P replace this pair and the intervening gap by the W segment instead. This simply uses bypass \(E_{i+1}\) in place of the P interval from \(x_{i+1}\) to \(y_{i+1}\). Its open part is off P and disjoint from the other selected bypasses. Any shared endpoint between consecutive substituted intervals is just traversed once. These replacements thus preserve simplicity. They avoid b if P did, since if b itself is on C then it lies in the early portion by the earlier test. All modified parts are in the original final block, so the original x,a part can remain unchanged.

The saving of that pair is
\[
                  g_i=l_i+l_{i+1}+v_{i+1}-v_i-(u_{i+1}-u_i).
\]
It is at most \(6s\). The sum of even the signed savings is at least \(l-12s\), since the W intervals are disjoint in edges. Ignore nonpositive savings.

### Multiplicity

For every late i, approach its end on V from a on V. Cross \(J_i\), then go back on U to c and leave to b. This is a simple a,b passage since the approach from b misses the late pieces and otherwise avoids C except at c. After adjoining the same outer choices in F it has length
\[
                               k_i=k_*+u_i+v_i+l_i\in K
\]
for one constant \(k_*\), even if W is V. Thus
\[
                       k_i+k_{i+1}-g_i
                          =2(k_*+u_{i+1}+v_i).
\]
The right side strictly increases through the pairs. Hence at most B pairs have any fixed saving. This proves (1).

## 2. A numerical trade at the true receiver

In the [extra-pole setting](extra_pole_prices.md) append the actual last attachment from r to h. Its chosen price a is fixed and \(Q=p+a\) is the power at x. Suppose \(Q\ge100s\) and \(a\le Q/4\). The number N of distinct prices to this h, on the same prescribed support and with that same last choice, satisfies
\[
                            (N-1)|K+K|\gtrsim Q^2/s^2.         \tag{2}
\]
In fact (1) gives at least \(Q/(12s)\) positive gains. Distribute them into B lists with no repetition within each list. For a list of t distinct positive integers its subset sums have cardinality at least \(1+\lfloor t^2/4\rfloor\) by moving the selected lower half to the upper half one step at a time. Even for one integer there is one unit of excess cardinality. Adding the lists adds their excess cardinalities, since actual subcollections are independent. Cauchy–Schwarz now gives (2). The attachment remains disjoint from the modified prefix because it is at a joint or a direct slot.

## 3. The paired power opening

For an actual family of stations on real paths use precisely the disjointness and comparison conditions of [the winding count §2](unwinding_station.md#2-counting-on-real-rails). In particular every modified prefix must be on the permitted open support. Use V for the total physical site count of the paths, e for the number of pieces after the actual breaks, H for the label set. At power Q, let \(1\le W\le c_1\log_2(2Q)\) and assume
\[
                          B s^2\le W Q .
\]
The number of such stations with last-attachment maximum at most \(Q/2^{C W}\) is
\[
                   O\big(W^2(V 2^{CW}/Q+e+|H|)\big)           \tag{3}
\]
for absolute C sufficiently large and \(c_1\) sufficiently small. All remaining stations of this class have a genuine same-label unit step, relative count and relative margin at maximum at least \(Q/2^{CW}\) on a shorter approach omitting v. For fixed W this is comparable to Q. If instead \(Bs^2\le W_0 Q\) for fixed \(W_0\), one can sum the estimate over dyadic \(Q\ge R\) up to M at total cost \(O_{W_0}(V/R+(e+|H|)\log(2M))\).

To see (3), suppose the last maximum is at most \(Q/2^{CW}\). The condition implies \(s\le\sqrt{WQ}=o(Q)\). In (1) choose one representative per different positive gain. Their number n satisfies
\[
                          Q/(12Bs)\le n\le6s,
                \qquad s/n\le12W .
\]
Moreover \(Q=O(s^2)\) by the prefix bound, so \(n\ge Q^{1/2-o(1)}\). Apply [the dense small-step construction](unwinding_station.md#4-trading-a-small-price-loss-for-an-extra-logarithm) to these n distinct gains at upper scale \(6s\) and parameter \(72W\). Its seed proof requires only the preceding density and size bounds. More explicitly sort and choose a group of \(\lfloor n^{3/4}\rfloor\) consecutive values of width at most an absolute constant times \(W n^{3/4}\). Repeated bounded differences in its first half give a step \(j=O(W)\), and the opposite extreme pairs in the same residue in a short interval in the second half give width \(\gtrsim n^{3/2}/W^6\gg sj\). The grouped lower choices make the start zero modulo j as in the cited proof. The seed cost is \(O(n^{3/4}s)=Q^{7/8+o(1)}\).

Extend now with **all unused gains** in (1), including any further copies of the chosen representative values. As before, batches of j in each residue class cost at most \(6sj\) each and are available independently. The losses are at most \(j^2\) unused terms plus the seed-group contributions. Consequently prices \(Q-jl\) are available for every multiple \(jl\) between \(Q^{7/8+o(1)}\) and at least \(Q-Q/2^{CW}-Q^{7/8+o(1)}\), using \(\sum g_i\ge Q-a-20s\). Taking C large compared to the implicit constant in \(j=O(W)\) and then \(c_1\) small, the two-end procedure of [the winding count](unwinding_station.md#2-counting-on-real-rails) applies. It uses equal Q and j, the same coordinate class on two nearby real starts and a dyadic congruent to \(2Q\bmod j\). This proves (3).

If the final maximum exceeds that threshold, it dominates s, so the short approach in [the fixed-label test](extra_pole_prices.md#2-the-last-attachment-is-an-actual-small-boundary-piece) proves the stated menu conclusion. These arguments impose neither a structural decomposition of F nor an assignment of labels to its other internal bivalents. In particular \(B=1\) reproves the exact case by the same argument. The B factor can be large, and neither estimate covers a prefix whose winding is insufficient for the stated threshold.

The [control](check_vine_prefix.py) and [receipt](check_vine_prefix.txt) check the two orientations, weights, subset replacements and pair count in 105,976 paths on synthetic vines. This does not prove the existence argument or the asymptotic winding estimate.
