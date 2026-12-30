# Closing a power by unwinding two bare prefixes

30 December 2026 UTC. This supplements [fixed-label prices with an extra pole](extra_pole_prices.md). A power can be caused mainly by a long winding path through an exact network. The test below deletes such stations directly, without demanding a unit step in the menu at the real label.

## 1. A station with many nested choices

Use x,v,F,s as in [the extra-pole setup](extra_pole_prices.md#1-setup-and-data). Assume the bare x,v passage lengths of F are all s. Use a particular actual power path of length Q from x to a label h, with its final attachment at r fixed, and let a be the price on that final attachment. Keep the support available off the tested rail interval except at x and h. If the power is allowed to use the opposite pole v, the whole F, including v if used below, must also be private and off the interval. There is a separate convention below if v is to be missed.

For fixed \(c>0\) take
\[
                    Q\ge c s^2,\qquad a\le C_0 s              \tag{1}
\]
for any fixed \(C_0\). For all sufficiently large Q there is a positive integer \(j\le J=J(c,C_0)\) such that actual prices on the **same** x,h support, with the same last attachment, include
\[
                  Q-\{j l:\ \epsilon Q\le j l\le(1-\epsilon)Q\}   \tag{2}
\]
for every fixed \(\epsilon>0\), with threshold also depending on \(\epsilon\). Here one j works independently of \(\epsilon\) for each record. This assertion is a written consequence of the [nested prefix formula](exact_decorations.md#2-a-cost-reduction-in-one-unused-alternative) and [dense gain calculation](exact_decorations.md#5-a-bounded-step-for-the-long-gains).

Indeed F has the exact series-parallel decomposition with compulsory end edges on the two alternatives at a parallel occurrence, by [the pole count](large_gcd_service.md#through-expansions-and-their-pole-incidences). In applying that count choose a complete restoration at each internal bivalent in the successful fold. The common folded terminal can be used for this structural test. All subsequent passages for the present station simply use the retained actual last attachment.

Use exact coordinates increasing from x, and let r have coordinate b. Record those nested parallel occurrences \([l_i,r_i]\) where the prefix first crosses the nontarget branch and then enters the target branch from the other side. At a series separation follow the actual through part to the factor containing the target, or stop at a joint. The notation \(r_i\) denotes a coordinate, distinct from the site r. As in the cited formula, retaining any subsequence of these crossings still gives a real simple prefix. This applies also if F itself is parallel, since a crossing of its top opposite branch merely visits v. If the original prefix avoids v, no selected subsequence introduces v: a top parallel crossing hitting v was not present, and in a series chain the target is reached before the final pole without any change to the order of factors.

With m the number of recorded crossings, the full price is
\[
 Q=a+b+\sum_{i=1}^{\lfloor m/2\rfloor} 2(r_{2i-1}-l_{2i})
                       +[m\text{ odd}]\,2(r_m-b).
\]
Each summand \(G_i=2(r_{2i-1}-l_{2i})\) can therefore be **subtracted** independently by omitting the corresponding whole pair. The \(G_i\) are distinct positive integers, at most \(2s\), by strict nesting at both ends. Their sum is \(Q-O_{C_0}(s)\). Thus \(m=\Omega_c(s)\), and a fixed positive multiple of s gains lie in \([c' s,2s]\) for some \(c'>0\) depending on c. Also \(s\to\infty\) by the quadratic prefix bound and (1).

Use the dense gain argument at scale s with these comparable gains. Its first packet of \(o(s)\) gains gives a progression of multiples of \(j\le J(c,C_0)\), from cost \(o(s^2)\) and of width much greater than s. In that proof the residue-zero start is assured by grouping the lower members of the couples by residue modulo j. Now use **all** remaining gains, even those below \(c's\). Group by residue modulo j into packets of j terms, omitting fewer than \(j^2\) gains. Each packet offers zero or its whole value, divisible by j and at most \(2js\), so the progression extends without a gap on that lattice. The omitted costs are \(O_J(s)+o(s^2)=o(Q)\). This proves (2).

## 2. Counting on real rails

Suppose now the starts lie on actual disjoint physical paths of total V sites, with f paths. Any labels of H on these paths are counted as additional break sites, as are any other designated unavailable sites. Denote the total number of paths after splitting at them by e, so with no additional breaks \(e\le f+|H|\). Assume no station starts at a break, and assume that the support choices of §1 are private off H, avoiding these path pieces except at their own starts. No power passage can visit another H site internally. One may split a bounded number of conflict colors first. Assume the graph is dyadic-free and of order at most N, with the labels strictly below N in number. All arcs are physical. The same calculation works if they come from a fixed realization at true costs, with no formal steps in the counted pieces.

For \(2\le R\le M\), with the selected powers bounded by M, the number of stations of §1 with \(R\le Q\le M\) is
\[
                 O_{c,C_0}\big(V/R+(e+|H|)\log(2M)\big).        \tag{3}
\]
We may take the upper bound M to be any polynomial in an ambient order parameter. For bounded R use just distinct starts.

Fix an actual Q and one step j of (2). Write u for its odd part. Let r be the multiplicative order of two modulo u, taking \(r=1\) if \(u=1\). Then \(1\le r\le J\). For Q large,
\[
                       P=2Q/2^r
\]
is a dyadic at least four, divisible by the full two-part of j, with \(P\equiv2Q\pmod j\). Split the path pieces into intervals of at most \(\lfloor2^{-J-4} Q\rfloor\) sites. Inside each interval take one rail-coordinate residue modulo j at a time. Pair consecutive stations in that class disjointly. For every such pair at displacement d the number \(2Q+d-P\) is a multiple of j. It can be split as two multiples of j, each in \([\epsilon Q,(1-\epsilon)Q]\) with, for example, \(\epsilon=2^{-J-6}\). Indeed half that number is at least \(Q/2\) and at most \(Q-2^{-J}Q+2^{-J-5}Q\). Rounding to neighboring multiples costs at most J.

Use the two indicated savings, one on each arm. The intervening rail now gives a physical power P between the **real** labels. If they agree this is a forbidden cycle. Otherwise for this Q,j and coordinate residue all these openings are disjoint except for their label ends, since their horizontal intervals are disjoint. The [fixed-power projection](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces) pays at most \(2|H|\) such openings. At most one station per interval was unpaired. Summing the \(O_J(1)\) residue and step choices gives \(O_J(V/Q+e+|H|)\) stations. Dyadic summation proves (3).

In particular for exact prefixes with \(Q\ge c s^2\), we may discard (3) and assume the actual last attachment at its chosen receiver has maximum greater than \(C_0s\), taking \(C_0\) as large a fixed constant as needed. The short x,r approach then gives [the fixed-label margin, unit and count](extra_pole_prices.md#2-the-last-attachment-is-an-actual-small-boundary-piece) at that maximum, though it need not have magnitude comparable to Q when the old prefix carried most of Q. A sharper formulation follows.

## 3. A price deflection comparable to Q

Let p be the **maximum** of the last attachment at its actual label, and allow its chosen price a to be any value up to p. Keep \(Q\ge c s^2\). There is \(\delta=\delta(c)>0\) such that (3) holds for **all** these stations with \(p\le\delta Q\). In the remaining class the short approach has maximum at least \(\delta Q\) and satisfies (1) of [the extra-pole test](extra_pole_prices.md#1-setup-and-data). This latter menu does not visit v. If v is allowed one can add the original power too, when the two choices are both on the available support.

To check uniformity, first take \(p\le Q/4\), so that the sum of the paired gains is at least \(Q/2\) for large Q. The density, comparable-scale selection, step bound J and initial \(o(Q)\) cost in §1 can be fixed using just c, since all gains are distinct and at most \(2s\). The last extension now reaches at least \(Q-p-o(Q)\). Fix that J and take \(\delta=2^{-J-9}\). The savings in (2) for the **specific** \(\epsilon=2^{-J-6}\) of §2 contain all required multiples for large Q. This is the only place where a small ratio of last cost to Q was used. In the other case \(p>\delta Q\) dominates s. The fixed short approach therefore preserves linear cardinality and positive relative margin at its own maximum. Enlarging by the original power raises the maximum by at most a constant factor and cannot raise the minimum.

## 4. Trading a small price loss for an extra logarithm

Here is a uniform extension. Write \(L=\lceil\log_2(2Q)\rceil\), and let \(1\le W\le c_1 L\) for a sufficiently small absolute \(c_1\). Suppose \(s^2\le WQ\). There is an absolute C such that for this Q the number of stations with
\[
                            p\le Q/2^{C W}
\]
is
\[
                   O\big(W^2(V 2^{CW}/Q+e+|H|)\big).             \tag{4}
\]
Every other station has a genuine unit, linear count and positive relative margin on a same-label menu avoiding v at maximum at least \(Q/2^{CW}\). The coefficient in \(c_1\) can be chosen so \(CW\le .01 L\). With \(W=o(L)\) the lower price retained is \(Q^{1-o(1)}\). Unlike the fixed-ratio statement, adjoining a much larger isolated power to this latter menu need not preserve a constant relative count.

For precision, in the small-p case the g-list of §1 has n distinct integers of maximum \(2s\) and sum at least \(Q/2\), so \(Q/(4s)\le n\le s\) and \(s/n\le4W\). Put \(m=\lfloor n^{3/4}\rfloor\). Some full m-group in sorted order has range at most \(16Wm\). In its first half pair consecutive terms. At least \(m/10\) pairs have difference at most \(256W\), and thus there is a common step \(j\le256W\) occurring \(\gtrsim m/W\) times. This produces width at least \(c_2m/W\) before deletions by using one term per such pair. In the other half take a list in one residue modulo j in an interval of length \(c_2m/(4W)\). It can have size \(\gtrsim m/W^3\) by partitioning. Pair from the two extremes inwards. The resulting differences sum to \(\gtrsim m^2/W^6\). Drop fewer than \(j^2\) pairs in total by grouping the lower choices of both systems by residue to make the starting sum zero modulo j. The width losses \(O(W^2)\) in pair count and \(O(Wm)\) in the second family are negligible. All surviving second-family differences can be added with overlap. Since \(s\le\sqrt{WQ}\) and \(n\ge\sqrt Q/(4\sqrt W)\), this gives width much larger than \(2sj\), at initial cost \(O(ms)=Q^{7/8+o(1)}\). The final extension by the remaining gains in packets of j reaches
\[
                          Q-p-Q^{7/8+o(1)}
\]
or higher. Thus the savings progression fits §2 with \(J=\lceil256W\rceil\). Taking \(C=1024\) and \(c_1\) sufficiently small gives both required rounding margins. Summing that count over at most J steps and j residues for each proves (4). For the other stations \(p\gg s\), so §3 applies to the short approach.

The [finite controls](check_unwinding_station.py) and [receipt](check_unwinding_station.txt) verify the paired deletion identities on small nested interval systems and the two-end congruence arithmetic. They do not give a formal certification of the density estimates or of the exact-network inputs.
