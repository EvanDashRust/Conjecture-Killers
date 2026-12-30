# Width descent on independent through choices without an apex

30 December 2026 UTC. Written proof under the cited inputs. Throughout, an ordinary body has its two true bivalent ports and all other degrees at least three. It is finite, simple, 2-connected, dyadic-free and of order strictly below the [one-defect minimum](terminal_comparison.md) N. For a nonempty positive menu A write
\[
  p(A)=\max A,\quad d(A)=\min A,\quad
  w(A)=\max_{[l,u]\subseteq A}(u-l),\qquad
  E(A)=\max_{[l,u]\subseteq A}(u-2l).
\]
All intervals are consecutive. The width w can be large even when E is negative. In particular a failed signed test does not, by definition, give small w.

A chain is a nonempty list of actual ordinary bodies in series with each join one edge or an identification and up to two exterior unit leads. A direct edge is also permitted. For a chain with r bodies and u units,
\[
          A=u+\sum_{i=1}^r L_i,\qquad u\le r+1,
\]
where \(L_i\) is the whole through menu of the indicated block. All choices are available together in a simple through passage. This includes ordinary bodies as one-term chains. The [physical decomposition](general_pole_geometry.md#physical-bodies-and-decomposition) gives these chains for genuine slots of ordinary bodies excluding their marker, and for private connected terminal arms below N with full interiors. If the chain has just a direct edge its width is zero.

## 1. The conclusion

Fix \(0<\alpha\le1/8\). At an ordinary body X with true maximum b consider the two conditions

1. \(|L(X)|-1\ge\alpha b\).
2. One real terminal route contains two independently traversable chains of maxima at least \(\alpha b\) each. More precisely it uses a fixed remainder, with any one full through option in each chain. The chains are physical subgraphs of X with disjoint interiors, meeting at most at a consecutive joint. All other route material misses their interiors and the choices lift to simple paths for every pair. No further simultaneous use is needed.

In condition 2 there is **no bound on the price of the remainder**. The two menus need not be on the maximizing route. They may be on two different slots, on two portions of the same serial slot, or in two intersecting-at-one-end arms traversed consecutively. Two alternatives of one parallel decision do not qualify merely by being available separately.

**Theorem.** Let A be a chain with \(P=p(A)\to\infty,\ w(A)=o(P)\). In a bounded number \(h=h(\alpha)\) of applications of condition 2, with serial restriction to one block in between, there is an actual retained chain of maximum \(a\ge c_\alpha P\) with one of the following outputs.

* It has an ordinary block B with \(p_B\ge c_\alpha P\) failing condition 1 or condition 2.
* It has a family of actual ordinary blocks B failing condition 1, with
\[
             \sum_B p_B\ge a/2,\qquad p_B\ge c_\alpha P/\log_2(2P).
                                                               \tag{1}
\]
The family has disjoint interiors. A vertex-disjoint subfamily has summed maxima at least \(a/4\), by alternating the serial positions. In a chain with all joins unit the original family is vertex-disjoint.

For either output \(w(B)+d(B)=o(p_B)\) uniformly in the retained family. In fact the last chain before the output has \(d=o(a),\ w=o(a)\) and
\[
             \sum_{\text{all its blocks }Y}
                  \big(d(Y)+w(Y)\big)=o(a).
                                                               \tag{2}
\]
The coefficient \(c_\alpha>0\) can be decreased in each assertion. If A itself is a single ordinary body satisfying both conditions, the output blocks are strictly smaller. In general an ordinary input already failing one condition may itself be the output. The quantitative test in §3 gives a formulation avoiding any initial use of small relative errors.

In the usual derivation, failure of condition 2 implies that at the body's own opening at most two distinct slots have maximum at least \(\alpha b\). In the rigid case two such slots must make a three-edge cut with the marker, and in the parallel case they are opposite alternatives. Indeed any two used on a common through route satisfy condition 2, and the [incompatibility criterion](binary_minimum_frontier.md#2-a-partially-expanded-physical-circuit) allows at most one incompatible slot for any given slot. A pair of compatible large terms in a single slot is excluded too. This assertion concerns the large slots of this opening, not an apex, a circumference estimate or the total number of smaller slots.

## 2. Two additive inputs

Every ordinary menu here has a [unit step](unit_passage.md). The [explicit sum estimate](route_trim.md#an-explicit-interval-loss) places an interval in any sum of genuine independent raw menus with individual maxima at most D, at total endpoint loss at most
\[
            H(D)=2^{38}D\ell(D),\qquad \ell(D)=1+\lceil\log_2(D+1)\rceil .
\]
Use only this part of that note, which needs no raw interval predicate. The [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition) gives \(p_Y-2d_Y\ge1\), so \(\operatorname{diam}L(Y)\ge p_Y/2\). The charged margin has earlier written and computer-assisted inputs.

We also use [Lev's interval corollary](https://arxiv.org/pdf/0806.4580#page=4) in the following elementary parameter range. Put \(k=\lceil32/\alpha\rceil\). For \(D\ge16/\alpha\) integral, take k menus in \([0,2D]\), each with difference gcd one and cardinality at least \(\alpha D\). Their ordinary sum has an interval of width at least \(2D\). Indeed \(n=\lfloor\alpha D\rfloor\) has \(n-2>\alpha D/2\), \(k>2\lceil(2D-1)/(n-2)\rceil\), and \(k(n-1)>2D+1\). A sum of menus with unit steps still has such a step, and its cardinality minus one dominates the sum of their cardinalities minus one.

## 3. The finite test on a width bound

Take
\[
        \beta=2^{-16}\alpha,\qquad \theta=\alpha\beta .
\]
Choose h positive such that
\[
      2^h> k\left(2+\left\lceil\log_2\frac1{\beta\theta^h}\right\rceil\right)
              ,\qquad \sigma=\beta\theta^h.
                                                               \tag{3}
\]
This is possible because the right side is linear in h. At fixed \(\alpha\) there is no dependence on a graph order or a power threshold. For a quantitative instance it suffices that
\[
       \sigma P \ge 64/\alpha,\quad
       \theta^hP/(2^{46}\ell(P))\ge 2,\quad
       w(A)<\sigma P/4 .
                                                               \tag{4}
\]

At a current chain with maximum a put \(D=\lceil\beta a\rceil\). In the procedure all these chains have \(a\ge\theta^hP\). Every current chain can be independently inserted on one genuine through route of A, fixing all unused options on that route. Consequently its width is at most \(w(A)\). If some ordinary term has maximum at least \(\beta a\), keep one such term X as a potential branching point. A failure of either condition there is the first output. Otherwise apply condition 2, keeping the two new chains for the next level. Their maxima are at least \(\theta a\). In the serial selection, the other blocks are held at any fixed prices with all true units paid. Each operation gives an ordinary translated sum on the same through path. No graphical meaning is given to adding the two alternatives at a parallel node.

If no term has that maximum, we stop with the following stronger numerical form of (1). For the very small terms \(p_Y\le D_0=\lfloor2^{-46}a/\ell(a)\rfloor\), the first input of §2, with the remainder fixed, gives
\[
                   \sum_{\mathrm{very\ small}} p_Y
                      \le 2w(A)+2H(D_0)
                      \le 2w(A)+a/128 .                         \tag{5}
\]
Now the terms satisfying condition 1 have total maximum less than \(a/8\). Otherwise group them greedily, ending each group at the first summed maximum at least D. Every complete group has summed maximum less than \(2D\) and size of its menu at least \(\alpha D\). There are at least k complete groups since \(D\le2\beta a\) and \(2kD+D<a/8\). Their sum gives width at least \(2D\) by §2, impossible by (4) and \(D\ge\sigma P\).

Write r for the number of terms. By their unit steps \(r\le w(A)\), so the units satisfy \(u\le w(A)+1\). The remaining terms exceeding \(D_0\) and failing condition 1 therefore have total maximum at least
\[
                           a-a/8-a/128-3w(A)-1>3a/4 .
                                                               \tag{6}
\]
The inequalities also prevent stopping on a single direct edge.

If no stop occurs up to depth h inclusive, at depth h keep the \(2^h\) selected ordinary terms before any further expansion there. Apply only condition 1 there. Each maximum lies between \(\sigma P\) and P. By (3) at least k of them lie in one dyadic class \([D,2D)\) with \(D>\sigma P/2\). All prices of each term occur jointly in the through route, so §2 supplies width at least \(2D\), contradicting (4). In particular the upper or lower cost of the earlier routing cannot interfere with this argument. The interval location was not prescribed. No estimates on structural constants in the earlier detour or signed count theorems are supplied by (4).

## 4. Price and width at the outputs

Under the asymptotic hypothesis all inequalities (4) hold eventually. In every visited chain, \(\sum w(Y)\le w(A)\). The [true detour theorem](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals) gives \(d_Y=o(p_Y)\) on individual large ordinary bodies, uniformly at large maxima. For a fixed cutoff U the terms below U have summed minima at most \(Ur=o(P)\). Letting the cutoff tend to infinity proves (2), including all lead costs in \(d\).

For a singleton output its proportional size proves the asserted little-oh. At a serial stop, with \(S=\sum_Y (d(Y)+w(Y))\), discard terms of ratio \((d(B)+w(B))/p_B>\sqrt{S/a}\). They have total price at most \(\sqrt{aS}=o(a)\). Apply (6) to obtain (1). The bound \(p_B>D_0\) proves the individual scale, since \(a\ge\theta^hP\) and \(\ell(a)=O(\log_2(2P))\).

Every surviving block with a raw interval \([l,2l+1]\) must have \(l\le w(B)=o(p_B)\). Even the sum of the largest such l over all blocks in the output chain is \(o(a)\). This is not an exclusion of (V). If condition 2 was restricted throughout to actual chains having two unit leads and lacking every interval \([a',2a'-1]\), the proof is unchanged with that restricted condition 2. When the input also has this property, the final chain does too. Some ordinary block there genuinely fails (V), since r intervals of excess at least one pay all \(r+1\) unit costs with loss at most one. Its own price might be smaller than (1). The [fan consequence](hereditary_fans.md) uses this restricted version.

[Finite controls](check_hereditary_width.py) and [receipt](check_hereditary_width.txt) check the dyadic class and packet thresholds, two-arm width inequality, sparse marked-string access positions and power images. The displayed test prices belong only to the numerical width calculation. They are not thresholds for the asymptotic fan argument.
