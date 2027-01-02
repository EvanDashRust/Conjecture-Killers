# A signed interval with any number of distant low sites

2 January 2027 UTC. This addresses the joint geometry of [Vivian 971](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-971.md) and the large terminal tail of [Vivian 973](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-973.md). The point is to get rid of any damage charge for the number of joints, **without bounding a longest prefix by the through price of its core**. The endpoints in this argument may be chosen freely.

## 1. Statement

Take a connected simple dyadic-free graph G of order strictly below the numerical one-defect comparison N. Designate any set M of at least two actual vertices. Put
\[
 D=\min_{s\ne t\in M} d_G(s,t),\quad
 c=\max(3,\operatorname{circ}G),\quad
 z=\#\{v\in V(G)-M:\deg_G v<3\}.
\]
The degree of a designated site is unrestricted. For two different such sites s,t use **ordinary paths in G**, including paths that may visit other designated sites, and let \(E(s,t)\) be the largest \(u-2l\) of a consecutive interval of their lengths. Require the inputs of [the path sections](path_sections.md#5-the-full-interval-theorem) and [the bounded same-pair ratio test](leviathan_pair_detour.md#1-result), including the guarded local inputs there.

For each fixed \(R>0\) there are constants \(a_R>0,\ C_R<\infty\), independent of N and of the number of designated sites, such that
\[
          \boxed{\,c\le RD\quad\Longrightarrow\quad
               \max_{s\ne t\in M} E(s,t)
                                 \ge a_R D-C_R(1+z).\ }         \tag{1}
\]
In particular, given exterior intervals of signed excess at least \(-F\) between every two designated sites, in a common dyadic-free host with the paths meeting G only at their own ends, (1) implies
\[
                       D\ll_R 1+z+F \qquad(F\ge0).              \tag{2}
\]
Require edges of the exterior disjoint from G. Indeed one can independently use both intervals at the same true pair. The resulting simple cycle interval cannot reach twice its bottom. Closing a path that visited another designated site is valid here because the prescribed exterior misses **every** other G site. Without that condition, only the interval on G itself is asserted in (1).

## 2. Selecting which damage to retain

Minimize order among all connected induced subgraphs K of G containing at least two designated sites and with at most **four sites of K** incident with a G edge to the outside. The choice is possible since G qualifies. Denote these at most four inner boundary sites by J.

Between any different designated s,t still in K, use the [path sections](path_sections.md) for K. Every proper section H missing J contains at most one designated site. Indeed on its vertex set take the induced graph of G. It is connected. Apart from at most four sites at the two interfaces it keeps every K incidence, and every site involved keeps every G incidence in K by avoidance of J. Thus it is an eligible smaller graph if it contains two designated sites. The sections needed in §5 there omit at least one site since the first transition is beyond \(2T\) up to the stated rounding, and only the two contacts of that split can occur on both sides.

Consequently the sections avoiding J have at most \(z+1\) K-low sites off their two interfaces, even if K as a whole has very many bivalents. If \(d,p\) are the minimum and maximum s,t prices in K, (6) of that result gives
\[
                          E(s,t)\ge p-2d-3C'_4(c+z+2)           \tag{3}
\]
using the choices in K alone. One may round \(C'_4\) up to an integer. If the asserted interval is empty, the right side is at most \(-d\) and the shortest path suffices.

Take \(R'=4+3C'_4(R+1)\). If for any such pair \(p>R'd\), use (3), \(d\ge D\) and \(c\le RD\) to get (1) at once. This handles an arbitrarily large ratio caused by a simple path ending deep in a two-contact piece. There is no assertion that the same long path could cross that piece and return to the other pole.

Otherwise assume \(p\le R'd\) for **each** remaining pair. For bounded D use the original closest pair and a singleton. At \(D\ge3\) take a component of K off its designated sites with at least two different such sites as neighbors. There is one by cutting a connecting path at consecutive designated visits. Its open sites keep all K incidences on restoring those true neighbors. It has at most \(z+4\) low open sites. Any proper price list here is a subset of the ordinary list of K at its own pair. Thus its maximum-to-minimum ratio is bounded by \(R'\), even when the ordinary minimizing path is not proper. Its proper minimum is at least D. The [same-pair theorem](leviathan_pair_detour.md#1-result) now gives (1) on a single fixed pair at constants for \(R'\). In both cases the paths produced are all in G. This proves (1) and (2).

## 3. A separating estimate for attached arms

Here is the convenient form for the application. Take a connected simple graph K below N in the same dyadic-free host, with \(c(K)\le R_0 D_0\) for a growing price scale \(D_0\). At all but z of its low sites there are actual arms to one exterior site x, one per selected low site, missing K except at their own bases, pairwise disjoint off x. Arm choices on any two are independent. Suppose any selected arm carries a consecutive interval of excess at least \(\lambda D_0>0\), with \(\lambda\) fixed.

Two such bases have distance strictly greater than \(2\lambda D_0\) in K. Indeed any shorter or equal simple connector and those two intervals would give a simple cycle interval reaching twice its lower end. Consequently if there are at least two such sites, (2) applies with \(R=R_0/(2\lambda)\) and \(F=0\). The two selected arms themselves form the exterior interval for each pair. Thus
\[
                         1+z\gtrsim_{R_0,\lambda} D_0.           \tag{4}
\]
The proof permits arbitrary many selected bases. It also works if some selected sites already have degree at least three in K. If fewer than two are selected then the total number of low sites of K is at most \(z+1\).

[Application to the complete star](path_receiver.md) and [controls](path_sections_check.py) with [receipt](path_sections_check.txt).
