# A polynomial-depth plain subtree in the minimum-price obstruction

29 December 2026 UTC. Written reduction using the [binary minimum frontier](binary_minimum_frontier.md) and its dependencies, including earlier computer-assisted estimates. The new tree argument needs neither a V test nor a gap estimate on the individual moves. All prices below are actual integer prices, and each test at a split uses two separate children.

## 1. Result

In an [ordinary derivation](general_pole_geometry.md#physical-bodies-and-decomposition) below the one-defect minimum N, let \(B\ge3\) be the maximum of three and all sums of actual slot minima on simple logical circuits in every opening, including parallel pairs. Write \(M\ge3\) for a bound on all opened logical circumferences and \(L=\lceil\log_2(2B)\rceil\).

**Theorem.** If \(M L^4=o(B)\) along a sequence, then there are full plain binary subtrees of depth at least \(B^\epsilon\), for an absolute \(\epsilon>0\), at proper raw occurrences. Each split has **exactly two parallel alternatives, each one ordinary child with two unit leads**. Every occurrence down to and including the bottom of the chosen subtree can be required to have true terminal minimum \(\Omega(B/L^2)\). No unary steps, intervening series, or terminal choices are suppressed in this conclusion. Equivalently there are fixed positive constants c and \(\epsilon\) giving the assertion for all sufficiently large B with \(ML^4\le cB\).

The numerical [plain palette](plain_palette.md) obstruction is therefore a necessary test even for unrestricted derivations with arbitrary move costs and mixed splittings. The [grafting control](graft_control.md) concerns integer menus and does not supply physical trees of this type.

### The input tree

Use the full binary tree to depth \(h=\lfloor c_0 B/L^2\rfloor\) of [the frontier theorem](binary_minimum_frontier.md), choosing a sufficiently small fixed \(c_0\). At each edge e from a node to its child write \(U_e\) for the set of prices added by a through move to that child, \(P_e=\max U_e\ge1\), and \(A_e\) for the child's raw menu. Each \(A_e+U_e\) is contained in the parent's raw menu. Along a descent the U menus add independently, using the actual nested substitutions. At a node with two child edges e,f there is a fixed integer \(c_v\) with
\[
        0\le c_v\le P_e+P_f,\qquad
        (A_e+A_f+c_v)\cap\{4,8,16,\ldots\}=\varnothing .         \tag{1}
\]
This closing cost uses both branches and the turns between them on the shores. It need not use the two moves on the respective edges.

Each \(U_e\) consists of actual unit costs and independent variable terms, the latter being ordinary sibling passages and nonsingleton shore turns. Write \(V_e\) for the sum of the maxima of its variable terms. Then
\[
                 V_e\le P_e\le 2+2V_e .                         \tag{2}
\]
There are at most two more paid units than ordinary siblings. Each variable term with maximum p has diameter at least \(p/2\) and a consecutive pair. These assertions use the actual ordinary and one-spare results. At a nonplain split at least one outgoing move contains such a term. At a plain split both moves have cost two.

By [the descent estimate](binary_minimum_frontier.md#6-the-costs-along-an-arbitrary-selected-descent), on any one root-to-bottom path all but \(O(L^2)\) exceptional edges have summed \(P_e=O(B)\). Indeed outside the exceptional moves the variable terms of bounded size total \(O(B)\) and the others total \(O(h)\), so (2) applies. Also all raw maxima on this tree are \(O(B^{13})\) by [polynomial pricing](polynomial_minimum_prices.md). The arguments here use only these bounds and (1),(2), the variable-term conditions and the following donor test.

For a node w with raw menu \(A_w\) and **any** positive integer Q there is a power D and a price \(D-r\in A_w\) with
\[
                             4Q\le r\le C_1 Q .                 \tag{3}
\]
Indeed choose one fixed ordinary donor of bounded order v and minimum a, and use \(m=\lceil4Q/(a+1)\rceil\) copies together with w in a ring with one unit at each join. The [ring comparison](donor_trim.md#a-bound-for-every-subfamily) gives a dyadic using all the terms, with \(1+m(a+1)\le r\le1+mv\). Take \(C_1=6v\). The order license here is the growing sequence below N, which implies \(N=\infty\) since \(B\to\infty\). We use separate finite graphs, never one comparison with infinitely many copies. If N is finite, B is bounded and no such sequence is at issue.

## 2. Sampling one descent

A child edge e is **forced at D** if
\[
                           [D-P_e,D]\subseteq A_e               \tag{4}
\]
as integer prices. At most one child edge at a split can be forced at any one power \(D\ge4\). Otherwise two downward adjustments of sizes at most \(P_e,P_f\), respectively, can sum to \(c_v\), making \(2D\) in (1).

Fix a small positive constant \(\alpha\) to be specified, with \(\alpha<1/100\), and put
\[
                     a=\lfloor h^\alpha\rfloor,\qquad
                     g=\lceil 100a L\rceil .
\]
Suppose there is no full plain subtree of depth a rooted in the first half of the tree. At each node in that half choose a preferred edge. At a nonplain node prefer an edge with a variable term. Otherwise prefer an edge towards a nearest nonplain split, fewer than a levels away. Thus a successive run of a preferred choices, remaining in the first half, necessarily uses a variable term.

At each step of a descent in the first half choose the preferred edge with probability \(1-1/(2a)\) and the other with probability \(1/(2a)\), independently given the current node. Divide the descent into complete blocks of g consecutive steps, ignoring the last incomplete block. There is a path on which both of the following hold for **every** complete block:

1. Some step of the block has a variable term.
2. No power D forces all g selected edges of the block.

Indeed conditional on any earlier steps, the probability of following a preferred choices in succession is at least \(1/2\). Disjoint trials of length a give failure probability at most \(2^{-\lfloor g/a\rfloor}\) per block for the first test. At a fixed power the probability of taking g forced edges is at most \((1-1/(2a))^g\), by uniqueness. Only \(O(L)\) powers are possible by the raw maximum bound. A union bound over the blocks suffices.

Delete every block containing an exceptional edge of this particular path. There are at most \(O(L^2)\) such blocks. Keep \(2^d\) consecutive surviving blocks from a single run, with
\[
                  2^d\gtrsim h/(gL^2),\qquad d\asymp\log h .
\]
This is possible by cutting at the discarded blocks and rounding the longest run down to a power of two. In the remainder of the proof a **site** is one whole block of g steps. Every test will be on the chosen path or on the two children of a split, as in (1).

## 3. Two log averages on dyadic intervals

For an interval I of sites let \(Q(I)\) be the sum of all its \(P_e\), and let \(W(I)\) be the length of a longest consecutive integer interval in the sum of the \(U_e\) over I. Length here means upper endpoint minus lower endpoint. Thus \(Q\) is additive and \(W\) superadditive on adjacent intervals by independent choices. Every site supplies a unit change, so
\[
              |I|\le W(I)\le Q(I),\qquad
              Q(\mathrm{all})/2^d\le G=C_2 g L^4 .             \tag{5}
\]
Indeed \(Q(\mathrm{all})=O(B)\) and \(B=O(hL^2)\).

For either \(Z=W\) or \(Z=Q\), and a uniformly random site x, let \(I_k(x)\) denote the aligned dyadic interval of \(2^k\) sites containing x. Define \(f_k(x)=\log_2(Z(I_k(x))/2^k)\). Then
\[
       \sum_{k<d}\mathbb E |f_{k+1}-f_k|
                         =O\left(\sqrt{d\log(2G)}+\log(2G)\right).        \tag{6}
\]
For a parent with normalized value z and its two children's normalized values u,v we have \(z\ge(u+v)/2\). Write \(\delta=\log_2(z/\sqrt{uv})\ge0\) and \(b=|\log_2(u/v)|/2\). Then \(\cosh(b\log_e 2)\le2^\delta\), so \(b=O(\sqrt\delta+\delta)\), for instance by the quadratic lower bound for cosh and then its exponential bound. The average absolute log change here is at most \(b+\delta\). The mean signed changes telescope to at most \(\log_2 G\) since \(f_0\ge0\). Summing the absolute estimate by Cauchy–Schwarz proves (6).

We give the exact regularity consequence used below. Fix integers \(l,s\ge1\), \(0<\xi<1/10\), and \(\eta=1/100\), all independent of \(\alpha\). By taking \(\alpha\) sufficiently small, at some \(d/4\le k\le d/2\) at least nine tenths of the intervals C of \(2^k\) sites have these properties:

* \(Q(C)\le 100G\,|C|\).
* For every j such that the ancestor \(F_j\) of C at j levels higher exists,
\[
                2^{(1-\eta)j}W(C)\le W(F_j)\le2^{(1+\eta)j}W(C).       \tag{7}
\]
* Inside \(F_l\), every dyadic subinterval at levels from \(k-s\) to \(k+l\), inclusive, has its two normalized values \(W(I)/|I|,Q(I)/|I|\) within respective factors \(1\pm\xi\) of those of C.

Call these intervals regular. The first item costs at most one hundredth of any level by (5). For the second, fix x and write \(a_i=|f_{i+1}(x)-f_i(x)|\) for the W sequence. At most \(\sum a_i/\eta\) starting indices k have a forward average of these increments exceeding \(\eta\) on any interval. To see this, take the first offending start with a witnessing interval, ignore starts covered by it and continue after that interval. These disjoint witnesses pay for all omitted starts. Thus (6) estimates the mean number of failures of (7) over k.

For the last item take a uniform k in the indicated middle range. For either sequence the expected sum of the absolute log increments on the fixed window from \(k-s\) to \(k+l\) is
\[
                  O_{l,s}\left(\sqrt{\log(2G)/d}+\log(2G)/d\right).
\]
If any subinterval of the ancestor has a bad ratio to C, some subinterval, possibly C itself, must have absolute log difference from the ancestor larger than a fixed positive threshold depending on \(\xi\). A uniform site in this ancestor detects such an interval with probability at least \(2^{-(s+l)}\) if the ancestor contains any. Hence Markov's inequality and (6) give the claimed proportion jointly. Indeed \(\limsup\log_2(2G)/d\le\alpha/(1-\alpha)\), so both error proportions after the first item can be made arbitrarily small. This also explains the order of choosing the constants.

## 4. A large site before the final interval

Fix a power of two \(m\ge 100(C_1+1)\), and eventually take \(s\ge\log_2 m\). In a regular interval C let I be its last \(1/m\) fraction. Then
\[
          S=W(I)\ge W(C)/(2m),\qquad Q(I)\le2Q(C)/m .
\]
Take an interval of width S in the sum of the moves on I, of midpoint b. Write w for the node reached after the last step of I. By (3) at \(Q=Q(I)\), choose its terminal price \(D-r\). The value \(r-b\) belongs to the interval from zero to \(Q(C)-Q(I)\), since \(0\le b\le Q(I)\), \(r\ge4Q(I)\) and \(r\le C_1 Q(I)\).

Suppose every site J preceding I inside C has \(Q(J)\le S/4\). In that prefix take the move maxima and sum them backwards until the first site J at which the sum crosses \(r-b\), allowing equality. For each selected edge e of J, write x for the sum of move maxima strictly after e in this prefix. Then \(|x-(r-b)|\le S/4\). The raw menu at the child of e contains all integers in
\[
                         D-r+x+[b-S/2,b+S/2] .
\]
Indeed follow the indicated maxima **after** the edge, use the whole interval in I and the chosen price at w. The endpoints are integers even for half-integral b. Since \(P_e\le S/4\), the interval contains \([D-P_e,D]\). Thus the entire site of g steps was forced at D, contrary to Section 2.

So there is a site J inside C with \(Q(J)>W(C)/(8m)\). Write \(V(J)=\sum_{e\in J}V_e\). By (2),
\[
                  \beta W(C)\le V(J)\le100G W(C),\qquad
                              \beta=1/(32m).                   \tag{8}
\]
Indeed \(Q(J)\le2g+2V(J)\), and \(W(C)\ge2^k\gg g\) by (5) and the choice \(k\ge d/4\), with \(\alpha<1/100\). Choose one such J for each regular C.

## 5. Paying the site from independent intervals

If several disjoint intervals supply a total consecutive width H, then **any** collection of variable terms outside them, each of maximum at most H, can be added at full diameter. Indeed one translates by the choices in a term in increasing order. A gap is at most its maximum, so the consecutive intervals overlap or abut. Repeat with every other such term. The total width gained is at least half their summed maxima. All other movements or parts of movements can be held fixed. This is within a single lifted traversal. In particular the width obtained in an interval cannot exceed its designated W.

### Bounded ratio

Take \(j_0=20,\ R_0=2^{j_0}\). We show that a regular C cannot have \(V(J)\le R_0 W(C)\). Choose \(l=j_0+3\), take \(s\ge\log_2 m\) sufficiently large that \(2^{-s}\le\beta/100\), and take \(\xi>0\) so small that \(2^{l+1}\xi\le\beta/100\). These constants are the fixed parameters in Section 3.

Partition \(F_l\) into intervals of \(2^{k-s}\) sites. Reserve a maximum-width interval in every part except the one containing J. Their total width is at least
\[
                 (1-\xi)(2^l-2^{-s})W(C).
\]
By regularity this is greater than \(W(F_l)-\beta W(C)/4\), and also greater than \(R_0 W(C)\). Every variable term of J is therefore absorbed. By (8) the width gained is at least \(\beta W(C)/2\), contradicting the definition of \(W(F_l)\).

### Large ratios

Group the remaining regular intervals C according to
\[
                    2^j\le V(J)/W(C)<2^{j+1},\qquad j\ge j_0 .
\]
By (8), \(j\le\log_2(100G)\), so \(2j\le d-k\) for small enough \(\alpha\) and large h. For a fixed j work separately in each dyadic interval F consisting of \(2^{2j}\) consecutive level-k intervals, i.e. each level-\((k+2j)\) interval. For every regular C of the group in F, (7) gives
\[
            2^{-(1+2\eta)j}W(F)\le V(J)
                       \le2^{1-(1-2\eta)j}W(F).               \tag{9}
\]

If the group occurs in F, take one of its C's and use as reserve its ancestor E at \(\lfloor3j/2\rfloor\) levels above C. By (7) we have
\[
          W(E)\ge
             2^{(1-\eta)\lfloor3j/2\rfloor-(1+\eta)2j}W(F)
                   >2^{1-(1-2\eta)j}W(F),
\]
using \(j\ge20\). Consequently one interval in E can absorb all the named J variable terms of the group **outside E**. The J's in question are in different C's and so use distinct steps. By (9) and the half-diameter gain their number is at most \(2^{1+(1+2\eta)j}\). Inside E there are at most \(2^{3j/2}\) possible C's in total.

The proportion in this group over the whole level k is therefore at most
\[
                              2^{-j/2}+2^{1-(1-2\eta)j}.
\]
Summing over \(j\ge20\) gives less than one tenth. Together with the bounded-ratio exclusion this contradicts the nine tenths regularity. It follows that the desired full plain subtree occurs within the first half of the binary tree. Every node through depth a of that subtree still has at least \(h/2-a-1\) complete split levels below it, hence minimum at least that large. Since \(a=\lfloor h^\alpha\rfloor\) and \(h=\Theta(B/L^2)\), decreasing \(\alpha\) by a fixed factor gives the asserted exponent \(\epsilon>0\).

## 6. Scope of the conclusion

All bounds were proved by denying a uniform assertion along growing B. Taking \(ML^4\le cB\) with a sufficiently small fixed constant c gives the same estimates in the binary frontier and on the exceptional positions. The comparison with fresh donor rings is licensed along the denial sequence, as in Section 1. No numerical threshold at finite N is inferred.

In particular this identifies exact binary **parallel** splitting as a necessary obstruction to \(B=O(M\log^4(2B))\). It does not establish the exclusion of a full plain tree with such large minima. Raising the price at a pole by a numerical witness from an unselected branch is not a permitted addition to a path.

[Finite controls](check_plain_subtree.py) test the crossing rule, forced sibling prices, independent intervals, log arithmetic and the geometric tail. The [receipt](check_plain_subtree.txt) is an arithmetic check only.
