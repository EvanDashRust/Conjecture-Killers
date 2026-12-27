# Eliminating arbitrarily deep parallel splitting with bounded pieces in series

This is a finite input for [a weaker rank requirement](parallel_rank.md) at the actual one-defect and unrestricted minima. The sides of a split can have arbitrarily disparate passage lengths. The leaves can be **arbitrarily long strings**, each constituent of order at most B. No restriction on the depth, balance, total order or number of forks is made.

## Physical model

Use a finite dyadic-free simple graph. Start with one fork, a pair of distinct sites joined by two branches with disjoint interiors. Each branch is either

* the direct edge, a unit,
* a terminal string, or
* a pair of ordinary edges, one from each site to its corresponding site in a new, private fork, together with the entire new fork.

Everything recurses finitely. All choices at distinct branches are private, apart from their prescribed contacts. A terminal string consists of \(p\ge1\) disjoint connected two-port graphs with single joining edges and a single attaching edge at each end. Each graph has order at most \(B\ge4\). Its two ports are distinct. Its simple passage prices have difference gcd one, contain two prices differing by one or two, and have maximum at least twice the minimum plus two.

We use one further hypothesis, on every branch other than a unit, **including** a branch leading to a new fork. The set E of halves of its even passage lengths, with both attachments counted, contains
\[
          p_0,\quad q_0+1,\qquad
               p_0,\ q_0\text{ powers of two at least two}.         \tag{1}
\]
Either power may depend on the branch. Using one offered price of each kind will suffice.

**Result.** The whole network from the first fork has order bounded by a computable function of B. This conclusion requires the fork. A lone string is allowed to have unbounded order. We will also bound the number of forks when **one slot is left open**.

### Why the two prices exist

In the application the interior F of the branch, after dropping the two external attachment edges, is a connected full pole with two bivalent terminals s,t, all other sites of degree at least three. Assume \(|F|+1<N\), where N is the [one-defect minimum](terminal_comparison.md#exact-reduction). Join the terminals to one fresh bivalent. The new graph is simple, smaller than N, and has no other bivalent. A forced dyadic must pass through the new site, giving \(2p_0\) with attachments restored.

For the other price identify the two terminals, deleting a possible loop or suppressing a duplicated edge. There is at most one common neighbor by square exclusion. The adjacent case with a common neighbor cannot occur. Otherwise the triangle at the two bivalents leaves a nonempty rest attached only at the common neighbor. Keep that rest with the neighbor, pruning it if a leaf, to get a smaller one-defect witness. In the remaining adjacent case the merger has degree two. In the nonadjacent case the merger has degree four with no common neighbor, and degree three with one. In the last case only the common neighbor could newly be bivalent. The graph is simple and has order \(|F|-1<N\). A forced dyadic uses the merger and opens to a path of its original length in F. Both incident edges cannot lift on the same side since F was dyadic-free. In particular the coalesced edge to a common neighbor cannot occur on this dyadic, since it would permit such a lift. Hence \(2q_0\) occurs before restoring the two attachments. This proves (1), also when the two ports have a common neighbor.

## More than half of every sufficiently long upper interval

There is a computable K depending only on B such that every nonunit branch has
\[
 b=\max E,\qquad |E\cap[b-t+1,b]|>t/2
                   \quad(K\le t\le b,\ t\text{ integral}).          \tag{2}
\]
An interval here is measured down from the **actual largest even price divided by two**. In particular its location is fixed.

### A terminal string

Set \(C=B(B+1)\). For a string with p constituents write u,v for its actual minimum and maximum prices including all \(p+1\) ordinary edges. Thus
\[
                      v\le Bp+1,\qquad v-2u\ge p-1 .
\]
By [addition of the independent constituent prices](unbounded_strings.md#the-cost-of-a-long-part-of-a-string), for \(p\ge B+1\) every integer of \([u+C,v-C]\) occurs. In particular if \(t\ge K_0=64(B+1)(C+2)\) and \(b\ge t\), then \(p\ge(2t-1)/B\), so this interval contains both parities. We have \(b\ge(v-C-2)/2\). Among the last t positive integers ending at b there are at least
\[
                 \min\{t,b-\lceil(u+C)/2\rceil+1\}-(C+1)
\]
members of E. Indeed above \(\lfloor(v-C)/2\rfloor\) we charged at most \(C+1\) losses. This count exceeds \(t/2+2\). After subtracting \(t/2\), the first alternative before losses is \(t/2\) and the second is at least
\[
        b/2-(u+C)/2\ge(p-1-3C-2)/4 .
\]
This proves the strengthened tail bound in the string.

### Following one longest even passage

At a nonunit branch take a longest even passage. It goes down l successive forks to a terminal string T. Ending on a unit is impossible by parity. Number the successive forks \(1,\ldots,l\). Each step costs two physical edges. The portion in T has its longest even price \(2b_T\), where \(b_T=\max E(T)\), and
\[
                            b=l+b_T .
\]
At fork i call the other branch its rung. This is the two-rail setup, with one edge on each rail between successive positions. Two neighboring rungs cannot both be units, by square exclusion. At each nonunit rung use its two prices from (1), writing \(a_i=p_0,\ d_i=q_0\). The corresponding **outputs** in E include
\[
                         i+a_i,\qquad i+d_i+1 .                    \tag{3}
\]

The primary outputs \(i+a_i\) are distinct. In fact no such output can equal **any** output \(j+y\) from a later rung, or \(l+y\) from T, using halves y of even prices there. Taking the two opposite directions at the earlier fork would give a cycle of physical length
\[
                     2a_i+2(j-i)+2y=4a_i
\]
in the rung case, and likewise with l in the string case. This is a simple cycle, including when T is at the very fork where the split is made. No independent realization of prices on the same rung is required.

Suppose (2) fails for some \(t\ge K_0\). We must have \(t>b_T\) by the terminal string result. Take the last \(r=t-b_T\) fork positions. Every primary output there lies in the tested interval and they contribute at least \(\lfloor r/2\rfloor\) distinct prices. All T outputs, shifted by l, are also in the interval and disjoint from them. Thus \(b_T<K_0\), since otherwise the string surplus already proves (2).

### Paying for the unit rungs

The r positions have at most \(t/2\) nonunits and no adjacent units. Split at every adjacent pair of nonunits. This gives at most \(2(t/2)-r+2=b_T+2\le K_0+2\) alternating runs. Indeed a run of nonunits needs one fewer cut than its length, and at most two unit sites overall can be initial or final. There are at most \(K_0+2\) outputs in the tested interval outside the primary outputs of these r positions, by their lower bound.

Consider one alternating run of length L with w positions after it. In this run all nonunit indices have the same parity. Their second outputs \(i+d_i+1\) have the other parity, so cannot hit primary outputs within this run. Nor can they hit an earlier primary, by the cycle argument. They all belong to the tested interval, since every index considered is at least \(l-r+1=b-t+1\). At most \(w+K_0+2\) distinct second outputs can occur in this run. Each value is obtained at most once for each power \(d_i\le L+w+K_0\), since \(i+d_i+1\le b\). Hence
\[
         \lfloor L/2\rfloor
             \le (w+K_0+2)(1+\lfloor\log_2(L+w+K_0)\rfloor).       \tag{4}
\]
This bounds L computably in terms of w and B. For example when \(L\ge w+K_0\), in each range \([2^j,2^{j+1})\) compare \(2^{j-1}\) with \((w+K_0+2)(j+3)\). Once the former is larger it stays larger.

Start with the last run and repeat for at most \(K_0+2\) runs, always using the previous upper bound for w. This bounds r and hence \(t=r+b_T\). Take K strictly above this bound and at least \(K_0\). This proves (2) for every branch. The proof did not assume (2) inductively about its rungs.

## Bounding the tree

Let h be the greatest number of forks along a descent from the initial one to a terminal option. Since two direct parallel edges are impossible, there is at least one nonunit choice at every fork. Write \(Q=64(B+1)^3\). Any terminal string with \(p>Q\) constituents supplies an interval \([u+C,v-C]\) whose upper endpoint exceeds twice its lower endpoint by at least \(p/2\).

At the fork where it occurs take this string and descend on the opposite side until reaching a unit, a short string, or another long string. The additional cost on the way is at most \(2h\). Use price one on a unit, a price at most \(BQ+1\) on a short string, or the analogous whole interval in a long string. These give actual cycles by joining the two branches of the fork. The excess above twice the lower endpoint of the resulting sum interval is at least \(p/2-2h-BQ-1\). A nonnegative excess forces a dyadic, so every terminal string satisfies
\[
                              p\le 4h+2BQ+2 .                      \tag{5}
\]
This estimate does not depend on which option has the longer path.

Now follow a deepest descent. Take the opposite branch at each of its h forks as a rung. Each nonunit rung satisfies (1) and (2), and by (5) none has even a physical price greater than
\[
                         2h+B(4h+2BQ+2)+1 .
\]
Apply [the rail bound](rail_tail.md#all-scales) to these h positions. It gives a computable bound on h solely in terms of B. There are at most \(2^h-1\) forks and at most \(2^h\) terminal choices, counting units as well. Together with (5) this bounds the physical order. Denote an integer upper bound by \(T_B\), increasing it to at least \(BQ+4\).

## Leaving one slot open

In the same model one branch at one fork may be completely absent. Require (1) only on complete nonunit branches. No passage information about the missing slot or the branches leading to it is needed. Then the **number of fork sites** is bounded by a computable \(U_B\). The orders of strings in this statement are not bounded in advance or in the conclusion.

Take the path of forks down to the open slot. At each of its h forks the other branch is a unit, a single string or a complete smaller tree with two extra attachments. All smaller trees have order at most \(T_B\). For \(h\ge2\) every string with \(p>Q\) on this path can close with a neighboring rung using just two rail edges. The neighbor offers either a fixed price at most \(T_B+2\) or a whole interval of nonnegative excess. Thus \(p/2< T_B+4\). All rung prices are now at most
\[
                W_B=2T_B+B(2T_B+8)+4 .
\]
Choose a power S greater than \(2W_B+8\). The [aligned estimate](mixed_aligned.md#counting-lemma) using a primary power at every nonunit position gives \(h\le8S+6\), which also holds for \(h=1\). Therefore one can take
\[
                            U_B=(8S+6)(2+T_B).
\]
When \(h=1\) a single long string may still be present. In the rank application the volume of such strings is accounted for on the entire restored spine.

For k open slots, \(k\ge1\), there are at most
\[
                        2(k-1)+(2k-1)U_B
\]
fork sites. Take the ancestral tree of the k missing positions as marked leaves. It has \(k-1\) forks where both directions continue, and at most \(2k-1\) maximal nonempty unary runs. Apply the one-slot argument to each run with its complete side trees, stopping just before the next branching or open slot. The only strings still without an order bound occur opposite singleton runs.

## Scope

The price tests are on ordinary full poles, and all realized sums use independent **physical** choices. The conclusion permits free binary branching by two ordinary leads per child and arbitrary series length at terminal slots. It does not cover arbitrary four-terminal connectors at internal steps. It supplies the missing local bound for contracting whole parallel regions in [the rank argument](parallel_rank.md). No new graph order search is used in this lemma.
