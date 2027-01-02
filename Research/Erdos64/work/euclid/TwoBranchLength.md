# A strict improvement beyond two squared binary logarithms

2 January 2027 UTC. Conditional on the inputs of [OrdinaryVolume](OrdinaryVolume.md), plus the ordinary price inputs specified below. This gives a numerical leading term with a strict, unevaluated gain. It does not by itself improve the order of growth of the squared logarithm for general graphs.

## 1. Statement

Use the physical order n, arbitrary nonempty cut S of size s covering all original low sites, and path cap L off S of OrdinaryVolume. Assume its uniform hypotheses. On ordinary strict bodies use the uniform terminal count \(|A|\ge c_0 p\) at growing maximum p, a run of eight consecutive prices at that maximum scale (any location), maximum gap \(o(p)\) including the initial gap, and the one-spare unit theorem on genuine cut shores. The source statements are [Astra linear_terminal_unbounded](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_terminal_unbounded.md), [consecutive](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/consecutive.md), [vanishing_gaps](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/vanishing_gaps.md) and [spare_unit](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/spare_unit.md). Retain their comparison guards. Then there is an absolute \(\eta>0\) on these inputs such that eventually as \(n/s\to\infty\)
\[
                \boxed{\quad L\ge(2+\eta)\log_2^2(n/s).\quad}     \tag{1}
\]
We first obtain the coefficient two by joining independent branches. Next we exclude equality by a price that forces a positive fraction of all the choices. No limit assertion in this proof is made uniform over varying analytic hypotheses.

## 2. Two large child occurrences on the same path

Write \(H=\sqrt{L/2}\). If (1) fails for all positive \(\eta\), take a sequence with \(\log_2(n/s)\ge(1-o(1))H\). Here \(L\to\infty\) by RelativeSquareLog. By OrdinaryVolume there is an eligible strict ordinary raw X of order \(V\ge 2^{H-o(H)}\) with no open site in S. All simple paths in it have length at most \(3L+4\) by splitting at its two ports.

At every occurrence of X the number of immediate raw children plus the number of logical sites is at most \(2^{o(H)}\), uniformly. Indeed their through prices are through \(3L+4\), and [OrdinaryVolume (4)](OrdinaryVolume.md#1-statements) gives the bound on logical order at growing price. There are at most quadratically many links and at most p raw factors on a link at current price p. For bounded p the finite logical estimate suffices. The depth is at most \(3L+4\), by strict price decrease.

The first generation of ordinary children **avoids both old ports**. At a parallel opening each selected nonbare branch uses two real leads. At a rigid opening each port supplies precisely one physical incidence to each of two links. Thus a nonbare incident link has an initial unit lead there before the first nonbridge block of its chain. In particular the largest immediate child still has order at least \(2^{H-o(H)}\) and lies wholly off S.

Below that child there exist **two immediate children of a common parent** each of order \(2^{H-o(H)}\) or greater. To check this, in the subtree starting there follow a child of greatest physical order at every step. At each occurrence the sites not covered by this next child are bounded by the logical order plus the sum of the other child orders. Sum along the line, including the final node. There are at most \((3L+5)2^{o(H)}=2^{o(H)}\) summands of either kind, with the individual logical sizes at most \(2^{o(H)}\). Some other child therefore has the claimed order, and so does the chosen child of that parent.

These two bodies meet in at most one site, a terminal of both if present. This follows from simple rigid edges, consecutive chain contacts and the private leads at a parallel opening. If disjoint, a shortest connecting path in the parent joins one terminal of each and has interior outside both. If they share a terminal use the trivial connection there. From the indicated terminals take longest simple paths **in the respective children** with free other ends. The concatenation is simple and avoids S. Consequently one of these bodies, call it Y, has a designated terminal from which every simple path in Y has length through \(L/2=H^2\). We have
\[
                             |Y|\ge 2^{H-o(H)}.                 \tag{2}
\]
The other terminal is not prescribed as the end of this argument's paths. This matters for the next payment.

## 3. Binary choices of nearly the same price

Encode any occurrence in Y by its descent. Its price p always means its true terminal maximum. First fix a small relative tolerance \(0<\epsilon<1/10\). Use the bands \([(1+\epsilon)^j,(1+\epsilon)^{j+1})\), \(j\ge0\), through L. Record the stopping depth, and for each band the position of the move leaving it if one occurs, with the chosen child index. This part costs \(o_\epsilon(H)\) bits. Indeed there is at most one exit per band and the position data cost \(O_\epsilon(\log^2 L)\). By OrdinaryVolume (4) each exit has index length at most \(o(\sqrt p)+O(\log(2p))\) at growing price. Sum the supremum per band by a geometric series, first cutting off bounded prices. This is uniform in Y and L at fixed tolerance.

A move staying in the band has at most two eligible children, by the incompatible-pair test in [ForkVolume §3](ForkVolume.md#3-a-paid-fork-on-a-single-descending-line). The unique child costs nothing. If there are two, record one bit, and call the step paid. The descent making the selected moves has
\[
                    \sum_{\rm paid}p_{\rm parent}
                                            \le(1+\epsilon)H^2 . \tag{3}
\]
Indeed every such step allows the maximum of the opposing child, at least \(p_{\rm parent}/(1+\epsilon)\), to be traversed while entering the selected child. ForkVolume's physical path can start at the **designated** terminal of Y. We need not pay for other steps outside this sum.

A paid move is plain when it is a parallel split and the selected branch consists of a single raw on the two unit leads. Otherwise it has a unit change available outside the continuing child. In parallel a second raw on that branch supplies it. In the rigid case the two eligible directions are on a three-edge cut with the marker. At least one shore is nonsingleton, and its expanded turn is a 2-connected graph with only the three contacts possibly bivalent, supplying a unit by the stated input. The choices are usable with every transit of the continuing child. This assertion is for **paid** moves only.

Uniformly on all lines the number of nonplain paid moves is \(o_\epsilon(H)\). First restrict to one band with lower endpoint \(q\asymp H\). If a linear number occurred, at the first paid fork close its selected child at cost through \(2\epsilon q+o(q)\) using the other alternative with its child at minimum. For a rigid cut the two shore connections are obtained by joining the corresponding marker-to-link paths and erasing repetitions on each shore, as in [TwinMenus §2](TwinMenus.md#2-why-the-genuine-nonplain-steps-are-sparse). The costs other than the two high raw children are bounded by their respective price drops. Use the remaining movements in this band on the way to its last raw, fixing one reference each and retaining a unit pair at every further nonplain paid move. Their total maximum is through \(\epsilon q\). Together with the closure this gives an interval of width \(\Omega(q)\), upper price through \(3\epsilon q+o(q)\), independently addable to that last raw. Subtract the interval from a power in \([0.4q,0.8q]\). The residual lies in \([1,q]\) and meets the last raw by the gap input. This is impossible.

For fixed \(\tau>0\) there are boundedly many bands meeting \([\tau H,H/\tau]\). Below this range there are at most \(\tau H+1\) moves by strict price decrease. Above it there are at most \(1.1\tau H\) paid moves by (3). Let \(\tau\downarrow0\) after the upper limit. This proves the asserted little-oh.

We may therefore choose \(\epsilon\downarrow0\) sufficiently slowly along the sequence that both the index and nonplain bounds are \(o(H)\). For precision use \(1/j\), \(j\ge11\), only past the threshold where both ratios are at most \(1/j\), increasing j in succession. The same bands are used throughout each instance. No information about a sampled line is required to choose the bands.

## 4. The equality regime occupies almost every reference position

On a line write k for the number of plain paid moves. Let \(p_i\) be the parent price at the i-th such move, \(1\le i\le k\). A plain step costs two on the selected branch, and all other steps have positive cost. Hence
\[
          p_i\ge 2(k-i+1),\qquad
          k(k+1)\le\sum_{i=1}^k p_i\le(1+o(1))H^2 .             \tag{4}
\]
All bit strings thus have length at most \(H+o(H)\), including the nonplain paid moves. By (2) and the subexponential bound on logical sites per occurrence, there are at least \(2^{H-o(H)}\) different occurrence records. By retaining a most frequent set of index instructions, stop depth and bit length t, we obtain \(2^{H-o(H)}\) different strings of the **same** length \(t=H+o(H)\). On all these strings \(k=H+o(H)\).

The nonnegative numbers \(p_i-2(k-i+1)\) are nonincreasing with i and have sum \(o(H^2)\). Thus uniformly on that list
\[
                        p_i=2(k-i+1)+o(H)
                              \quad(i\ge H/4).                 \tag{5}
\]
Fix in advance a genuine reference movement on every parent-child incidence, of cost \(u\) through the price drop. At a chosen plain step it is exactly two, the only choice. Follow each string until just before its plain paid step \(j=\lfloor19H/20\rfloor\), counting from one. Let Z be the raw there. Then
\[
                        p_Z=H/10+o(H).
\]
Between the steps \(\lceil H/4\rceil\) and j, the total reference cost **other than the two units at each plain paid move** is \(o(H)\) by (5) and telescoping. Let F denote total reference cost from Y to Z, and \(F_i\) the cost before the i-th plain paid step. In the backwards distances \(F-F_i\) this portion of the line covers from zero through more than H. Except for \(o(H)\) integer positions, these distances lie in stretches with spacing two. More precisely the intervening intervals due to other moves have total length \(o(H)\), and there are \(o(H)\) of them since every such movement is positive. The same bound holds on deleting any fixed-radius neighborhoods of those intervals.

## 5. One price would have to survive too many forced bits

Take the largest power D through H. The actual price set A of Z contains \([a,a+7]\) and \(|A|\ge c_0p_Z\) for large H. For every \(y\in A\) consider the window
\[
                       D-y-a-7\ \le\ 2r\ \le\ D-y-a .
\]
Its r values lie between \(H/8\) and \(H/2\) by (5) for large H. Discard windows touching a deleted interval or its fixed neighborhood in §4. This discards only \(o(H)\) values of y, since changing y by one shifts the window by one half and each has bounded width. Every remaining window has a value \(r=F-F_i\) at a plain paid step i by the spacing two. Hence for some \(x\in[a,a+7]\),
\[
                               x+y+2(F-F_i)=D .
\]
By pigeonhole **one** x works for at least \(c_1 H\) different y on this line with a fixed positive \(c_1\), e.g. \(c_0/200\) after decreasing \(c_0\le1\). For this x the positions i are distinct. The root-coordinate price \(z=F+x\) is in every translated raw menu on the prefix to Z. At each of these positions it cannot be present in the translated menu of the other eligible child. Otherwise use that realization opposite the chosen branch's realization of \(F+y\), removing the two copies of \(F_i\). The two alternatives at the parallel node have disjoint interiors and form a genuine dyadic cycle. The other alternative is allowed a different internal structure from the chosen plain one.

To count the strings, fix the common instructions of §4. Read independent fair bits, terminating an invalid record as failure. The choice of whether a bit is needed is determined before reading it by the current node, exit schedule and selected bands. Fix any integer z at the root. The translated sets are nested under every substitution, so on moving to a level where just one of two eligible children can keep z the conditional probability of keeping it is at most one half. Therefore the probability of reaching **any prefix** on which z has survived at least \(c_1 H\) such choices is at most \(2^{-\lceil c_1H\rceil}\). This follows successively at the first, second and later forced choices, with termination before a required choice counting as failure. No assumption that Z is chosen before the bits is needed.

There are at most L possible z. Thus there are at most
\[
                           L\,2^{t-c_1H}=2^{H-c_1H+o(H)}
\]
strings of this type, contradicting §4. This proves (1) by excluding every sequence approaching or exceeding the putative coefficient. The proof does not produce a numerical value of \(\eta\).

## 6. What is still compatible

The price count in §5 does not allow filling arbitrary sparse positions on a binary line. Its force comes from the near equality in (4), which leaves a vanishing proportion of exceptional reference costs. A shorter line with a positive density of omitted positions may still permit all the reflected holes of TwinMenus. The result is a strict constant gain in a necessary lower bound. It does not contradict a subpower upper bound on L.
