# Pass 824 — Broken Chain: shortest gap exchange is a real relatively isometric cycle

**Status: exact physical reduction, with a qualitative tube-amplification consequence from the separate finite-test dependency in Pass 806.** Pass 823 minimizes price difference first. Here minimize the size of the active exchange cycle first instead. This produces an induced cycle, in fact an isometric cycle after deleting just the fixed terminal strips. Shortcuts through those strips must pay an explicit distance bill. This strengthens the required physical large-gap receiver in the Pass 815 corridor; it is not an absolute series-class or unrestricted radius ceiling.

## 1. Minimum-size crossing exchange

Let G be any finite simple connected graph with two distinct terminals s,t and adjacent attained simple terminal-path prices a<b, gap g=b-a. By the path-reconfiguration argument of Pass 823 §1, a real elementary exchange crossing the gap exists. Choose one of **minimum active cycle length** M, not minimum price difference. Its lower and upper terminal paths have disjoint active tracks U,V between x,y with respective lengths l,L, common fixed prefix s...x and suffix y...t of combined length c. Their open active tracks avoid the fixed exterior. Thus

\[
L-l\ge g,\qquad M=l+L\ge g+2,\qquad C=U\cup V
\]

is an actual simple cycle (both tracks cannot be the same edge). Write F for the union of the fixed prefix and suffix vertices **excluding x,y**, and J=G-F. All edges of C are in J.

**Theorem (relative isometry).** For any u,v on C,

\[
 \boxed{d_J(u,v)=d_C(u,v).}
\]

In particular C is chordless in G, not just in J, and every adjacent terminal-price gap is at most the maximum induced cycle length of G minus two.

**Proof.** First let E be a real u-v ear of length r with open interior disjoint from C and F. If r is strictly smaller than both arc lengths between u,v on C, the two new cycles obtained by adding E to the two alternative arcs of C each have length strictly less than M. These are actual exchange cycles, not just an identity in the cycle space.

If u,v are on one active track, replace that track's u-v subpath by E. This produces a third simple s-t path using the same fixed prefix and suffix. It differs from its same-track original by the first smaller cycle, and from the opposite-track original by the second smaller cycle. If u,v are internal to opposite tracks, use the U-prefix to u, E from u to v, and V-suffix from v to y (or the symmetric route). Again it is a simple terminal path and differs from each original by one elementary exchange, using exactly the two smaller cycles. Contacts at x or y are covered by the same-track case, including an ear between x and y. Every simple s-t price is either at most a or at least b. Hence at least one of the two new elementary exchanges crosses the original gap. Its cycle has size strictly smaller than M, contradiction.

For any actual path in J between C sites, list its successive contacts with C. Each off-C segment is such an ear; an edge on C already has its ordinary cycle-metric distance. The previous argument says each segment's length is at least the shorter circular arc distance between its ends. Sum and use the triangle inequality in the circular metric. Thus no path in J beats the C-distance; arcs of C attain it. Chordlessness in G follows because both endpoints of a chord would remain in J and its length one would beat the circular distance of nonconsecutive sites. QED.

This proof does not assert the strict skew conclusions of Pass 823 for this *different* minimizer. Nor does it use a fixed dyadic, any maximum degree bound, or approximate prices.

## 2. Exact price for shortcuts through the fixed strips

The relative qualifier matters. A short path through a vertex on the common terminal strips could beat the C-metric in G, and simply applying §1 to that path is invalid. But its position on the strip is restricted.

Let z be on the fixed prefix (excluding x), h its actual along-prefix distance to x. Let E be an ear from z to u on C, of length r, whose open interior avoids F and C. Then

\[
 \boxed{h+r\ge d_C(x,u).}                                    \tag{1}
\]

The symmetric statement holds for z on the fixed suffix with h measured from y and d_C(y,u). To prove (1), if u=x it is automatic. Otherwise take the original prefix up to z, E to u, the remainder of the active track containing u to y, then the old suffix. This is a simple terminal path. Compared with the two original paths its elementary exchanges use the two cycles consisting of the z-x prefix segment, E, and one of the two x-u arcs of C. (At u=y use direct continuation to the suffix.) Both new cycle lengths would be less than M if h+r were less than the shorter arc. One exchange must cross the gap, contradicting minimal M. Reverse s,t for the suffix proof.

Let h_* be the maximum of the two fixed strip edge lengths (zero for an empty strip). Starting at u on C, any route in G to its first contact with F has a last C contact w; the preceding portion lies in J and costs at least d_C(u,w), by §1. Its last part is an ear to a strip vertex z. Apply (1) and the triangle inequality. Thus

\[
\begin{split}
 d_G(u,F)&\ge \min\{d_C(u,x),d_C(u,y)\}-h_* ,\\
 d_G(u,\{s,t\})&\ge \min\{d_C(u,x),d_C(u,y)\}-h_* .
\end{split}                                                   \tag{2}
\]

For a terminal outside F it is x or y; a path reaching that terminal without entering F already pays its J-distance. Empty F has distance infinity. The bounds may be negative; no claim of global isometry is made.

Take u midway along V. Its smaller C-distance to x and y is floor(L/2). For every integer k<floor(L/2)-h_*, the closed k-ball about u in G is wholly within J, and its distances up to k are exactly those in J. If G is a physical component of a maximal series class of H, the only exterior incidences of G are at s,t, so the same statement holds for the real H-ball. This is an actual radial obstruction: either the fixed terminal strips have length comparable to the long active track, or the cycle has a large metric-protected middle in the ambient graph. Mere short-cut access through a remote point of a long fixed strip is not ruled out.

There is further exact geometry in any relative tube T_k={w in J : d_J(w,C)≤k}: if w,z are adjacent within T_k, any choices of closest C anchors p,q satisfy d_C(p,q)≤2k+1, by joining them along the two shortest anchor routes and the actual edge then applying relative isometry. For two anchors of the same vertex the bound is 2k. No assumption of a unique radial projection is needed. Thus the open local tube cannot magically transport between far-separated coordinates of the large cycle.

## 3. Fixed-radius volume or actual strip-contact bill

Suppose now G is a physical receiver in the true one-defect minimum H of order N, so G is dyadic-free, has w<N, and at most three vertices with original degree below three inside G (the two ports plus possible q). It may have arbitrary high degree. Use **only** the qualitative uniform weak block-path inequality of Pass 806, with its explicit finite-test no_lines dependency, not the disputed Pass 804 power estimates.

For every fixed multiplier A≥1 there are absolute K=K(A), M_0=M_0(A) and epsilon=epsilon(A)>0 such that, for M≥M_0, at least one holds:

* the relative K-tube T_K around the selected physical C has more than A M actual vertices;
* at least epsilon M distinct tube vertices have a neighbor in the deleted fixed strips F in the original receiver G.

Indeed suppose |T_K|≤A M. Set gamma=1/(4A) and use C_gamma≥1 from Pass 806. Choose integer K≥4 C_gamma A. Among the K disjoint distance layers from 1 through K choose j with |T_j-T_(j-1)|≤A M/K (empty layers allowed). The induced graph on T_j contains C, so a path opening C visits M sites inside one actual nonbridge block. Every vertex outside its last layer has retained every J-neighbor; if it was full in G it can be low only by adjacency to F. With q_F the number of distinct T_K sites adjacent to F, its low count is at most 3+q_F+A M/K. Its order/N≤1. The one-path inequality therefore gives

\[
 M\le\gamma A M+C_\gamma(6+q_F+A M/K)
   \le M/2+C_\gamma(6+q_F).
\]

For M≥24 C_gamma this forces q_F≥M/(4 C_gamma). No maximum-degree bound, no estimate on |F|, and no graph order absorbed into an unknown constant are used. This is a qualitative dichotomy with fixed A, not a numerical power rate or an unconditional expansion claim. If F is empty, the second branch is impossible.

In a short fixed strip case the protected middle of §2 also allows the actual tube geometry to be tested without silently deleting neighbors. If the strip is long or supplies many sites, it is a real external contact bank in this same receiver, not an arbitrary virtual path. The next target is to force these contacts to yield an admissible smaller-order substitution, or to bound that strip independently.

## 4. Consequence for the long-series obstruction

In the fixed-A Pass 815 near-linear-ball obstruction, the bounded ordinary bank of Pass 816 forces a genuine physical receiver with adjacent charged terminal gap g≥Omega_A(R); charging by one does not change a gap. Pass 819 permits a same-order minimum realization with remote receivers actual individual 2-connected blocks. Apply §1 inside the **same physical receiver**. It must contain an actual induced cycle of length ≥g+2, relatively isometric after deleting its fixed terminal strips. In particular a class of receivers of bounded chordality (uniform maximum length of an induced cycle) cannot carry arbitrarily long Pass 815 corridors, with no bound on vertex degrees or receiver order. The selected cycle also avoids power-of-two size in H. For the unrestricted obstruction, its induced cycle size diverges, and for each fixed A' the volume-or-strip-contact bill of §3 applies.

This is a structural tightening of the physical large-gap alternative rather than an absolute ceiling. It does not settle the possibility of a very long induced non-dyadic cycle whose shortcuts run through the fixed strips. It also does not restore the old general class-size-versus-gap estimate using disputed uniform proportional margins: the Pass 816 bounded bank remains an essential input to this application.

## 5. Deterministic controls

[Checker](check_pass824.js) enumerates actual simple terminal paths and every elementary crossing exchange for all nonunit adjacent gaps in synthetic hosts. It verifies relative isometry for **every** minimum-cycle crossing pair, plus the fixed-strip ear inequality by actual shortest searches avoiding the other spine sites. Deliberate long fixed stems with shortcuts back through the initial terminal produce eight selected cycles that are not globally isometric, confirming why removing F cannot be skipped. [Receipt](check_pass824.txt). No synthetic host is advertised as a dyadic-free one-defect counterexample; no new Lean proof or complete graph census is asserted.
