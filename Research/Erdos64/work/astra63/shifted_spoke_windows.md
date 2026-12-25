# A shifted-power bound needing only one parity

This uses powers to **index the physical source tips**. Distinct prices may differ by an arbitrarily large factor. In particular there is no logarithm for summation over the prices and no need for a run of both parities. The count below is local in the target. It does not give a bound independent of the number of target intervals.

## The comparison producing the arms

Work in the [one-defect setting](terminal_comparison.md), with at least one fixed dyadic-free ordinary pole F available as in [exterior caps](exterior_caps.md). Its minimum and maximum prices are d and b. Denote by W a positive integer, sufficiently large, tending to infinity. Let \(a_i\) be the spare of a private module with actual label edges. Assume at least two such edges, distinct inside ends, and that **folding these edges to one vertex** \(s_i\) gives a simple dyadic-free two-pole \(G_i\) between \(a_i,s_i\), with terminal degrees at least two and all other degrees at least three. The fold here is individual to the module. The labels need not agree on different modules. It suffices to assume this hypothesis on each module separately and use no simultaneous folds.

Assume
\[
              |G_i|+k|F|<N,\qquad k=\lceil 4W/(d+1)\rceil .
\]
Place the fresh k-copy series chain between the two roots of \(G_i\) with both end edges as in the cap comparison. Its interior has full degrees. The forced dyadic uses the whole passage of the chain and a single simple passage of \(G_i\). Unfold the last edge to get one actual label \(z_i\) and an arm from \(a_i\), of price
\[
           p_i=P_i-t_i,\qquad P_i\text{ dyadic},\qquad
           4W\le t_i\le CW,                                  \tag{1}
\]
where \(C=10(b+1)\) suffices. We use **only this one price** from the module. The interval for \(t_i\) follows from \(k(d+1)+1\le t_i\le k(b+1)+1\). The label can depend on the comparison. A bare assertion of the presence of some long arm would not give (1).

## A finite packing lemma

Use a packing A on m sites of h disjoint directed paths, with positions counted separately on each physical path, starting at zero. For each record i take an interval \([l_i,x_i]\) on one of these paths, called the first rail. Distinct records have disjoint first rails. Write \(x_i\) also for its coordinate. Take a direct simple arm from \(x_i\) to the target \(z_i\in A\), internally off A, of cost
\[
             P_i-\tau_i,\qquad 3W\le\tau_i\le CW.
\]
Require each \(P_i\le M\) to be dyadic. Also require simple paths from \(l_i\) to \(z_i\) of costs
\[
      x_i-l_i+P_i-\tau_i+g,
          \qquad g\text{ even},\quad 2W\le g\le (2C+4)W.       \tag{2}
\]
These paths may use the first rail and a second rail on A, but no other A sites except their own target. If the second rail is on the same physical path as the first, it lies strictly **later**. Supports of different records off A are disjoint. The direct and adjusted arms within a record are alternatives only.

Take any one interval J of at most W sites on any one physical path. Count only records with \(z_i\in J\), their rails disjoint from J, and A in a dyadic-free graph. Their number is
\[
                    O\big(h+(m+hM)/W\big).                    \tag{3}
\]
In particular it is \(O(m/W)\) for \(W=O(m/h)\), \(M=O(m/h)\). No long segment of a concatenation by formal edges will be used as part of a cycle.

Fix the physical source path. If it contains J split the records according to side of J. Further split by the bit \(x_i-\tau_i+z_i\bmod 2\), using the coordinate of \(z_i\) in J. We claim the integers
\[
                                  x_i+P_i
\]
in each class have pairwise separation greater than W. Otherwise take such a pair \(x_i<x_j\). Put
\[
    g=x_i+P_i-x_j-P_j+\tau_i+\tau_j-|z_i-z_j|.
\]
This is even by the bit, and lies in the range of (2). Use the direct i arm, the path section from \(x_i\) to \(l_j\), the adjusted j arm and the portion of J joining the targets. This last portion is trivial at coincident targets. The source section misses J and all j rails except its final site, because the first rails are disjoint in source order and the second j rail, if on this path, is later. The arms are disjoint off A and the closed curve just described is one simple cycle. Its price is
\[
          P_i+P_j+(x_j-x_i)-\tau_i-\tau_j+g+|z_i-z_j|
                             =2P_i .
\]
This proves separation. The positions on a source of order n lie in a range of width at most \(n+M\), giving (3) on summation. The same proof works locally with just a subinterval of source tips, substituting its order for n. Importantly, the first arm **does not weave**. If both arms wove, the first arm's second rail could cut the source section.

## Allowing a longer target interval

Suppose the source first rails lie in a single interval I of length H, and J now has length K with arbitrary \(H,K\). Require I disjoint from J and the second rails disjoint from J. If targets occur weakly **decreasing** as the sources increase, the count improves on splitting into W-bins. In fact it is
\[
                           O(1+(H+K+M)/W).
\]
Use the same bit and the integers \(x_i+P_i-z_i\). In their difference the term \(-|z_i-z_j|\) is already included. The proof of separation is otherwise identical. Weak decrease is forced, for example, within separate physical bins on a longest formal concatenation with I earlier, when the two arm prices in any tested pair sum to more than H+K. Strictly increasing targets would give a lengthening reversal. Repeated targets are allowed. For the opposite location of J the same reversal works by reading the earlier pair first.

## Application to the one-parity ladders

Use [the thin-traversal proof](thin_traversals.md) through its bin and ladder selection. Drop **both** the second-parity requirement and the full interval conclusion. Keep the hypothesis on the number of bare prices and the bounded gcd-one-or-two menu. Use only records whose retained module passes the individual comparison above. One can impose that requirement before selecting ladders. All arms to actual labels of this module are long as there, so the labels lie outside both of their own rail bins.

At one dyadic floor D write \(L=\log D\). A violation of the proposed cutoff \(m/L^3\) after the short-arm discards yields matched ladders with \(\Omega(m/L^8)\) ranks in total, each with at least \(D/L^5\) ranks, and at most D ranks per ladder. First choose a **fixed** assignment of which rail is earlier in the formal order, and choose X to be that earlier rail, indexing by its increasing order. Write \(r=\lfloor D/L^{30}\rfloor\). For one record per ladder take the first X tip as \(l_i\) and the tip following r ranks as \(x_i\). The second rail is on a different path or later on the same path.

On the r intervening ranks, including the one at \(l_i\) but excluding the one at \(x_i\), weave from \(l_i\) to \(x_i\) by any even prefix and then follow X. These paths supply **every even gain** from \(o(rD)\) to \(rD/3\) over the direct X section, in the sense that some uniform lower threshold \(o(rD)\) suffices. Here is the parity detail. Use the first \(2u\) menus of [section 2](thin_traversals.md#2-a-ladder-needs-very-few-prices), \(u=\lfloor D/L^{33}\rfloor\), to make an even-step grid of width much greater than D at total cost \(o(rD)\). For the baseline on every rung, of price p, consider \(p+x+y\bmod 2\) with x,y the rung-tip coordinates on their respective rails. First thin to ranks of a common bit using their **maximum** prices. In the first \(2u\) ranks we need not use those maxima. To ensure even parity of the initial gain, do the following instead: before the thinning, for each rank fix a translated bounded menu with its minimum as baseline and a pair with the moderate even difference used there. Thin also by the two additional bits for that baseline and the lower price of that pair. This costs at most a constant factor in the ladder size. Take u to be even by rounding down and subtract minima so the bounded menus contain zero. In those menus retain the even subprogression of their sum **starting at even offset** from the baseline sum, possible by the elementary interval argument there. All three blocks have even size and constant respective bits. Hence every price of the initial grid has precisely the parity of the X section, and later even prefixes of maxima preserve that parity. Indeed the rung bits add to the change modulo two by cancellation of the intermediate rail endpoints. As in the cited proof successive extensions change the fixed cost by at most \(5D\) per pair, so the grids overlap and reach the asserted upper end. The selection of \(l_i,x_i\) is on the thinned ranks. All rail sections are private on different ladders.

Set \(W=\lfloor rD/(100C)\rfloor\). Append the fixed access of price at most \(2D+1\) from \(x_i\) to the spare, then the actual arm from (1), setting \(\tau_i=t_i-\text{access price}\). This gives (2) and the direct arm, as \(2D+1=o(W)\). In a growing sequence of orders at most N the order comparisons hold with \(N=\infty\); for a finite test use the individual inequalities as stated. By packing maximality each direct arm has at most \(m/h\) internal sites. Thus \(M\le m/h+1+CW\).

In this application \(m/h\gtrsim rD\). Indeed the ladders supply disjoint physical paths by weaving on each ladder through nearly all its original rungs. If there were fewer ladders than h, all these paths together would beat m since the total number of ranks is \(\Omega(m/L^8)\). Otherwise take any h. This proves the bound. The same counting applies if the initial cutoff and exponents have fixed constant factors.

Suppose all the usable targets lie in q specified physical intervals of at most W sites. For singleton intervals no rail contains its own target. When using nonsingleton intervals assume in addition that the actual label used has a route of length greater than W from each of the two rail tips of its rank, internally off A. Then neither rail is wholly inside the interval by packing optimality. The direct arm alone need not have this length, but any other such route gives the exclusion on that side. At most a constant number of rails straddle endpoints, including for overlapping choices of the specified intervals. Thus (3) gives at most \(O(qm/W)\) ladders.

Since there are \(\Omega(m/(D L^8))\) ladders, a contrary supply forces
\[
                           q=\Omega(D/L^{38}).
\]
In particular it cannot have all the labels of the individually folded modules in a set of \(o(D/L^{38})\) actual sites, even if their prices lie at arbitrarily disparate scales. The conclusion also applies directly when each selected rank can be given (1) to such a target set by other means. The proof uses one record per ladder for this count. The bounds on D are asymptotic and the comparison pole and menu list are fixed.

There is no proof here that every relevant module passes the fold, that there are few actual target sites at this smaller scale, or that these particular bare menus occur always. In particular the forest bound \(O(m/D)\) is on a different scale and does **not** by itself give the needed target bound. Written proof, no Lean check.
