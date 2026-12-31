# Branch distances on a marked stationary tree

31 December 2026 UTC. A version of the [forced-transition argument](exact_line.md#the-opposite-inequality) in which arm costs can be arbitrary. The new point is periodicity of the weak limits of deterministic-time transitions. Neither power costs nor injectivity of the images of different costs is assumed.

## 1. Claim

Let T be a unimodular locally finite random rooted tree of minimum degree two and finite expected degree. Suppose every path with only bivalent internal vertices has at most four edges. At each vertex v let \(C(v)\) be an invariantly recorded set of positive integer prices. At every bivalent vertex it contains 1 or a nonconstant finite menu of difference gcd one or two. At least one vertex somewhere has a price. Assume also that for distinct vertices x,y and prices \(a\in C(x), b\in C(y)\),
\[
                  a+d_T(x,y)+b
\]
is never a power of two at least four. These hypotheses are incompatible.

The claim applies to the tree case of [the branch reduction](rounded_leaf_barrier.md#3-the-remaining-connected-graph-h). Take prices of direct edges to the common apex and of actual arms within the attached finite branches. Two vertices always have private interiors for this test, and the augmentation is dyadic-free. The individual arms need not be disjoint from alternative arms at the **same** vertex.

## 2. Stationary transitions and a forced direction

Use the degree-biased law of a directed edge \((u,v)\) with v the current position and u a uniformly chosen neighbor. Retain the whole decorated environment. The transition P chooses \((v,w)\) uniformly for \(w\ne u\). This law is stationary by mass transport. Equivalently, start with the degree-biased vertex and choose a uniform ordered pair of distinct neighbors for the previous and next sites. Continuing independently without immediate reversals in both directions gives a stationary two-sided path whose vertex process is reversible. Independent continuous labels may be included to distinguish all choices. Properties of a typical directed state holding almost surely hold simultaneously at all directed edges of almost every environment. This follows by stationarity, reversal of the directed edge by mass transport, and countably many finite walks using these operations with full support.

Let \(f\) be the indicator of a branching vertex, of degree at least three, at the current site. For a fixed positive integer c put \(a_c={\bf1}_{c\in C(v)}\). For large dyadics D,
\[
  \langle a_c,P^{2D-2c}a_c\rangle=0,\qquad
                 \langle a_c,P^{D-c}f\rangle\longrightarrow0.    \tag{1}
\]
Here inner products are in the stationary directed-state law. The first identity is the test on two sites of the path. For the second, at distance \(D-c>0\) from a vertex x there cannot be two c-sites in different directions from x, since their distance is \(2D-2c\). Condition on \(a_c=1\) at time zero, an event of probability p. If \(p>0\), reveal the environment and the directed state at a time earlier than all of a finite list of times \(-(D-c)\), then reveal the path to time zero. At every listed time which is a branching site the next direction is forced under the conditioning. Its original conditional probability is at most one half. The chain rule for relative entropy in bits, with nonnegative contributions at all other times, yields
\[
             \sum_D \Pr(a_c(0)=1,\ f(-(D-c))=1)
                     \le p\log_2(1/p).
\]
Indeed the relative entropy of conditioning the whole path is \(\log_2(1/p)\), and restricting to the revealed data cannot increase it. This is the same entropy calculation as for [the two directional images](exact_line.md#the-opposite-inequality), here used separately at each c. For \(p=0\) the assertion is immediate. Reversibility of the vertex process gives the second assertion of (1).

## 3. Weak limits and periods

Write t for the gcd of all distances between successive branching vertices, meaning a path between them with no other branching vertex on it. There is a branching vertex, and following any edge forward encounters a branching vertex within four steps, by the path bound. Thus \(t\in\{1,2,3,4\}\). We may condition on this invariant integer.

For either nonnegative indicator b in (1) and any \(n_i\to\infty\), pass to a subsequence such that
\[
                       P^{n_i+j}b\rightharpoonup g_j
                              \qquad (j\in\mathbb Z)
\]
weakly in the real stationary \(L^2\) space. Use a diagonal subsequence of bounded sequences in Hilbert space, ignoring the first few indices for a negative j. The functions are nonnegative and \(Pg_j=g_{j+1}\).

For every allowable consecutive pair of directed states \(e,e'\) one has, simultaneously almost surely,
\[
                              g_{j+1}(e)=g_j(e').                \tag{2}
\]
In fact the continuous linear operator \(b'\mapsto b'(e')-P b'(e)\) into the space for two successive states has squared norm on \(b'\) equal to \(\|b'\|_2^2-\|Pb'\|_2^2\). At \(b'=P^{n_i+j}b\) this tends to zero since the norms decrease. Weak continuity then gives the identity, extended to all legal transitions as in §2.

At a branching vertex v the values on all incoming directed edges are the same, since two such edges have a common allowed successor. Denote the value of \(g_j\) there by \(G_j(v)\). For successive branching vertices v,w at distance l, (2) gives
\[
                  G_{j+l}(v)=G_j(w),\qquad G_{j+l}(w)=G_j(v).
\]
Thus the functions of j at the two sites differ by translation and have period \(2l\). By connectivity every such sequence has **all** these periods, hence period \(2t\). The same period holds at intermediate directed states by following them to the next branching vertex.

In particular, when \(n_i\equiv0\bmod 2t\), the weak limit \(g_0\) is strictly positive almost surely wherever \(b=1\). To see this, let Z be the zero set of \(g_0\). By (2) and periodicity its indicator agrees at the two ends of every \(n_i\)-step traversal. Consequently
\[
             \langle {\bf1}_Z,b\rangle
              =\langle {\bf1}_Z,P^{n_i} b\rangle
              \longrightarrow \langle{\bf1}_Z,g_0\rangle=0 .
\]
This assertion makes no strong-convergence assumption.

## 4. The missing residues

Let r be a residue attained by arbitrarily large dyadics modulo t. By the first part of (1), no c-site can occur if \(c\equiv r\bmod t\). Indeed choose such dyadics D and apply the positivity conclusion with \(b=a_c,\ n_i=2D-2c\), a multiple of \(2t\). The first inner product has limit zero.

For the branching indicator b take dyadics D in a fixed residue \(r'\bmod 2t\) above r, and \(n_i=D-r'\). Now \(G_0(v)>0\) at every branching vertex. In fact \(G_j(v)>0\) at every multiple j of t. There is some successive-branch length which is an odd multiple of t, by the gcd definition. Its two endpoints transmit positivity from phase zero to phase t, and either phase transfers to the two phases throughout the connected branching tree. By (1) the function \(g_{r'-c}\) vanishes at every directed state at a c-site. If that site is i steps from a branching vertex along a successive-branch path, (2) therefore gives
\[
                       c\not\equiv r+i,\ r-i\pmod t ,
\]
using the other endpoint of the same path for the second exclusion. All of these almost-sure tests are countable.

For \(t=1\) the first exclusion removes every price, contrary to visibility. For \(t>1\) take the first interior site on a successive-branch path, \(i=1\). For \(t=2,3\) the three exclusions cover every residue. For \(t=4\) all prices at that site have residue two modulo four, impossible both for a unit price and for a nonconstant menu with difference gcd one or two. This proves the claim.
