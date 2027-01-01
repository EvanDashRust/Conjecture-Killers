# Pass 818 — Broken Chain: physical gap locks and top-cluster tail debt

**Status: exact first-over geometry and a new finite-additive, order-term-free debt estimate for the remaining large-gap receivers.** Pass 670 used a signed-distance slope and square-root order error in its first-over bound; those quantitative inputs remain qualified by Pass 804. We retain the physical end-strip operation but use the separate finite additive site-deficit comparison. This yields a different inequality, involving the upper price tail beyond the gap instead of an order error. A minimal locking strip also supplies an actual pair of widely separated contacts at a single real boundary site. Applying these facts to the final high-price clusters of the unabsorbed series-ring pieces gives a joint debt on their physical locking strips and contact banks. No universal gap or class-size ceiling is claimed.

## 1. Exact locking geometry at an actual adjacent gap

Let G be a connected finite simple graph, distinct roots s,t, and let a<b be successive attained lengths of actual simple s,t paths. Write g=b−a for the actual gap, P_max for the true longest terminal price. Choose an actual upper-gap witness P=(v_0,...,v_b) from s to t.

For integers p,q≥0 with r=p+q≤a, fix the first p edges and last q edges of P. Delete the r original path vertices before/after the two retained central endpoints x=v_p, y=v_{b−q}, calling the deleted set R. Let X be the actual connected component of G−R containing the central subpath. Every simple x,y path in X, appended to the two fixed strips, is a physical simple s,t path with price exactly r plus its own price. The fixed endpoints are distinct since r≤a<b.

Call (p,q) a **lock** if no s,t path of length ≤a follows both prescribed strips. Equivalently no x,y path in X has price ≤a−r. Every split r=a is a lock (there is at least one central edge), while r=0 is not, because a is attained. For any lock,
\[
                           d_X(x,y)=b-r.
\]
Indeed every extended path must be at least b since there is no attainable integer in (a,b), and the actual central passage on P attains b−r. This is a genuine geodesic of X, not of the ambient graph after ignoring the fixed prefix/suffix.

Choose a lock with **minimum total r**, so 1≤r≤a. If p>0, freeing just the last prescribed prefix edge gives a short path of total price ≤a sharing the other strips, by minimality of r. Its residual path from x^-:=v_{p-1} to y must start at a different neighbor v≠x of x^-; otherwise the original lock was feasible. After this first edge the path lies wholly in X, because it avoids x^- and all deleted strip vertices and finishes at y. Its v-to-y length is at most a−r. Therefore
\[
           \boxed{\operatorname{dist}_X(x,v)\ge
                     \operatorname{dist}_X(x,y)-
                     \operatorname{dist}_X(v,y)\ge g.}         \tag{1}
\]
The two genuine original incidences x^-x and x^-v have retained endpoints at distance at least the original gap g, though their outside site is the same. In particular any shortest x,v path in X closes with those two edges to a real simple cycle of length at least g+2. If q>0 the symmetric conclusion holds at the last deleted suffix site, with a neighbor at retained distance ≥g from y. These are actual physical extra contacts, not a virtual parallel edge or arbitrary long logical strand.

Both one-sided minimum locks (p variable, q=0; and q variable, p=0) also supply their respective physical contact pair by the same releasing-one-edge argument. The conclusions of this section are exact graph geometry for any finite graph, not just a dyadic-free comparison minimum.

## 2. Finite additive price-tail pressure without an order term

Now assume G is dyadic-free and strictly smaller than the one-defect minimum N, as is every nonsingleton series-ring piece. For a locked retained graph X define the *actual terminal deficit*
\[
 k_X=(2-\deg_X x)_++(2-\deg_X y)_+
           +\sum_{v\in X-\{x,y\}}(3-\deg_X v)_+ .
\]
The [finite additive site-deficit comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/site_deficit.md) gives true longest x,y price at least \(2d_X+1-\lfloor3k_X/2\rfloor\). Its finite detour dependencies do not require the disputed positive uniform slope. Extending the attained longest through the fixed strips gives
\[
              \boxed{P_{\max}\ge2b-r+1-\lfloor3k_X/2\rfloor.}    \tag{2}
\]
In particular
\[
     \lfloor3k_X/2\rfloor\ge
                       (b-a)+1-(P_{\max}-b)
\]
since r≤a. Thus a large gap whose upper endpoint is near the true maximum must impose a large retained deficit for **every** lock. For a top gap b=P_max this is at least g+1; if P_max−b≤g/2 it is at least g/2+1. This statement has no term involving w or sqrt(w log w). It is a different tail inequality from the qualified signed first-over estimate in Pass 670, not a purported full repair of that stronger estimate.

Let \(D_G=\sum_v(3-\deg_G v)_+\) be the original actual degree deficit (at most three in a nonsingleton maximal series piece). If B_X is the set of **distinct actual** retained X-sites having a neighbor in the deleted strips and m_X is their total real incident edge count toward the strips, then
\[
                 k_X\le D_G+\min(m_X,3|B_X|).
\]
Each newly deficient site lost an actual incidence; it can contribute at most three units even if arbitrarily high-degree neighbors have been removed. There are at least r−j internal strip edges for j≤2 nonempty strips, so
\[
           m_X\le r+2j+\sum_{v\in R}(\deg_G(v)-3)_+ .
\]
Consequently near-top gaps force actual distinct contact banks, not only incident-edge multiplicity; if G is subcubic they also force long deleted strips. In arbitrary degree the debt can be paid by high-degree exposure, but it cannot disappear in a nominal large order term.

For example when a is small compared to g and P_max−b≤g/2, the left-only and right-only locks with r≤a separately require Ω(g) distinct retained contact sites (D_G bounded). Their original strip sites are disjoint when 2a<b. In a simple C4-free graph two distinct vertices have at most one common neighbor, so these two banks' overlap away from the deleted sites is at most a². If a=o(sqrt(g)), the large banks therefore have separate Ω(g) physical neighborhoods. This is a genuine near-top, low-cutoff gap obstruction without importing the disputed square-root order-charge theorem. It is not a conclusion for arbitrary high-price gaps.

## 3. Apply the debt to all remaining series-ring receivers simultaneously

Use the actual class from Pass 816 with its absorbed complete interval [l,u], signed surplus E=u−2l≥c_A R, width W=u−l, constructed from a bounded ordinary bank of linear size in a thin-ball radius R. Let i range over the remaining unabsorbed physical pieces; each charged menu X_i has at least one consecutive gap greater than W+1. Choose its **last** such large gap in sorted order. Let x_i be the first charged price above that gap and b_i be the maximum charged price. The top cluster from x_i to b_i has every consecutive gap at most W+1. Adding all these clusters to [l,u] in any order gives one actual full consecutive integer interval of global ring cycle lengths, since the initial width W covers all their internal gaps and the width never decreases. Therefore its signed surplus must be strictly negative:
\[
                            \sum_i(2x_i-b_i)>E.                 \tag{3}
\]
This conclusion holds for the chosen top clusters together, not for arbitrary extrema on menus with unabsorbed larger gaps.

In receiver i the uncharged upper-gap price is t_i=x_i−1, and its actual uncharged maximum is p_i=b_i−1. Choose an actual witness path of price t_i, the attained predecessor immediately below its last large gap, and a minimum total lock of length r_i as in §1. It lies entirely in this actual piece of order<N, including the possible exceptional q piece, so (2) applies to its central graph. Thus
\[
                 2x_i-b_i=2t_i-p_i+1
                            \le r_i+\lfloor3k_i/2\rfloor .
\]
Together with (3) this gives the physical joint debt
\[
                 \boxed{\sum_i(r_i+\lfloor3k_i/2\rfloor)>E
                                           \ge c_A R .}         \tag{4}
\]
This is independent of the possibly huge physical orders of the remaining receivers. All locks are on actual original terminal paths in disjoint components of one ring; their strip sites and retained contact banks are disjoint across components. Each minimum lock additionally furnishes at least one of the widely-separated neighbor pairs of (1), for an actual gap of length greater than W.

Let t be the count of unabsorbed pieces; D_G≤3 in every one, so writing B_i for its distinct contact bank and Q_i for excess degree in its deleted strips yields two exact useful charges:
\[
 \begin{split}
      \sum_i(r_i+4.5|B_i|)&>E-4.5t,\\
      2.5\sum_i r_i+1.5\sum_i Q_i&>E-10.5t .
 \end{split}                                                     \tag{5}
\]
The second follows because each strip has at most two nonempty parts, hence \(k_i\le3+r_i+4+Q_i\). These are consequences of the stronger actual degree-deficit bill (4), not assumptions that the receiver has bounded degree.

In particular:
- If the count of receivers is ≥cR, Pass 816 implies a superquadratic order cost in this branch: every such receiver already has a gap Ω(R), so its physical order is at least \(R F_A(R)\), with graph-independent \(F_A(R)\to\infty\). Their disjoint interiors give \(n\ge cR^2F_A(R)\).
- Otherwise the total actual locking lengths plus their distinct contact banks must be Ω(R), by (5) (choose the receiver-count cutoff sufficiently small relative to the known E/R constant). In the subcubic case the second inequality forces a linear total length of the actual locking strips. At arbitrary degree, high-degree sites on the strips may pay instead.

This is a new structural alternative for the large-gap escape after selective absorption. A few receivers cannot supply the necessary negative top-cluster sum while all their physical first-over locks are short and have small boundary. It includes an exceptional receiver carrying q with the same finite degree-deficit charge; no uniform damaged-pole signed slope is imported.

## 4. Limits and next use

The terminal price gap, the actual gap-lock pair distance, and the final top-cluster debt are three different quantities. A large *absolute* gap deep below the maximum is not excluded by (2) alone. Nor does a linear sum of locking lengths or contacts imply that the actual series class length is bounded. The next target is to exploit the widely-separated neighbor contacts in the bridge-free maximal components, or to prove that the minimal locking strips have a cheaper physically legal replacement/decomposition. To resolve the absolute class ceiling, a strict physical descent cannot be replaced by a sublinear order comparison. Even the superquadratic branch stated above is not an absolute ceiling or the other success targets unless the remaining branch is handled as well.

## Controls

[Deterministic physical controls](check_pass818.js) enumerate actual path menus of small synthetic graphs, all minimal locks and fixed-cutoff splits, check central-distance preservation, exact low-degree boundary accounting, and each released-edge far-neighbor path. [Receipt](check_pass818.txt). These are geometry checks in real finite simple fixtures (including wide-gap theta graphs); the fixtures need not be dyadic-free, and do not prove the underlying finite additive detour theorem.
