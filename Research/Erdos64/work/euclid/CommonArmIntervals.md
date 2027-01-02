# Many real terminal pairs with the same long interval and a small supporting graph

2 January 2027 UTC. A conditional consequence of the ordinary side of [NarrowForks](NarrowForks.md). This supplies a common interval of length of order **L** in a body whose circumference is of order at most **the square root of L**. The distinction between a path and a passage capable of closing on a specified return is essential.

## 1. Form of the result

Consider the same physical graph X, cut S and cap L off S as in [OrdinaryVolume](OrdinaryVolume.md). Assume for some fixed positive \(\lambda\) that
\[
                         \ln(n/|S|)\ge\lambda\sqrt L,\qquad
                         L\longrightarrow\infty .
\]
Use the inputs of that note, including [NoSharedTree](NoSharedTree.md). For ordinary strict bodies assume the uniform initial and internal gap input, fixed runs at any location, and the unit step at nonplain decisions between two large competitors used in [TwoBranchLength §3](TwoBranchLength.md#3-binary-choices-of-nearly-the-same-price). In particular there is no short-location assumption on the fixed runs beyond what was already used in excluding the marked tree.

There are positive constants c,C depending only on the fixed inputs and \(\lambda\), one literal strict ordinary body U in \(X-S\), and
\[
          k\ge\exp(c\sqrt L)
\]
pairwise vertex-disjoint ordinary bodies \(W_1,\ldots,W_k\) in U with at least \(\exp(c\sqrt L)\) sites each. All their open stars are retained from X. Denote one fixed port of each by \(z_i\). The following hold together.

* Every cycle **inside U** has length at most \(C\sqrt L\).
* There is one subgraph B of U of order at most \(CkL\), intersecting each \(W_i\) just at \(z_i\). There is an integer interval
\[
                         I=[b,\lfloor c L\rfloor],\qquad
                                      b=o(L),                    \tag{1}
\]
such that for every \(i\ne j\), every \(x\in W_i,y\in W_j\), every price in I occurs on a simple x,y path in \(B\cup W_i\cup W_j\). For just the chosen ports all paths are in B. The same I works for all pairs, including all choices of x,y in the indicated bodies. The interval contains dyadics. No dyadic **cycle** is inferred.
* For any set of d deleted sites, after discarding at most d of the bodies, partition the remaining indices into at most \(2d+1\) classes. For indices in the **same** class all the preceding prices for all x,y survive the deletion with the same support restriction. In particular for \(d=o(k)\) a class has size at least \((k-d)/(2d+1)\). The interval and graph B were chosen before the lost sites.
* For each pair one can keep all these paths in a common graph on \(O(L)\) sites, once x,y are fixed. There is even a family of at least \(\lfloor k/2\rfloor\) disjoint pairs with pairwise disjoint choices of such supporting graphs for all their prices.

We first prove the construction on a single ordinary tree. The conclusion there only needs that tree and the ordinary inputs. For comparison, [Mabel common_price](https://github.com/EvanDashRust/Conjecture-Killers/blob/7fd558f43d72f21da58a0e10d217c204a26c6b26/Research/Erdos64/work/mabel_ii/expansion/common_price.md) treats a different regime, prescribing the entire list on a large rigid skeleton under a polynomial-circumference hypothesis. Here the list is selected in an ordinary rooted derivation and can have exponential size in \(\sqrt L\).

## 2. Choose a single large tree with both moves plain at every branching

By OrdinaryVolume take a full ordinary body of order at least \((n/|S|)^{1-o(1)}\). As in TwoBranchLength §2 its largest immediate raw child has log order at least \((\lambda-o(1))\sqrt L\) and misses S entirely. All its descendants retain every X incidence except possibly at their own poles. This follows inductively from the two-contact openings and block chains. Work just in this child.

The ordinary encoding of [NarrowForks §4](NarrowForks.md#4-concentrating-the-branching-scale) gives a complete binary subdivision of depth at least \(\delta q\) in a fixed band \([q,1.05q]\) with \(q\asymp_\lambda\sqrt L\) and \(\delta>0\) fixed. Indeed the total index cost for half drops is now \(o(\sqrt L)\) by OrdinaryVolume (4) summed geometrically. The outer band costs can be made smaller than half the log order. At least one of constantly many middle bands then has a tree of exponentially many nodes, hence linear subdivision depth at this scale by the leaf-rank count. The root at its first fork will be U. Disjoint approaches from U's two ports to any one cycle, or the trivial approaches if on it, give circumference at most \(2.1q\).

At each branching occurrence both immediate directions of the subdivision lead to raw children in the band. Call it good when both steps are plain, so both alternatives have a single raw and two true leads. At a branching occurrence which is not good, **discard one direction and keep a nonplain one**. This pruning is deterministic. On each surviving line the total number of discarded decisions is \(o(q)\). Indeed after the first branching point every chosen nonplain step at these decisions gives a unit change, and the first closure and the last menu forbid a linear number of them by TwoBranchLength §3. No assertion on nonplain unary steps is needed. Keep both directions at every good decision. Suppressing the other decisions as unary steps, the result has a full binary subdivision of depth at least \(\delta q/2\) for large q. There may now be long unary segments, but every true fork used below has two plain alternatives.

## 3. The connecting tree and separate terminal bodies

Put \(d=\lfloor\delta q/10\rfloor\). Use the first d levels of the pruned tree to select \(k=2^d\) separate fork occurrences at level d. Fix one entrance pole at the first good fork. Connect it down each selected line as follows. At a good fork go along the entering unit lead of the respective chosen child. On intervening steps use the prefix of any genuine through traversal into the indicated child, stopping at its first pole. The prefix has no other site of that child. Use the same choices down any shared initial segment.

The union is a tree T of maximum degree at most three. At a fork the two leads end in different private raw children. The continuations are disjoint, each in its respective child. A unary step can have length zero but cannot move back into a previously used site by the first-pole rule. Between different forks each descending branch starts with a true unit edge. Thus the entrances \(v_i\) at level d are distinct leaves. Each of the k selected bodies rooted there meets T at just that entrance. The cost on every root-to-leaf path is \(O(q)\), by adding the through price drops paid for these prefixes. In particular each connecting path inside T costs \(O(q)\) and \(|T|=O(kq)\).

In each of the k bodies, fix any further line through d good forks down to the fork at level \(2d\). Let that final occurrence be \(W_i\). Each still contains at least d further full binary levels, with distinct disjoint leaves by the private leads, proving the order bound. The next construction makes a path from \(v_i\) to a single fixed terminal \(z_i\) of \(W_i\) meeting \(W_i\) only there.

## 4. Independent arm intervals in linear space

At each of the d good forks on this further line, go **through the opposite child** between the two current poles, paying its two leads. Use the lead on the arrival side to enter the continuing raw. At every intervening step use a fixed prefix as in §3. This is exactly the ordinary crossing of [ForkVolume §3](ForkVolume.md#3-a-paid-fork-on-a-single-descending-line). The two actual leads keep the earlier pole out of the continuation. Hence every choice of the d opposite transits gives a simple path with the same \(v_i,z_i\), with \(z_i\) determined by the chosen line and prefixes. It meets T only at \(v_i\). The fixed cost is \(O(q)\) since the prefixes telescope and the three leads per fork cost \(3d\).

For the j-th opposite raw let \(A_j\) be its full terminal menu and \(p_j\) its maximum. These are genuine ordinary raws with \(q\le p_j\le1.05q\). The minima are uniformly \(o(q)\). Choose an integer \(w=w(q)\to\infty\) sufficiently slowly that \(w\le\sqrt q\) and every such raw offers a run of \(w+1\) consecutive prices. This is the diagonal use of the fixed-run input at all eligible strict raws of price at least q. It supplies no specified rate. Reserve
\[
                          t=\lceil 2q/w\rceil=o(q)
\]
of the d rivals and keep one witness per price of that run in each reserved rival. Their sum is an interval of width at least \(2q\), with both endpoints of order \(o(q^2)\), whatever the individual run locations. At all other rivals keep just one minimum and one maximum witness. Adding either endpoint price to an interval of width at least \(2q\) extends that interval without a gap, since each individual maximum is through \(1.05q\). Induction thus gives the full interval
\[
                  [l_i,u_i],\quad l_i=o(q^2),\qquad
                       u_i\ge \sum_{j=1}^d p_j-o(q^2)
                                             \ge dq-o(q^2).     \tag{2}
\]
All estimates are uniform in i. We did not assume a unit change in the smaller menu containing just the minimum and maximum.

Take the union \(B_i\) of the required witnesses and the fixed paths on this line. It costs
\[
                   O\big(q+t(w+1)q+(d-t)q\big)=O(q^2)
\]
sites. The product in this estimate counts **stored paths**, not tuples of choices. A sum uses one and only one witness per rival. The graphs \(B_i\) are disjoint, and \(B_i\) meets \(W_i\) just at \(z_i\), including over all stored choices. This follows from the private opposite supports and the fixed entry to the last child.

## 5. Simultaneous placement and damage

Use \(B=T\cup\bigcup_i B_i\). For \(i\ne j\) join the two arm intervals through the unique T path from \(v_i\) to \(v_j\). For a requested \(x\in W_i\), follow from \(z_i\) to x the appropriate prefix of a measured terminal passage containing x. Such a passage exists by 2-connectivity and the two disjoint approaches to the terminals, and costs at most \(1.05q\). Use a trivial prefix at equality. Treat y in \(W_j\) in the same way. The five pieces give a simple path by the intersection statements already proved. The integer interval for this pair begins by \(2\max_i l_i+O(q)=o(q^2)\) and ends above \(dq\) for large q. Hence one common interval (1) works for **every** such choice, by taking an upper bound for the starting costs and decreasing the final positive constant c if needed. This includes \(z_i,z_j\) themselves without using any other sites of the W bodies. For one requested pair the stored supports are the two \(B_i,B_j\), the connecting tree path and the two prefixes, of total order \(O(q^2)\).

On deleting d' sites remove any index for which \(B_i\cup W_i\) was hit. These unions are mutually disjoint, so at most d' are lost. Deleting those same sites from T leaves at most \(2d'+1\) components by its maximum degree three. Group the surviving indices by the component of their entrance. The original T paths within each group are intact. This proves the damage conclusion, using d' to distinguish the number of losses from the earlier depth. For the final disjoint-pair assertion pair siblings at the last level of T's binary subdivision. Their connecting paths are vertex-disjoint across pairs, and the two arm graphs per pair and the final prefixes have the required disjointness.

## 6. Consequences for the obstruction

In the physical application \(\exp(c\sqrt L)\ge(n/s)^{c'}\) for some fixed \(c'>0\) by RelativeSquareLog. In particular the original bounded-loss minimum near this scale would have polynomially many different terminals with an actual common interval. Every path of length above \(2.1q\) here fails to lie on **any** cycle in U. Moreover for any fixed pair x,y of §5 there cannot be an x,y path of cost at most \(cL/4\) openly disjoint from its whole displayed support and using no common edge. Closing it with the interval would give a cycle interval reaching twice its start in X. This last test uses physical disjointness from a set of order \(O(L)\), not merely the distinctness of the endpoints.

This provides length diversity at an exponentially large collection of actual pairs with one simultaneous location. It is not a proof of the compatible-product upper bound. In particular a short return available on the same branch may intersect every long realization. The two-vertex separators are exactly where the distinction remains relevant.
