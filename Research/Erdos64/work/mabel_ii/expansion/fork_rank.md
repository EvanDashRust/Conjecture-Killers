# A polynomial volume test from large links and the depth of real incompatible choices

2 January 2027 UTC. A large rigid opening can have many slots. A derivation can also have large volume from many levels even when each opening passes its own volume test. Here we give **one inequality** separating these mechanisms. The depth parameter needs a binary tree of actual incompatible choices. A single long ray with many unproductive side branches does not suffice. Both the inequality and the reduction to a large physical minimum avoid any degree bound.

## 1. Two quantities on a finite derivation

Take a [genuine ordinary derivation](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) in a body of order below N. Use the actual lengths counting edges, with zero cost at an identification. For a raw node v let p be its maximum through price, T its completed logical skeleton and e its incoming marker. Use \(p_f\) for the maximum through price of each **whole** nonmarker slot f. Every slot is on some terminal route. Each immediate raw child i belongs to one slot f, and has its own maximum \(p_i\). Thus
\[
             \sum_{i\text{ in }f}p_i\le p_f\le p,\qquad p_i<p.
\]
The first inequality uses simultaneous choices on one through traversal. For the strict decrease in a rigid opening a route through f needs another real edge, and in a parallel opening the two actual leads cost two. The marker is never assigned physical length. Use P for the top raw maximum.

The first quantity is the least real \(B\ge1\) such that at every node and every integer \(1\le t\le p\)
\[
             k_v(t):=\#\{f:p_f\ge t\}\ \le\ (2p/t)^B .            \tag{1}
\]
At a parallel node there are just two slots. A large B means that even relative to the price ratio, some threshold retains very many actual slots. It is not a degree bound.

For the second quantity fix \(0<\eta<1\). At each node choose a child h of largest individual maximum, breaking ties once. If there is no child or \(p_h\le p/2\), this node cannot split in the following test. Otherwise let f contain h. In a rigid opening at most one other slot g is incompatible with f on a route through e. Such an incompatibility is precisely a cut of three edges \(e,f,g\), including the incident case because the ends of e have degree three. This is the [three-edge test](../path_packing.md#the-prescribed-edge-fact) and symmetric difference. In parallel take g to be the other alternative. If g does not exist there is no split. Put
\[
                   J=\{ i\text{ in }g:p_i\ge p^{1-\eta}\}.
\]
A split is allowed precisely when J is nonempty and the preceding requirements hold. Its two classes are **the single child h** and **the actual raw children in J**. No other child is included on either side.

Let r be the largest height in edges of a subdivision of a perfect rooted binary tree in this derivation, with the two downward branches at **each** branching node starting by the two different specified classes. The root of the subdivision can be anywhere. Unbranched steps are unrestricted and a single node gives height zero. Equivalently for each node take the largest rank of a child or zero, also allowing the value
\[
                   1+\min\{r_h,\ \max_{i\in J}r_i\}              \tag{2}
\]
when a split is available. The recursion is exact because the two child subtrees are different and disjoint as occurrence trees. It does not assume that the two incompatible children can be traversed on the same terminal route.

## 2. Finite inequality

Let
\[
             b=2\lceil B\rceil+2,\qquad
             q=\max\{2b+2,\ 1+\lceil2/\eta\rceil\}.
\]
For the physical order V of the body we have
\[
 \boxed{\displaystyle
                V\le 64 P^{q+1}\sum_{j=0}^{\min(r,P)}
                                                {P\choose j}.}    \tag{3}
\]
In particular, bounded B and bounded r, at just **one** fixed \(\eta>0\), suffice for a polynomial bound in P. The argument is finite, with no fixed-accuracy passage, service assumption at a growing scale or quantitative expansion constant.

First, over all nonmarker slots,
\[
            \sum_f (p_f/p)^b
                  \le\sum_{j\ge0} 2^{-jb} (2^{j+2})^B
                  \le 2^b .                                    \tag{4}
\]
Use dyadic bands \(2^{-j-1}p<p_f\le 2^{-j}p\) and (1), rounding the threshold upwards. The first inequality on child prices in §1 gives the same estimate over all immediate children.

We now show that one can follow the children with total weight at most \(1+p^{-2}\), using weights \((p_i/p)^q\), after specifying **one bit only at genuine splits**. More precisely at a split one may omit either h or the whole of J and obtain this upper bound. At every other node it holds without omission.

* If all children cost at most \(p/2\), their total q-weight is at most \(2^{2b-q}\le1/4\) by (4).
* For any child i with \(p_i>p/2\), write \(x=p_i/p\). All other children outside the slot incompatible with its slot can be used together with i, **one other at a time**. This holds also on i's own slot. Each therefore costs at most \(p(1-x)\). Their combined q-weight is at most \(2^b(1-x)^{q-b}\le 1-x\). Including i costs at most \(x^q+1-x\le1\).
* If h costs above \(p/2\), apply the preceding calculation with h. In g the children below \(p^{1-\eta}\) contribute at most \(p^{-\eta(q-1)}\sum_{i\text{ in }g}p_i/p\le p^{-2}\). Thus the required bound holds without J, even if J is empty. It also holds if we omit h instead. Indeed if no remaining child exceeds half use the first calculation. Otherwise the other such child lies in g. Its only incompatible slot is f. The **remaining** terms in f together cost at most \(p-p_h\), at most p minus this other child's price. Thus the very same \(1-x\) upper bound applies to **all** remaining children besides this other one, using (4) once for the combined list.

The last argument uses whole slots to detect incompatibility, but each large price in (2) belongs to a single child. A long serial composition cannot create the second branch by summing many very small raw maxima.

## 3. Charging just the necessary exceptions

At every split choose one of its classes all of whose ranks are strictly below the rank of this node, possible by (2). Call it the lower class. A path of descent uses such a class at most r times, since ranks never increase downwards. Record just the **depths** of these choices. Every node has depth below P. There are at most the binomial sum in (3) different records.

For a fixed set of depths D, at nodes of depths in D keep only the lower class, taking no children when there is no split. At all other depths omit that class at a split and keep every child elsewhere. Section 2 shows that the retained q-weights divided by \(1+p^{-2}\) sum to at most one at each parent. The product along a surviving root-to-v path is at least
\[
              (p_v/P)^q\exp\left(-\sum_{a\ge1} a^{-2}\right)
                                   \ge e^{-2}(p_v/P)^q ,
\]
where \(p_v\) denotes v's maximum. The denominators are paid at **strictly decreasing positive integers**. Thus at each depth the surviving nodes have summed \(p_v^q\) at most \(e^2 P^q\). Overcounting a short path that stops before a later recorded depth causes no problem.

To count physical sites assign the poles of a raw, its skeleton sites, and all sites outside the open child bodies to this node, allowing repeats. These sites lie on the union of the skeleton's real slots realized at their maxima. In fact within a slot the fixed chain traverses every join and both ports of each term. The cost is at most \(2\sum_f p_f\le2p(2p)^B\le 2p^q\) since an ordinary body has \(p\ge2\). Every skeleton site is incident to a real slot. Every vertex of the full root is therefore counted, possibly more than once, by summing this charge over the nodes. Apply the preceding estimate over at most P depths and all records to prove (3).

## 4. Independent test of the rank by a single long path

At any split the unchosen rival has maximum at least \(p^{1-\eta}/2\), whether we choose the h side or a designated member of J. We can enter the chosen child from **either entering pole** of this raw by a simple path already traversing that rival at its maximum, not visiting the chosen body earlier. Use [the opposite-sibling path](radial_branch_volume.md#2-large-children-on-a-physical-ray). The price of the second child was used there to decide which steps to count, and is not needed for the construction after the cut is known. At the cut cross on the unchosen link, entering its near end within the first shore while avoiding the near end of the chosen link. In a singleton shore start there. Reach the chosen link on the other shore, then follow the flank to the entering port of the selected raw. If a chosen link end was the initial singleton it is a marker port and has a real lead before its first child. The parallel step has the same property. At other steps use a path to the first end of the desired link then the appropriate flank. Thus each continuation sees the next child for the first time at its entering pole. No return to a pole already visited is needed.

Take a deepest branch of a height-r subdivision. If L is the maximum number of edges on any simple path in the root, the simultaneous payment just proved gives
\[
                     2 L\ge \sum_{\rm splits}p^{1-\eta}
                                \ge \frac{r^{2-\eta}}{2-\eta}.    \tag{5}
\]
A sharper estimate holds by using the **second class** at each of the r splits. Then the unused h always costs more than \(p/2\), and we have \(4L\ge r(r+1)\). This is a free path, not a through path of the original body. The two classes still have to be tested on different continuations.

## 5. What an unbounded count exponent requires

At a threshold t in (1) let F be its k slots and Y their distinct ends. In a rigid completion T let \(\lambda\) be the largest number of arms from one vertex to **different** members of Y other than itself, disjoint except for their center, truncated at the first target. There is an absolute c such that
\[
               \log k\le c\log(2+\lambda)\log(2p/t).             \tag{6}
\]
Here and only for the interpretation in terms of fans, use the weighted cycle theorem of [Feder and Motwani, Theorem 4](https://eccc.weizmann.ac.il/report/2006/156/download/#page=7), also [published in Discrete Applied Mathematics](https://www.sciencedirect.com/science/article/pii/S0166218X09004879). It applies to simple **3-connected** graphs of maximum degree d with nonnegative edge weights. The cycle weight can reach the norm of the edge weights with exponent \(O(\log(2+d))\). We use only zero and one weights.

When \(|Y|\le3\) we have \(k\le3\) and the bound is automatic. Otherwise choose the [degree-reduced terminal subgraph](shared_fan_core.md#3-keeping-only-needed-edges) of T retaining the joint connectivity of surviving Y sites after any two vertex losses. Restore all edges in F to this subgraph. Its maximum degree is now at most \(7\lambda\), because the different neighbors contributed at any one center by F belong to Y. As in [the single skeleton argument](shared_fan_core.md#4-the-single-physical-cycle) take the simple 3-connected skeleton containing all of Y. Keep every F edge literally. Indeed both of its ends are protected and one can always prefer a real edge when simplifying parallel paths on the protected pair. The degree bound persists, since all incident link directions require different first actual neighbors.

Use weight one on these k edges and zero elsewhere. Lift the resulting cycle back to T. If it contains e, open it there and restore the slot maxima, giving \(t k^{1/b'}\le p\) where \(b'=O(\log(2+\lambda))\) is the norm exponent. Otherwise the cycle at these prices lifts simply in the original body. Disjoint approaches from the ports to distinct contacts on the lifted cycle allow a through traversal using at least half its length. Trivial approaches at a port on the cycle are allowed. Thus \(t k^{1/b'}\le2p\) in all cases. A logical cycle containing e has never been priced as a physical cycle.

In fact any one simple path of T contains at most \(5p/t\) of the designated links, by the [ten-cycle cover](shared_mark_scores.md#2-a-recurrence-using-the-whole-graph-path-bound), with the preceding \(2p\) bound on the designated bill of each cycle. So if \(\ln k/\ln(2p/t)\to\infty\), **every** subset of at least \(k^\xi\) of those same links, at any fixed \(\xi>0\), requires growing fan size to its own ends by applying (6) just to that subset. The large fan can be chosen in the logical graph. Its simultaneous physical lift is available when all links are real, or one may drop the single arm using e. The number of prescribed positions, the largest number available on one path and the fan size have different meanings.

### Recording only the actual choices

There is also a second version of (3) replacing P **in the binomial sum only** by
\[
             M=\min\{P,\lfloor(2(2-\eta)L)^{1/(2-\eta)}\rfloor\}.
\]
Indeed count a step only if at a split it takes h or a child of J. On any descent, every counted step pays at least \(p^{1-\eta}/2\) by the free extension, even if other steps did not take a designated child. Hence (5) applies to the count of these steps and gives the cap M. Record the ordinal of each lower-class choice among counted steps. At a node with j counted choices already taken, retain the lower class if \(j+1\) is in the record, retaining the opposite class otherwise. In **both** cases retain every child in neither class. Only an actual counted step advances j. Both versions of the weight bound in §2 permit this. The number of decisions required in the record is still at most r and the same proof gives the sharper formula.

## 6. Unrestricted reduction at the numerical minimum

Use the genuine minimum graph of order N with at most one bivalent, with the [edge and defect preferences](../../astra63/terminal_comparison.md#exact-reduction), and let L be its longest simple path length in edges. The branch without a defect is [3-connected cubic](../../astra63/serial_reassembly.md#the-branch-without-a-bivalent-vertex). The [bounded-degree circumference theorem](shared_fan_core.md#1-statement) then forces a polynomial cycle, contrary at large orders to [the four-round result](four_landings.md#4-consequence-at-the-physical-minima) on its inputs. No degree reduction in the original graph was made here.

In the bivalent case delete that site and use [the actual chain](../../astra63/serial_reassembly.md#the-block-chain-at-a-bivalent-vertex). Take the largest B and r over the genuine strict ordinary derivations of its blocks. The maximum prices on the chain, including actual joins, sum to at most L because there is a simultaneous traversal. Every site remaining lies in a nonbridge block. Indeed no interior joint of two bridges can be full and the endpoints of the chain are at least bivalent. Thus by (3), for \(L\ge2\),
\[
             N\le 1+64 L^{q+1}
                   \sum_{j=0}^{\min(r,L)}{L\choose j}
                   \le 1+128 L^{q+1+r}.                         \tag{7}
\]
The first inequality uses \(\sum P^{q+1}\le L^{q+1}\), the second the upper bound \(\sum_{j=0}^r L^j\le 2L^r\). The fixed-parameter test would give an absolute vertex ceiling on the four-round inputs and the uniform bounds on B and r, since \(N\le n\le2N-1\) for the actual ordinary minimum. No comparison with a logical vertex minimum is needed.

More quantitatively put \(D=\ln N/\ln L\). Under the subpower upper result one has \(D\to\infty\) on a putative unbounded sequence in its guarded domain. Set \(\eta=16/D\) when \(D>16\). This varying choice is licensed by the finite inequality (3). Thus for all sufficiently large D one of the following is necessary.

* Some rigid opening has a threshold with \(k\ge(2p/t)^{D/32}\). Its k actual slots cost at least t each at maximum. At most \(5p/t\le(5/2) k^{32/D}\) can lie on one simple logical path. By (6) its endpoints require a fan with \(\ln(2+\lambda)\gg D\), and so do the endpoints of **any** fixed positive power of the k slots, with a coefficient depending on the power.
* One actual strict body has a perfect subdivided tree as in §1 of height at least \(D/2\), with opposite raw child maxima \(>p/2\) and \(\ge p^{1-16/D}\) respectively at every branching. Following the second class each time gives a simple free path paying all the first-class maxima at these decisions. Every other branch of that perfect tree still has the two required choices at its own branch nodes.

Indeed otherwise \(B<D/32,\ r<D/2\), giving \(q\le D/8+10\) and \(q+1+r\le5D/8+11\), contrary to (7) at large D. If the first alternative were at a parallel node it would violate \(k\le2\). The argument also applies to any individual strict ordinary body with D taken at its own order and longest path length. It requires the physical path theorem only for the **divergence** of D. The counting formula and the prices of the resulting choices are independent of that input.

Neither alternative is excluded here. In particular a large fan does not itself put many of its arms on a simple cycle, and the binary rank does not guarantee actual through options in both children on a single root path. At those very splits the two indicated slots are incompatible.

[Finite controls](fork_rank_check.py) and [receipt](fork_rank_check.txt) concern q-weight deletion on either side, the adaptive lower-class records and rank versus depth. They do not verify the general weighted cycle theorem or an absolute threshold in the path result.

## 7. An improved path lower bound unless a large fan is present

Let V be either the one-defect minimum order in the bivalent case or the order of one strict ordinary body. Take L to be the corresponding graph's largest simple path length. In §6 for the chain we may use the same value of \(\eta\) throughout and bound the number of records separately at each body. Use
\[
                         \eta=\ln 2 / \ln(2L).
\]
Now \(p^{1-\eta}>p/2\) at every node. Thus a counted step has a unique child in J if any, and the other child chosen for payment always gives **more than half** the price. Any ray has at most \(2\sqrt L\) counted choices. At the cost of recording all their bits in the adaptive encoding, at most \(2^{2\sqrt L+1}\) records suffice. Since \(q=O(B+\ln(2L))\), (3) and the chain summation give
\[
              \boxed{\quad
                 \ln V\ll \sqrt L+B\ln(2L)
                            \ll \sqrt L+\ln(2+\Delta)\ln(2L).
                    \quad}                                      \tag{8}
\]
Here \(\ln^2(2L)=O(\sqrt L)\). Only the last inequality in (8) needs the external result in §5. The largest degree \(\Delta\) in the physical graph bounds each logical degree up to the possible additional marker, by the different first physical neighbors in incident slots. The same final estimate holds in the no-bivalent branch by the direct cubic circumference bound.

Thus for \(\Delta\le L^C\), with any fixed C, **the denominator of order \(\ln\ln V\)** in [the unrestricted squared-logarithm lower bound](radial_branch_volume.md) can be omitted. More generally if \(L=o(\ln^2 V)\), some threshold in §5 must have
\[
            \ln k/\ln(2p/t)\gg \ln V/\ln(2L),\qquad
                  \ln(2+\lambda)\gg \ln V/\ln(2L).
\]
These are simultaneous at that threshold. They hold without assuming a bound on degree at other locations. A conditional test using only the actual numbers \(k_v(t)\), as in the first inequality of (8), does not need a network estimate for fans. In all these bounds logarithms in a ratio use the same base.
