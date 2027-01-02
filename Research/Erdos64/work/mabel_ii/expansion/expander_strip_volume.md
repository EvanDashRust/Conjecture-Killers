# An additional power of local volume where short paths use the deleted sites

2 January 2027 UTC. In [a punctured strip](expander_punctured_slabs.md), a long crossing can cost a full extra power of volume when its two ends are actually close in the original graph. We pay only the volume of the strips, even if the connecting paths in the original graph run all over one another. A thin extra cut made on those short paths keeps the component demands separate.

## 1. Statement

Use X, \(B,b,\delta,p\) and the disjoint strips \(W_i=\{a_i\le f_i\le a_i+R\}\) of [the punctured estimate](expander_punctured_slabs.md#1-statement). In particular X is simple, dyadic-free and 2-connected, with \(n\le2N\), \(B\) is any deletion set of b actual sites, and the integer 1-Lipschitz heights need hold only in \(X-B\). Use also [the joint distance estimate](expander_joint_repair.md#1-statement) at its admitted exponent \(\beta\), with
\[
                          q=1/(1-\beta)\le1+p .
\]
In particular with the [stronger signed theorem](radial_signed_rate.md#1-result) any fixed \(2<q<1+p\) is available.

Suppose there are l strips, each containing a path \(P_i\) in \(X-B\) between two sites \(x_i,y_i\). Fix \(0<\eta<1/3\). Require
\[
 \begin{gathered}
               P_i\subseteq\{a_i+R/3\le f_i\le a_i+2R/3\},\\
                          |f_i(y_i)-f_i(x_i)|\ge\eta R .
 \end{gathered}                                                   \tag{1}
\]
The path need not be short. Use
\[
                 m=\sum_i |W_i|,\qquad
                 L=\sum_i d_X(x_i,y_i).
\]
Let e count original X-low sites in the union of the strips together with the sites there having disconnected incident classes at the short-turn threshold for \(\lfloor R/8\rfloor\) in the punctured estimate. Bounded R may use threshold three. Then
\[
 \boxed{\displaystyle
          lR\ll_{\eta,\beta}
                  L+e+b+m/R^p+m^{1-\beta}(l+b)^\beta .}         \tag{2}
\]
Consequently at \(L+e+b=o(lR)\) one has
\[
         \boxed{\displaystyle m\gtrsim
                       \frac{(lR)^q}{(l+b)^{q-1}}.}            \tag{3}
\]
When \(b=O(l)\) this is \(\Omega(lR^q)\) sites **inside the disjoint strips**. The claim imposes no separate degree bound on B. It does require (1) in the actual deletion. Mere ordinary path length in place of the height difference there is insufficient.

## 2. Two ordinary cuts and one sparse set of additional labels

Assume R sufficiently large and \(L\le lR\), since otherwise (2) is immediate. Put \(r=\lfloor R/8\rfloor\). At both ends of every strip use its intervals of relative heights \([r,2r]\) and \([R-2r,R-r]\). For each use a minimum separator within that closed strip between its two limiting levels. The two applications of [the joint punctured bound](expander_punctured_slabs.md#1-statement) give a total cut count
\[
                      O\big(e+b+m/R^p\big).                    \tag{4}
\]
Indeed \(m^{1-\delta}(b+e)^\delta/R=(m/R^p)^{1-\delta}(b+e)^\delta\), bounded by their sum, and the last term of the punctured estimate costs \(O(b)\). These bounds restore the same B only once for each of the two cost calculations. There is no repeated charge of b for individual strips.

As before, inside each \(X-B\) keep the union of the components meeting surviving middle levels \([2r,R-2r]\) after removing its two cuts, and then restore its cuts, inducing on the retained sites. They are all at relative levels \([r,R-r]\). In particular every \(P_i\) survives in its own ordinary graph \(J_i\). Restore B with the actual edges to the \(J_i\). Before any further step all noncut ordinary sites have their entire X stars. Thus only the sites in (4), B and the original low sites can be low. Do not use edges between the distinct \(J_i\).

Now take any shortest X paths \(Q_i\) from \(x_i\) to \(y_i\). Adjoin their actual vertices and edges, forming a single subgraph H of X. Its order is at most \(m+b+2L\), and its low count is at most \(O(e+b+m/R^p+L)\). No assumption is made that \(Q_i\) stays near \(P_i\) or misses \(P_j\). These paths can join different ordinary components off B, so one cannot yet use the joint distance estimate.

Let Q denote the union of the sites of all \(Q_i\). In each \(W_i\) choose one level in each of the outer ranges
\[
                            [0,r-1],\quad [R-r+1,R]
\]
minimizing the number of Q sites at that level. Put precisely those sites in a set Z. Then
\[
                    |Z|\le \frac{|Q|}{r}\ll L/R=O(l).
\]
This uses the disjointness of the strips and both outer ranges. A cut site in Z does not belong to any \(J_i\). No other vertices of H outside B occur on the chosen levels. Therefore no \(P_i\) can connect to another \(P_j\) in \(H-(B\cup Z)\): to leave its own strip it would have to hit one of those levels. Every path in that deletion remains a real path of \(X-B\) with the original Lipschitz bound.

The l selected pairs are thus in distinct surviving components. In H their distances have sum L. In the deletion each is at least \(\eta R\) by (1). Apply [the joint repair estimate](expander_joint_repair.md#1-statement) with the actual deleted sites \(B\cup Z\). It gives
\[
     \eta l R\ll L+e+b+m/R^p+
                      (m+b+2L)^{1-\beta}(b+l)^\beta .
\]
If \(b\ge lR\) the conclusion is immediate. Otherwise \(m\ge\eta lR\) since the original crossing paths are disjoint within the strips. Therefore the last term is \(O_\eta(m^{1-\beta}(b+l)^\beta)\), proving (2). To get (3), the volume term \(m/R^p\) by itself would give \(m\gtrsim lR^{1+p}\), which suffices since \(q\le 1+p\). Otherwise invert the last term.

## 3. A compact ordinary region after deleting its labels

In a component U of \(X-B\) suppose all sites lie in a set of X-diameter at most D. Take any list of centers in U of pairwise **intrinsic** distances greater than \(2R\). If it has more than one member, then at each center use the ordinary ball of radius R as a strip with the height its distance in U, extended to other components by a constant above R. Take a shortest approach to another center. The portion at distances between \(R/3\) and \(2R/3\) supplies (1), at \(\eta=1/5\) for large R. All selected pairs have original distance at most D, even when that cost is achieved only through B.

One can do this simultaneously on different U, as all these strips are disjoint. Write \(v_0\) for their summed order and l for the number of centers used, omitting components with only one chosen center. Then whenever \(D\le c_0 R\), at a sufficiently small fixed \(c_0>0\),
\[
            \boxed{\displaystyle
                       l\ll (e+b)/R+v_0/R^q+
                                    v_0^{1-\beta}b^\beta/R .}   \tag{5}
\]
Indeed absorb \(lD\) in (2), separate the b and l terms by subadditivity and invert the l term. In particular
\[
                                l\ll 1+b+e/R+v_0/R^q .
\]
Use Young's inequality on the last term of (5). This covers the compact parts of the deletion by balls in the deletion itself, without assigning any hidden traversal through B.

For instance take the order v of a retained [nested block](nested_lower.md#1-physical-statement-and-the-returned-alternative) for n and set \(t=1/\alpha,\ k=v/t\) in that block. At the [local turn threshold](expander_terminal_scars.md#4-application-in-every-large-selected-block-including-all-its-damaged-sites) we have \(e=O(k)\) and one may delete all \(b=O(k)\) marks. At \(R\gg t^{1/q}\) with the ratio diverging, the total l in (5) for compact components is then \(o(k)\), since \(v/R^q=o(k)\) and \(v^{1-\beta}k^\beta/R=k t^{1/q}/R\). A component of diameter exceeding \(2R\) may always choose at least two centers. This is a saving over the original \(t^{1/p}\) scale for the **detours**, without an assumption on the number of ordinary sites losing a neighbor on deletion. The compactness requirement \(D\le c_0 R\) is additional. One can alternatively use (2) on particular disjoint strips with short ambient approaches just for the two selected sites.

[Finite checks](expander_metric_checks.py) exercise 16 examples in which the restored ambient paths initially connect different ordinary strips. They verify the 84 distances and 208 pair separations after the extra cuts. [Receipt](expander_metric_checks.txt). The tests concern the finite geometry, independently of the signed-distance input.
