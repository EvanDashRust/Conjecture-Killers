# Long fans require many long failures of the one-unit interval

30 December 2026 UTC. A physical obstruction allowing **two unit leads** throughout. It identifies arms which are expensive and fail the interval test at the same time. It is independent of the number of possible dyadic prices. The comparison is strictly below the one-defect minimum N.

## 1. Statement

Take a unit-edge path with t consecutive sites, numbered \(1,\ldots,t\), and an extra site z. At each numbered site i supply an arm \(A_i\) from i to z. It is a direct edge or a connected two-terminal graph, its terminals of positive degree, all internal sites of degree at least three. It meets the path only at i. The different arms are disjoint off z. Require the resulting union simple, dyadic-free and of order strictly below N. We may ignore unused edges elsewhere. Write \(A_i\) also for the simple path-length menu in that arm, with \(d_i,p_i\) its minimum and maximum. All prices include the entire passage from i to z.

Use \(t\ge128\) and \(B=\lfloor t/64\rfloor\). Then at least \(3t/40\) positions have **both**
\[
         p_i>B,\qquad
         [a,2a-1]\not\subseteq A_i
                    \quad\text{for every positive integer }a.      \tag{1}
\]
In fact each nonunit arm on this path must be a chain of ordinary two-terminal blocks with both outer leads and **every** intermediate join one unit edge. Each arm in (1) therefore contains a physical ordinary block failing the raw test
\[
             \text{(V)}\qquad [l,2l+1]\subseteq L
                                      \text{ for some }l\ge1.
\]
These failures are pairwise vertex-disjoint and miss the path and z.

For all sufficiently large t each of these same arms contains a cycle missing both terminals of length \(\Omega(t/\log(2t))\). It also has a genuine large rigid descendant in the sense of §5. We do not assume that this descendant or that cycle lies in the particular block failing (V).

## 2. A one-lead arm cannot end a triple

Inside any arm there can be no hanging component off the terminal block chain, since its one attachment would give a strictly smaller one-defect graph after possible leaf pruning. The ends of a nonbridge block must both be bivalent in that block by the same test. All joins between successive nonbridge blocks are either one unit edge or an identification, since consecutive bridges cannot have a common internal bivalent in the arm. There are at most two exterior leads. A chain without a nonbridge block is a direct edge.

If a nonunit arm has r ordinary blocks with u actual unit leads and joins altogether, \(u\le r+1\). For \(u\le r\) realize the length set using an ordinary connected pole and either zero or one external lead. Indeed spend \(\min(u,r-1)\) of the units at internal joins and identify the other internal interfaces. The remaining unit, if any, is an exterior lead. The order and the whole menu stay unchanged. For \(u=r+1\) use the actual two leads. In neither placement can a cycle meet distinct ordinary blocks inside an arm. This is the [redistribution test](two_lead_spread.md#which-arms-require-the-charge). In this section a pole can be a series of blocks, with both terminals bivalent and all other sites full.

Consider any three successive positions. If a nonunit arm with at most one lead after redistribution occurs at either end, view the three routes as branches from the **middle position** to z. At each outer position the connecting path edge adds one unit. Thus the specified outer arm is a pole with one or two units, the middle is either a direct edge or a pole with zero to two units, and the opposite outer arm is either a two-edge path or a pole with one to three units.

Build a fresh graph on two centers with these three branches. Split a pole's connector total zero, one, two or three as \((0,0),(1,0),(1,1),(1,2)\) respectively. Zero means identification at a center. It is simple. Only the middle branch can give a direct edge. Both centers have degree at least three. Only the opposite outer arm can cost one bivalent. Its price as a path is unchanged whether it has two bare edges or uses the extra connector site. The order is at most the two center sites plus the sum of the three pole orders (using only the nonunits) plus one. The original union has at least \(t+1\) sites plus these orders less at most two terminals per pole. This is enough even for three poles at the stated t.

A dyadic must traverse two branches. Taking these two prices in the original arms, with the indicated one or two intervening path edges as appropriate, gives a true simple dyadic. This contradiction rules out the alleged end. Every position ends a triple for \(t\ge4\), so **every nonunit arm has all \(r+1\) units**.

Equivalently such an arm has two leaf ends, and deleting both leaves gives a connected pole of minimum and maximum \(d_i-2,p_i-2\). In particular [the three-edge margin](full_third.md) gives
\[
                                 p_i\ge2d_i+1.                  \tag{2}
\]
If all r raw blocks in it pass (V), their intervals summed with the \(r+1\) units give \([a,2a-1]\), since \(a=\sum l_j+r+1\). This proves the assertion about disjoint failed blocks once (1) is proved.

## 3. Near a cheap failure the interval must start low

Call an arm good here if it supplies \([a,2a-1]\), including a direct edge with \(a=1\). For two good positions at distance \(j=1,2\), the cycle interval with lower endpoint \(l=a+a'+j\) has upper endpoint \(2l-2-j\). Avoidance requires \(l-1\) to be a power of two, allowing two. Indeed the largest power strictly below l must be at least \(l-1\) by the upper bound and absence of its double. Thus adjacent good positions have their two lows of equal parity, but good positions two steps apart have opposite parity. Three consecutive good sites are impossible.

Suppose a good position at distance \(j=1\) or 2 from a failing one of maximum \(p\le B\) has \(a>B+2\). Write d for the minimum at the failing arm, and Q for the first power at least a. For the minimum choice d, the cycle interval reaches Q at its upper end, since \(2a-1+d+j\ge Q\). Avoidance therefore requires
\[
                             Q-a\le d+j-1 .
\]
For the maximum choice p, its lower end is \(a+p+j<2a\le2Q\). Thus \(2a-1+p+j<2Q\), giving
\[
                        p\le 2(Q-a)-j\le2d+j-2\le2d .
\]
This contradicts (2). The comparison needs the **whole physical maximum** p at the failing site. It cannot be replaced by an arbitrary small price.

Every good site has a failing site at distance at most two, including at the ends. Consequently outside the closed radius-two neighborhoods of the failures with \(p>B\), every good site can choose a power at most \(2B+4\), since \(a\le B+2\). A failing site left outside these neighborhoods has a power at most B. To see this, in its pole obtained by deleting both leaves add a new two-edge connection at the two terminals. The order is strictly below N. The forced dyadic traverses the two new edges, which account exactly for the two real leads.

## 4. The two images

For all the sites just retained choose such a power \(a_i'\le R=2B+4\). Put S equal to the least power strictly above \(2R\). Use both images
\[
                             i+a_i',\qquad i-a_i'+S.
\]
The images are all distinct as in [the exact two-image test](nested_power_spokes.md#counting-the-loss-at-overlapping-spokes). A collision of the first kind or the second kind gives a physical cycle of length twice the larger of two different powers, at least four. A mixed collision gives length S, since S exceeds the two prices together. All these cycles are simple by privacy. In particular the two images of a single site cannot collide either.

Let f count the failures with \(p>B\). The images fit into an integer interval with at most \(t+S\) sites. Thus
\[
                  2(t-5f)\le t+S,\qquad S\le4R\le t/4 .
\]
This proves \(f\ge3t/40\).

## 5. Consequences

At a counted failure every true consecutive interval has upper endpoint minus twice lower at most \(-2\). By [terminal omission](terminal_omission.md) there is a cycle missing both terminals of length at least \(c p_i/\log(2p_i)\) for all sufficiently large \(p_i\). Indeed a smaller upper bound on all such cycles would force positive relative excess there, for a sufficiently small positive c. This gives the claimed internal cycles by monotonicity. In the [private rigid descent](private_rigid.md#1-menus-and-conclusion) the negative excess qualifies for (1) there. The charged arm is a chain of genuine raw bodies with their true unit edges and the same menu. Thus at each such site a rigid opening inside the arm has actual logical circumference at least \(p_i/\log^C(2p_i)\) for an absolute C, for all sufficiently large \(p_i\). The larger bare-count version in [bare prices](bare_count_prices.md) can also be used.

Each counted arm separately has at least B internal vertices by its long path. In particular the original physical order is at least \(3tB/40\). If r mutually disjoint runs have disjoint open arms and total length n in **sites**, at most \(n/2\) of the sites lie in runs shorter than \(n/(2r)\) by averaging. Apply the result separately to all longer runs whenever \(n/(2r)\ge128\). At least \(3n/80\) different positions then have a failed arm with price greater than \(n/(128r)\), and those arms cost \(\Omega(n^2/r)\) physical vertices. The statements are additive when every run uses a separate successful fold and all arm interiors are private, even with shared true labels outside. A power in the fold is only used to exclude that fold's configuration.

## 6. Several real labels

Take t consecutive positions distributed over r disjoint bare paths with one branch at each position. Each branch is connected, meets the paths just at its base, and has at least one edge to H with no internal H site. The interiors are pairwise disjoint, all their degrees in these pieces including the final incidences are at least three, and direct edges are allowed instead. Here H consists of h actual sites off all paths. Assume the union is dyadic-free of order at most N. Let L bound the number of powers of two, including two, up through the longest simple physical path in this union.

Put \(J=r+2hL+1\) and \(w=\lfloor t/(4J)\rfloor\). If \(w\ge128\) then at least \(3t/80\) different positions have two-lead arms to **one** actual label each with
\[
                      p_i>w/64,\qquad
           [a,2a-1]\not\subseteq A_i\quad\text{for all }a.
\]
Indeed cut the paths into disjoint w-site windows and discard the incomplete remainders. In each window identify every label end at a common fresh vertex, retaining just this window, its branches and the label incidences. The order is strict by the omitted positions. A duplicate or a new dyadic gives a power path of at least two edges on two distinct H sites with open interior private to this window. By [fixed-power projection](direct_split.md#two-elementary-counts) at most \(2hL\) windows fail. At least half the positions remain. At a counted failure of the interval test on any successful window the two-lead conclusion makes the last edge unique, so its entire price menu lifts to that particular real label. The same internal cycles and failed raw blocks survive.

This is a structural result for a fully armed stretch. Without a common safe apex the same cycles can instead open between different real labels, and without consecutive sites a large gap can invalidate the near-failure calculation. Neither a large raw **failure** of size proportional to t inside one particular block nor its inheritance of this fan geometry is asserted. See [finite controls](check_fan_failures.py) and their [output](check_fan_failures.txt).
