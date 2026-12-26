# Adjustable returns of power-scale price

The [two-spectrum rule](two_spectrum_parity.md) needs a wide interval on the outside of the two long arms. Here the extra paths used to build that interval can have prices up to \(D^{3/5}\). Merely replacing a fixed cost by this larger bound in the earlier estimates would not suffice. In particular one unit of variation per paid path may cost more than D in total.

Use the packing A of m sites, the full embedded order and comparison hypotheses and the **three-socket** long arms of [physical intervals](physical_intervals.md), at dyadic scale D, with \(L=\log_2(2D)\). Write x for the source, z for the long target, and U,V for their distinct original \(D/128\)-bins. The long maximum is in \([D,2D)\). The approach may have the \(D^{1-\epsilon}\) cost allowed there, with \(\epsilon>0\) fixed. We use that the number of ordered bin pairs is \(O(mL/D)\) and the partner argument gives ordinary gaps including the first price \(o(D/L^c)\) for every fixed c after negligible losses. We need the actual physical supports and the closing rule there.

For each record suppose there is also a short return **from the same x** to \(y\in A-V\), \(y\ne x\). All its options meet A just at x,y. The short tips form a matching. Off A, supports are private across records, including between short and long options of different records. A short return may intersect its own long support. Write E for its nonempty set of offered prices, \(d_i=\min E,\ p_i=\max E\). For fixed \(K,F\ge1\) require
\[
 \begin{split}
          &p_i\le D^{3/5},\\
          &E\text{ contains a translated menu of difference gcd one or two,}\\
          &\qquad\text{of diameter at most K and maximum at most }K d_i,\\
          & |3E-E|\ge d_i/L^F .                                  \tag{1}
 \end{split}
\]
The last inequality is an integer cardinality test. It asks for no physical repetition. Fixed factors in the first and last inequalities are harmless, or one may increase F and use a slightly larger power below \(13/20\) in the first inequality, as the checks below show.

**Claim.** For each fixed integer \(J\ge1\), the number of such records is less than \(m/L^J\) eventually. The final cycle forced by a contrary family has physical length \(D/2\). This is a written deduction under the cited inputs.

## Two calculations about sums

We measure a gain relative to the rail by new cost minus old cost, and a saving by its negative. All sets in either calculation contain zero. If their difference gcd is one or two, passage to an even subprogression below gives the straight parity.

**Packet calculation.** Suppose n independent sets have diameter at most H, positive widths with sum W, and \(|3S-S|\ge M\ge2\) in each, with \(H\le 10D\). Select a common gcd one or two, dividing by it and translating minima to zero. In using this calculation, n and W refer to the retained class, whose actual original widths will be comparable up to the specified logarithmic losses. Split into packets of \(l=\lceil 10\log(2L)\rceil\) sets, natural log, leaving a remainder fixed at zero. Assume \(n\gg l\). Use W for the sum after dropping the remainder. Each packet has at least \(M/2\) sums (and at least two). Indeed by [the Plünnecke–Ruzsa estimate](logarithmic_amplification.md#the-integer-argument) adding S to Z gives at least \(|Z|^{3/4}|3S-S|^{1/4}\) sums. Iterate from one, using \(M\le4H+1\). Each packet has gcd one after normalization. Thus by [uneven sums](uneven_sumsets.md), all values on the common grid occur throughout the hull apart from an end loss at each side at most
\[
                  O\left(\frac{l^2 H W}{n M}\right)
                  \ \le\ O(l^2 H^2/M).                           \tag{2}
\]
The bound follows from maximum packet width at most \(lH\) and total excess cardinality \(\gtrsim nM/l\). The fixed division and restoration only change constants. The same estimate works if the cardinality hypothesis is first bounded below up to an absolute factor, using two as the trivial minimum. Rounding costs a bounded amount in the applications.

**Paired detours.** Fix dyadic d,p with \(d\le p\le D^{3/5}\), and \(d\le d_i<2d,\ p\le p_i<2p\). On disjoint rail gaps we have independent detours, each providing gains
\[
                            S_i=\{0\}\cup (\alpha_i+E_i).
\]
Suppose \(|\alpha_i|\le C_0 R\) and \(\alpha_i\ge-p/4\), where \(R\ge d/16\), \(R=O(d+L^{C_1})\), and \(R\le p\) for large D. Here and in this calculation the constants are fixed. Suppose their number n satisfies, for fixed \(C_2\),
\[
             np\ge D/L^{C_2},\qquad
             d\le D^{1/3}\ \Longrightarrow\
                   n\ge D^{13/20}/L^{C_2}.                      \tag{3}
\]
Then we can use gains of every **even** value in an interval of width at least \(D/L^{C_3}\) contained in \([0,D/64]\), for some fixed \(C_3\). The gains are independent of the rest of the route, with no promise that a very large total cost would fit it.

For \(d>D^{1/3}\), each gain set has width between \(3p/4\) and \(O(p)\) and gcd dividing two by (1). Apply (2) to a largest gcd class, using \(M\gtrsim d/L^F\). The upper end of its sum hull is \(\gtrsim np\) and the lower end is nonpositive. The end loss is \(O(l^2 p^2 L^F/d)=o(D/L^c)\) for every fixed c. This proves the assertion by truncation.

For \(d\le D^{1/3}\), n exceeds p by a positive power of D. Start with \(\lceil A_0 p\rceil\) sets for a sufficiently large **constant** \(A_0\). Use the cheap menu in each, translated by the indicated offset. At least half have a common difference gcd. Keep that class and use zero on the other records of this initial group. [The short-menu grid](variable_projection.md#the-grid) gives a step-two progression of width at least \(A_0 p/3\) for growing p (we use this assertion only at \(p\to\infty\)). Its absolute costs are \(O(p R)=o(D/L^c)\) for every fixed c. If its parity is odd, it can be shifted by one other odd choice whenever needed. Here is a way of ensuring parity without requiring such an extra choice: for menus of gcd two with odd base, omit one of those odd-base menus if their number is odd. For gcd one the full consecutive interval from uneven sums lets us take the even part. Thus the base parity can always be made even at bounded loss.

In the remaining sets use the choices zero and the positive maximum. Pair odd maxima, discarding at most one. These are even jumps of size \(O(p)\) in total per jump, with total available increase \(\gtrsim np\). Choose \(A_0\) larger than the constant required to absorb every jump. Adding the jumps one at a time gives overlapping even grids, so truncation proves (3)'s conclusion again. In particular a very long maximum was not charged on every one of the initial adjusting pieces.

## Reductions on the long scale

Suppose there are at least \(m/L^J\) records along a growing sequence. Apply the partner test before thinning. Discarding \(O(m L D^{-4/5})\) records suffices. Take a common bit of minimum long price plus the two endpoint coordinates on their respective oriented packing paths, as in the [parity test](physical_intervals.md#bringing-the-circumference-down-to-the-arm-scale). Any two remaining records of one ordered bin pair can now close if their sources have a connector on the straight parity of width \(D/L^c\) and maximum cost at most \(D/16\), avoiding V and their own supports off the two source ends. The target segment in V can be trivial.

Fix
\[
          a=J+\lceil K+F\rceil+40,\quad b=100a,\quad M_0=100b,
          \quad T=D/L^{M_0},\quad R_0=\lceil L^{20a}\rceil.
\]
Thin to dyadic classes d,p as in (3), at cost \(O(L^2)\). For \(p\le L^{40a}\) apply [physical intervals](physical_intervals.md) with the cheap menus and an increased fixed logarithmic exponent. For clarity, in its near proof the savings gcd divides two from this menu. The single-price count can take a most frequent lower price of the cheap menu and every span is strictly longer than that lower price. In its remote proof the projection of [variable menus](variable_projection.md) applies. Use the menus on one ear per replacement, the other ear fixed. The grid from a common gcd class loses \(O_K(1)\) at the ends. As above omit at most one odd-base replacement in the gcd-two case, using the straight gap instead, and take the even differences for gcd one. The paired destination bins and middle windows there avoid both end records, so the permitted own intersection does not affect either construction.

Assume then \(p>L^{40a}\). Split into the near case where x,y are on the same path at distance at most T and the remote case comprising the others. One case retains at least \(m/L^{a-5}\) records for large D.


## Remote pairs

Subdivide the original bins into pieces of length \(\lfloor T/8\rfloor\), with shorter last pieces allowed. Subdivide these in turn into tiny bins of length
\[
                    R=\max(R_0,\lfloor d/8\rfloor),
\]
again with possible shorter last bins. There are \(O(m/R)\) tiny bins as \(R=o(T)\) and \(h=O(m/D)\) whenever the scale occurs. Each short ear joins different tiny bins. Take one representative per unordered tiny-bin pair. The cheap menus cost \(O_K(R)\) and have bounded diameter, and all tips and interiors are private in the short family. [Adjustable bin projection](variable_projection.md#bin-and-point-projections) bounds the number of ordered pairs by
\[
                O_K\big(m R^{-2/9}\log^{14/3}(2R)\big)
                                      =o(m/L^a).
\]
Delete singletons of ordered pairs. Greedily choose two records from one ordered pair and delete everything touching either tiny bin, losing at most \(2R\) records per step. Choose one representative of each retained pair of records.

Group representatives by source piece and original long target bin V. The original bin-pair count gives \(O(m L/T)\) groups, so some group contains \(\gtrsim T/(RL^{a+1})\) pairs. Choose the extreme representatives by source as the two long end arms. All intervening source tiny bins lie between them. Every paired destination bin is outside the source piece by distance and misses V by the representative's hypothesis. Thus in any intervening pair one may replace the gap between the x tips by both short ears and the gap between the y tips. All replacements use disjoint bins and avoid both end supports.

Fix the second ear at its minimum. In the gain set of the first, \(\alpha\) is this minimum plus the destination gap minus the source gap. It is \(O(R)\) in absolute value and at least \(-R\ge-p/4\) eventually. Conditions (3) hold, with a fixed loss exponent absorbing \(M_0\), since \(p\ge R\) and \(R=O(D^{1/3}+R_0)\) in the cheap case. The resulting even increase at most \(D/64\) added to the straight price at most \(T/8\) gives the closing connector.

## Near windows

Take a common direction and reverse coordinates if necessary so x is the earlier tip. Also keep a common dyadic floor t of the spans. Then
\[
                       p\le 2t,\qquad t\le T,
\]
since every actual short price is at most its span by optimality. (In fact \(p\le t\).) Use the ordered long-bin pairs to find one U,V with at least \(D/L^a\) records. Take the two extreme source positions. Discard records within \(3t\) of either extreme, so the short ears at the remaining records have both tips strictly between these extremes. All these sites are in U.

Partition into windows of \(4t\) consecutive sites, allowing truncated ends. One of two offsets differing by \(2t\) keeps at least half the ears inside individual windows. Discard windows with fewer than \(t/L^{2a}\) such ears, losing \(O(D/L^{2a})\) in total. The remaining number of windows is at least \(D/(tL^{2a})\) for large D. Within each, some common cut strictly separates the ends of at least \(t/L^{3a}\) ears. Indeed each closed span covers at least t of the at most \(4t\) cuts between sites.

In one window let S comprise the savings from simple passages between its ends using just that window and its assigned short ears. Savings are nonnegative by optimality, of maximum at most \(4t\), and include zero. They have gcd one or two by (1) applied to a single ear. Put
\[
                                Q=|3S-S|.
\]
We have
\[
           Q\ \ge\ \max(t/d,d)/L^{5a},\qquad
           \max S\ \ge\ t/L^{5a}.                              \tag{4}
\]
For the d term just reflect one ear menu in its span. This also gives the width assertion if \(d\ge t/4\), using \(Q\le4\max S+1\) on that ear alone. For \(d<t/4\) the minimum already saves at least \(t/2\).

For the other bound take the crossing list at the chosen cut, ordered by x, and mark new minima of y. From any unmarked i choose an earlier minimizing j. Their tips strictly interlace \(x_j<x_i<y_j<y_i\). Using the two minimum prices separately gives savings \(s_j,s_i\). A reversal gives another saving
\[
          H=x_i-x_j+y_i-y_j-d_i-d_j,\qquad
          s_i+s_j-H=2(y_j-x_i).
\]
Here one takes the first ear, follows P backwards between the two inner tips and takes the other ear, where P denotes the packing path of U. These signatures decrease strictly over the unmarked entries, so Q bounds their count by \(0\in S\). At marked entries the spans decrease strictly. Each fixed single saving can occur at most \(2d\) times since each minimum is in \([d,2d)\). This proves (4). As in [the signed count](linear_signed_count.md), these are cardinality statements only.

Apply the packet calculation to a largest gcd class of whole windows, with \(H=4t\) there. The total width is at least \(D/L^{8a}\) for large D. By (4) the end loss is
\[
                       O(l^2 L^{5a}\min(td,t^2/d)).
\]
It is \(o(D/L^{8a})\) if \(t\le D^{13/20}\), since the minimum is at most \(t^{3/2}\). It is also that small if \(td\le D/L^b\). In both cases the actual even savings supply the closing connector between the original extremes, on a segment of length at most \(D/128\).

It remains to treat
\[
                     t>D^{13/20},\qquad td>D/L^b.              \tag{5}
\]
If at least half the list at each of the chosen cuts consists of unmarked entries, then \(Q\ge t/L^{4a}\) and the loss is \(O(l^2 L^{4a} t)=o(D/L^{8a})\) by \(t\le D/L^{M_0}\). We have the same conclusion. Otherwise one cut has at least \(t/L^{4a}\) **marked** entries. Their x sites increase and their y sites decrease strictly, with all x sites preceding all y sites.

## Putting both ends on the first side

Change the two long arms now. Use the first and last x of this marked list as the two ends. Their parity bits and the pair U,V have not changed. The new straight source connector lies entirely on the x side of the cut. The whole y side is free.

Pair the remaining entries consecutively in list order. The gaps inside these pairs on each side sum to at most \(4t\). Discard pairs with either gap greater than \(L^{6a}\), retaining at least \(t/L^{5a}\) pairs. Their x gaps are disjoint and their y gaps are disjoint, including endpoints. Replace any selected x gap by its two short ears and their y gap. This uses each rail site at most once, because the straight route stops before the y side. There is no claim that such a detour could be made while walking past the nested family on the original rail.

With the second ear at its minimum again the gain set has the required form, with \(R=\max(d,L^{6a})\). In particular \(\alpha\ge-L^{6a}\ge-p/4\). Both conditions (3) follow from (5) and \(p\ge d\). The even increases up to \(D/64\) added to the new short straight connector give a width \(D/L^{C_3}\) and largest price below \(D/16\). They avoid V since the whole window lies in U. The end arms miss the interior supports of the selected short ears. The closing rule gives a physical \(D/2\)-cycle, proving the claim in the last case.

**Scope.** The requirement of a cheap translated menu in (1) matters. A short route whose only adjustable prices are at a much greater scale has not passed this test. Repeated y sites must first be thinned to a matching, with any losses paid in the count. The power bound on \(p_i\) concerns the offered short family, not every path in the graph. [Finite controls](check_power_returns.py) · [receipt](check_power_returns.txt). There is no Lean check of this argument.
