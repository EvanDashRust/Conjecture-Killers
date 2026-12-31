# Physically independent savings on every sufficiently long cycle

31 December 2026 UTC. This combines [the many-mark edit](many_prescriptions.md), [Vivian 675](https://github.com/EvanDashRust/Conjecture-Killers/blob/b14d709d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-675.md) and [independent groups from circuit rank](switch_cubes.md). We first force a joint saving while respecting the **actual pairing** left by earlier changes. Then we select groups with which *every* subcollection works on the same circuit.

## 1. Result

Take a finite simple dyadic-free graph G of order \(n\le2N\), with N the one-defect minimum, infinity permitted. For a fixed \(0<\epsilon\le1\) suppose z sites have degree below three, \(z=O(n^{1-\epsilon})\). Delete any vertices and any number of edges, so long as the deleted vertices and a vertex cover of all removed edges together occupy \(O(n^{1-\epsilon})\) sites. Let F be the result.

Suppose a cycle C in F has length \(m=n^{1-o(1)}\). One may prescribe \(n^{o(1)}\) individual vertices or edges of C. Then there is a cycle of length b with \(m-b=o(m)\) in F and an **unbounded number of independent positive savings** on it. More explicitly there are \(s_1,\dots,s_a\), with \(a\to\infty\), such that
\[
                b-\sum_{i\in I}s_i\quad (I\subseteq[1,a])
\]
are lengths of simple cycles containing all the prescribed marks. There is a fixed \(c>0\) such that every \(s_i\ge\exp(c\sqrt{\log n})\) and the cycles each differ from C in \(o(m)\) undirected edges. Each group changes the internal routes in at most four intervals of C, with private interiors across groups. The numerical subset sums may coincide. The hypotheses include the order and deletion conditions above, with no bound on any original degree.

We give a finite-scale sufficient condition in §4. Constants and the starting threshold are unevaluated. In particular, no existence of a cycle on this scale at either minimum is asserted. A graph may have all of its cycles much shorter than this.

## 2. A rescaled one-step test

Take any current ring of disjoint real paths with formal links joining the paths cyclically, or one actual cycle. Each formal link has its ends protected. The permitted damage to G is as above, with total number of deleted sites and covering sites for erased edges now at most t. The paths or cycle actually lie in this damaged graph. Let D bound the distance in **G** between sites on any one of the real paths, or between sites of the actual cycle.

If K is any connected induced subgraph in the damaged graph and the cut of K there has a vertex cover of size k, then between sites of K on one such path
\[
             d_K(x,y)\ll D+z+((t+k)n^2)^{1/3}.                 \tag{1}
\]
Indeed also erase the edges of this cut, retaining both ends wherever possible. K is now a component. Apply [Vivian 675 §§1–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/b14d709d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-675.md) in its original component of G. This also covers pairs on the actual cycle. In that argument the aggregate graph has at most \(V_I+t_I\) sites and also at most n since it is a subgraph. One need not use \(V_I+t_I\le n\), which can double count inside owners.

Use any sufficiently small \(\theta>0\) with
\[
            \theta\ge n^{-1/10}+(D+z)/n+((1+t)/n)^{1/3}.
\]
Protect at most \(\theta^{-1/40}\) sites, including both ends of any protected edge or formal link. Let
\[
         g=\lceil n\theta^{1/40}\rceil,\quad
         L=\lceil n\theta^{1/8}\rceil,\quad r=\lceil\sqrt n\rceil,\quad
         s=\lceil\theta^{-1/500}\rceil.
\]
If the real length is at least g, one can drop fewer than g old edges, strictly shortening the ring by one of the following operations on **unprotected** intervals.

* A replacement of one interval by one proper ear.
* One change of pairing at two intervals by two proper rungs.
* Two changes of pairing, one at each of two such interval pairs, using four proper rungs in total.

Each replacement or individual pairing change saves at least s. The displayed operation keeps one ring. In the last case we require the two changes together in this claim. Every new path is of length at most L, and the paths have disjoint interiors off the ring. They use only real edges. All intervals, including their endpoints, are disjoint.

Here are the details justifying the rescaling and savings. Apply [the channel proof §§3–5](many_prescriptions.md#3-which-contacts-can-interact) with these parameters and assume none of the three operations works. The number of bins is \(O(\theta^{-1/40})\). The endpoints of formal links are protected so that old gaps within bins use only real edges. In rule 1 a return of cost at most L now has displacement at most its cost plus s. In rule 2 two inverted rungs have total gap at most their cost plus \(2s\), using the two like-bin walks if they intersect. Either inequality failing gives the required individual saving. In applying rule 2 use combined cost at most L and at most one rung longer than r.

Since \(s=o(r)\), rule 3 works unchanged. Each of the two pairing changes in the four-jump move saves more than \(20r-2r\) by its source separation alone. The covered channels are as before, now with \(O(\theta^{-1/20})\) interval pairs and cut cost
\[
                             k=O(\sqrt n\,\theta^{-1/20}).
\]
Use end margins **of \(2r\)** instead of r when forming K. A same-bin arrival outside the pair with cost at most r would now violate the relaxed rule 1. The cut cost is unchanged in order. By (1) each of the required K-distances is \(O(n\theta)\), since \(k=O(n\theta^3)\).

Split at packing number \(p=n\theta^{2/5}\). Below this cutoff the additional separator in the sparse case gives the distance bound \(O(n\theta^{2/15})=o(L)\). Splitting at rail visits gives the length bound
\[
                         O(n\theta^{2/15}(1+s))
\]
on a tested interval. Indeed the number of pieces is at most their total length. At or above the cutoff use \(Q=\lceil\theta^{-1/2}\rceil\) for the retained rungs. Only \(n/Q=o(p)\) are lost. Every piece of a shortest K-path between ends of a tested interval has length \(u=O(n\theta)\), so \(u+Q<L\) and \(Q<r\). The rank changes are at most \(u+s\) for same-rail pieces and \(u+Q+2s+2\) for opposite-rail pieces. Their total is \(O(n\theta^{1/2})=o(p)\), impossible. Thus the sparse bound holds throughout. Summing it costs \(O(n\theta^{2/15-1/500-1/20})=o(g)\), and the protected sites cost \(o(g)\) as well. This proves the one-step test. All small-ratio comparisons here are as \(\theta\) tends to zero with the displayed constraints.

## 3. Iterating with the correct wiring

Use D for the maximum G-distance between sites of the initial C. Let \(t_0\) cover the initial damage and let a set of u sites cover all initial prescriptions, taking both ends of prescribed edges. Start with a sufficiently small \(\theta_0\) as in §2. Fix a positive integer l, and define
\[
        \theta_j=\theta_0^{\,200^{-j}},\quad
        g_j=\lceil n\theta_j^{1/40}\rceil .
\]
Suppose \(\theta_l\) is sufficiently small and
\[
             u+8l\le\theta_l^{-1/40},\qquad
                            2l g_l\le m.                        \tag{2}
\]
Perform the one-step operation l times, using \(\theta_j\) on step \(j+1\) for \(0\le j<l\).

After each operation record each old interval and the private new paths. Delete from the working graph **all interiors of both states**, and in the current ring keep **formal links for the new paths**, protecting all their endpoints. Retain prior protected sites. At most eight new sites are protected at a step. The new real portions are subpaths of the original C in either direction, so the same D suffices. The number of newly deleted vertices is at most \(2g_j\). Thus the damage condition for the next step holds, as
\[
                \theta_j+(2g_j/n)^{1/3}
                         \le\theta_j^{1/200}
\]
for sufficiently small \(\theta_j\). The real length drops by fewer than \(g_j\). By (2) all steps are available. Formal links of length one may coincide with an old edge as pairs of sites. Neither a new interval nor a new proper ear can use a protected endpoint, so no such edge can be taken by a later operation.

Restore the real paths. All recorded supports are vertex-disjoint. The original intervals occur in C even if a preceding step reversed an entire portion. The joint choice of **all** new states gives one physical cycle, because it is the actual pairing kept by the formal ring at each step. A single-interval replacement can always be made or omitted without changing the pairing. The other changes are genuine binary switches, one for each two-interval change, including two separate switches per four-jump operation. Their supports omit every protected site from earlier steps. The unused portions of C are fixed. Thus any choice yielding one circuit really gives a simple cycle. Within each used state the internal passages are vertex-disjoint and the retained pieces meet them only at their distinct designated ends. No closed component is counted as part of another cycle.

Let e be the number of single-interval replacements and r' the number of binary switches. We have \(e+r'\ge l\). Since all switched on works, the [binary circuit criterion](turn_switches.md#circuit-count-from-a-binary-matrix) gives rank exactly r'. Take the e independent changes and [the groups](switch_cubes.md) on the remaining switches. This gives at least
\[
               e+\max\{0,((r'/2)^{1/3}-1)/2\}
\]
independent groups. The base cycle is C with at most one fixed switch made. Each change of a group saves at least \(\theta_l^{-1/500}\), and every resulting cycle differs from C on fewer than \(2l g_l\) edges. This quantitative conclusion requires (2) and the smallness conditions only.

## 4. Scale at near-linear circumference

The D in §3 is \(O(n^{1-\lambda})\) for some fixed \(\lambda>0\) by [the block argument](many_prescriptions.md#2-two-distance-observations), applied in G before any damage. Choose \(\theta_0=n^{-c_0}\) for a sufficiently small fixed \(c_0>0\). To make (2) explicit put
\[
       J=\sqrt{\log n}+\log(n/m)+\log(2+u),\qquad
       l=\left\lfloor\log_{200}\frac{c_0\log n}{200J}\right\rfloor .
\]
In the regime of §1 we have \(J=o(\log n)\), so \(l\to\infty\). Also \(\log(1/\theta_l)\ge200J\). Thus \(\theta_l^{-1/40}\ge \exp(5J)\), while \(l=O(\log\log n)\), so \(2l g_l=o(m)\) and both parts of (2) hold. This proves §1.

An independent review checked the simultaneous wiring, the separation of supports and the group extraction. [Local controls](check_protected_switches.txt) test the wiring, individual prices and scale choices. The [circuit checks](check_switch_cubes.txt) treat the independence step separately. The dependence of the number of choices on \(n/m\) is severe. In particular a growing number of independent savings at unrelated prices need not cross a power, even if every saving tends to infinity.
