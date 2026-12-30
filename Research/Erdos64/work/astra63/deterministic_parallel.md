# A finite height test on binary splits with additional siblings and shore turns

30 December 2026 UTC. This is a localized, deterministic form of [the full plain subtree argument](plain_subtree.md). It exhibits the exact size license for every donor comparison even when the one-defect minimum N is finite. It does not presume a height bound on the whole derivation. All logarithms are to base two unless marked otherwise.

## 1. Data

Take a physical tree of height h in a single ordinary derivation strictly below N. At each internal node there are two alternatives as in [the incompatible-pair expansion](binary_minimum_frontier.md#2-a-partially-expanded-physical-circuit). In each alternative the selected child is one literal ordinary raw term in the crossing slot. There may be further raw siblings in its own serial list. In a rigid opening the two crossing slots form a three-edge cut with the marker; include the independent turns on the two nonsingleton shores when present. At a parallel opening both actual outer leads are present on either branch. Each node menu has maximum at most p. Each parent menu is exactly the union of the two child menus translated by the respective movement menus (the other raw terms in the slot, actual unit costs and any required shore turns). Thus every downward substitution is independent of the continuing child.

On a move e write \(P_e\) for its maximum cost and \(V_e\) for the sum of its raw siblings' and nonsingleton turns' maxima. We have
\[
          V_e\le P_e\le 2+2V_e,\qquad P_e\ge2.
\]
A move with a sibling or a nonsingleton turn has a unit pair by [unit passages](spare_unit.md). Each such term has diameter at least half its maximum by the [one-spare comparison](spare_detour.md). Every move costs at least one since a rigid cut has at least one nonsingleton shore. On every descending chain \(\sum P_e\le p\) by the physical extension. At a split, the two child prices add with a fixed closing cost at most the sum of the two movement maxima, using the siblings at fixed choices and shortest passages between the two crossing contacts of each shore. Their lengths are at most the sums of lengths via the old marker contact. The comparison uses two different approaches to that contact only to bound the shortest length, never in the closing cycle itself. Every such sum avoids dyadics. A plain node is parallel with no additional raw terms on either option.

We prove that for **every fixed** \(C>0\), at all sufficiently large p with an available ordinary donor of bounded order,
\[
                         h< p/\log^C(2p).                       \tag{1}
\]
The donor can be obtained below N from an ordinary leaf in the derivation by [the donor setup](donor_trim.md#setup). The fixed upper bound on its order is unevaluated. For a particular physical tree it suffices to use any given donor, of actual order v. The test below provides explicit sufficient inequalities.

## 2. Finite conditions and the order reserve

For a candidate \(h\ge4\), \(h+1\le p\), put
\[
\begin{split}
 q&=1+\lfloor\log(2p/h)\rfloor,\qquad
 a=2D(q)+1,\qquad
 g=a+1+\lfloor\log p\rfloor,\\
 D(0)&=D(1)=0,\qquad D(j)=D(j-1)+2^{j-2}(D(j-2)+1).
\end{split}
\]
Require \(2g\le h\). Write \(d=\lfloor\log(h/(2g))\rfloor,\ G=p/2^d\). Put
\[
 \eta=1/100,\quad l=23,\quad
 m=\text{first power of two at least }100(6v+1),\quad
 \beta=1/(32m),\quad
 s=\lceil\log(100/\beta)\rceil,\quad \xi=\beta\,2^{-l-8}.
\]
For \(k_0=\lceil d/4\rceil,\ k_1=\lfloor d/2\rfloor,\ r=k_1-k_0+1\), write
\[
                      A=3\sqrt{d\log G}+3\log G .
\]
The following conditions are sufficient to exclude the tree.
\[
\begin{split}
   &2^{h-1}\ge v(4p+1),\quad k_0\ge s,\quad k_1+l\le d,\quad
                      2^{k_0}\ge32mg,\quad 2\log(100G)\le d-k_1,\\
   &\frac{A}{r}
       \left(\frac1\eta+\frac{2^{l+s+4}(l+s)}{\xi}\right)
                      \le\frac1{20}.                             \tag{2}
\end{split}
\]

Here is the licensed order reduction. For any node w strictly below the root and any integer \(1\le Q\le p\), its raw menu contains a price \(D'-r'\) with \(D'\) a dyadic and
\[
                           4Q\le r'\le6vQ .                    \tag{3}
\]
Indeed the unchosen side of the **root** contains a full subtree with at least \(2^{h-1}\) ordinary leaves, each contributing a distinct interior vertex off w. Ordinary leaves in this statement are leaves of the depth-h binary tree, not necessarily childless in the original derivation. Interiors of different leaves are private. Thus w together with \(4p+1\) donor copies still has order at most that of the original root, by (2). If the donor minimum is b, join w and \(\lceil4Q/(1+b)\rceil\) copies by unit interfaces in a cyclic ring. This is a simple full graph below N even with just one copy since the poles in each piece are distinct. Every forced dyadic uses all copies and w. Its excess over the price on w lies between \(4Q+1\) and \(1+v\lceil4Q/(1+b)\rceil\), proving (3). Only one ring is compared at a time. When \(|w|\) and the available order limit are known separately it suffices instead to check the order of each ring directly.

## 3. Sampling is unnecessary

All node minima in the first \(\lfloor h/2\rfloor\) layers are at least \(h/2\) since every option descends with at least one unit at each step. In particular the [plain tree bound](plain_palette.md#1-pure-binary-splits) allows no full plain subtree of depth a within these layers. At every point with room for a more steps in these layers, choose a path of a steps containing a movement with a sibling or nonsingleton turn. This is possible by taking a closest nonplain split, then its variable move, and continuing arbitrarily.

An edge e to child Y is forced at a dyadic \(D'\) if \([D'-P_e,D']\) is in the actual raw menu of Y. At most one of the two edges at a split can be forced there. Otherwise one could apportion the fixed closing cost between the two downward price adjustments and close a cycle of price \(2D'\).

Now append \(1+\lfloor\log p\rfloor\) more steps. In turn for each possible dyadic through p use a step not forced at it, and use any choices on remaining steps. Larger dyadics cannot force a step here. This gives one group of g steps having a unit change and no single power forcing all its steps. Repeat successively to obtain \(2^d\) groups on a single descending path. These are the sites in the [two log averages](plain_subtree.md#3-two-log-averages-on-dyadic-intervals). There is no exceptional edge to discard since every path in the present tree has total movement maximum at most p.

## 4. Quantitative regularity check

For a dyadic interval I of sites let \(Q(I)\) be the sum of their movement maxima and \(W(I)\) the greatest width of a consecutive interval in the ordinary sum of their movement menus. Then
\[
                  |I|\le W(I)\le Q(I),\qquad Q(\mathrm{all})\le p .
\]
For either \(Z=W,Q\) the normalized logarithm is \(\log(Z(I)/|I|)\). As in the cited argument, let \(z,u_1,u_2\) be the normalized values **before** taking logarithms on a parent and its two children. Let \(\delta=\log(z/\sqrt{u_1u_2})\ge0\) and \(b=|\log(u_1/u_2)|/2\). Then \(\cosh(b\ln2)\le 2^\delta\), so \(b\le3\sqrt\delta\) for \(0\le\delta\le1\) and \(b\le2\delta\) above one. The average absolute logarithmic change is at most \(3\sqrt\delta+3\delta\). Since the mean signed changes along the chain of intervals above a uniform site telescope to at most \(\log G\), Cauchy–Schwarz gives A as an upper bound on the expected sum of absolute changes.

Choose uniformly a level \(k_0\le k\le k_1\), with intervals of \(2^k\) sites, and independently a uniform site. Write C for its interval on that level, \(F_j\) for its ancestor j levels up. At some such level at least nine tenths of the intervals C have all three following properties.

* \(Q(C)\le100G|C|\).
* For all ancestors, \(2^{(1-\eta)j}W(C)\le W(F_j)\le 2^{(1+\eta)j}W(C)\).
* For each of W,Q all normalized values on dyadic subintervals of \(F_l\) of levels \(k-s,\ldots,k+l\) are within factors \(1\pm\xi\) of the normalized value at C.

The first failure has probability at most \(1/100\). The second costs at most \(A/(\eta r)\) by the forward maximal-interval count of the cited proof, on absolute changes of the W logarithms. Indeed at each earliest offending start take a witnessing interval, pay for its starts by its sum divided by \(\eta\), and continue after that interval. For the third failure, some dyadic subinterval in the specified range must differ from \(F_l\) in normalized logarithm by at least \(\xi/4\), since otherwise any two would differ by less than \(\xi/2\). A uniform site in that ancestor detects this on its chain with probability at least \(2^{-l-s}\). For each of the two functions the expected variation in this window averaged over k is at most \((l+s)A/r\). Markov's inequality gives a total probability for the third failure of at most \(2^{l+s+3}(l+s)A/(\xi r)\). Condition (2) suffices.

## 5. The contradiction

We give the last details of the [large-site](plain_subtree.md#4-a-large-site-before-the-final-interval) and [absorption](plain_subtree.md#5-paying-the-site-from-independent-intervals) steps to check the finite cutoffs.

For a regular C use its last \(1/m\) part I. Take an actual interval of width \(S=W(I)\ge W(C)/(2m)\), midpoint c. We have \(Q(I)\le2Q(C)/m\). At the node just after I use (3) with \(Q=Q(I)\). The target \(r'-c\) lies between zero and \(Q(C)-Q(I)\) by \(m\ge 100(6v+1)\). If all preceding sites J of C have \(Q(J)\le S/4\), sum the maxima from just before I backwards up to the first such site crossing that target. For every movement e there, the sum x of maxima strictly after e up to I satisfies \(|x-(r'-c)|\le S/4\). Thus the child of e offers
\[
                       D'-r'+x+[c-S/2,c+S/2],
\]
containing \([D'-P_e,D']\) since \(P_e\le S/4\). This would force the entire site at the same power, impossible.

Consequently choose one J in each regular C with \(Q(J)>W(C)/(8m)\). Since \(W(C)\ge 2^{k_0}\ge32mg\) and \(Q(J)\le2g+2\sum_{e\in J}V_e\), its variable total \(V(J)=\sum_{e\in J}V_e\) satisfies
\[
                       \beta W(C)\le V(J)\le 100G W(C).
\]
It cannot be at most \(2^{20}W(C)\). Indeed reserve a widest interval on every subinterval of \(F_l\) at level \(k-s\) except that containing J. By regularity these supply at least \((1-\xi)(2^l-2^{-s})W(C)\) in total width, exceeding \(2^{20} W(C)\) and exceeding \(W(F_l)-\beta W(C)/4\). Now add all variable terms on J at full diameter by overlap of translates. They supply at least \(\beta W(C)/2\) more width, a contradiction.

Group by \(j=\lfloor\log(V(J)/W(C))\rfloor\ge20\). In a dyadic block F at level \(k+2j\), which exists by (2), every such J satisfies
\[
                2^{-(1+2\eta)j}W(F)\le V(J)
                     \le 2^{1-(1-2\eta)j}W(F).
\]
If there is one such C in F, reserve the ancestor of that C at \(\lfloor3j/2\rfloor\) levels above it. This has width at least
\[
           2^{(1-\eta)\lfloor3j/2\rfloor-(1+\eta)2j}W(F)
                         >2^{1-(1-2\eta)j}W(F).
\]
It absorbs all such J outside it, hence there are at most \(2^{1+(1+2\eta)j}\) of those by the lower bound and half-diameter gain. At most \(2^{3j/2}\) C intervals are inside it. The total proportion of this class is at most \(2^{-j/2}+2^{1-(1-2\eta)j}\). Summing from 20 gives less than a tenth, contradicting the nine tenths regularity. Every use of addition here concerns independent moves on the actual one descending path.

This proves exclusion under (2). To obtain (1), if \(h\ge p/\log^C(2p)\), then \(q=O_C(\log\log(2p))\) and \(a=2^{O(q^2)}=p^{o(1)}\) by the plain palette bound. Thus \(d=(1-o(1))\log p,\ \log G=o(d),\ A=o(d)\), and (2) holds for sufficiently large p. More generally the proof works for \(\log(p/h)=o(\sqrt{\log p})\). The explicit test makes no assertion of exclusion at a p where its arithmetic inequalities fail.

[Integer controls](check_deterministic_parallel.py) and [receipt](check_deterministic_parallel.txt) check the order, constants and interval steps separately from the graph hypotheses.
