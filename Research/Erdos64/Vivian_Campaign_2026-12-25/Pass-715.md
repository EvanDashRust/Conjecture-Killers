# Pass 715 — near-complete true chain menus force a dominant exterior block

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 714](Pass-714.md) isolated a genuine geodesic serial chain Q in an exceptionally thin ball, containing many separated subballs; its exterior must travel nearly to the full original radius. We now strengthen its length information to an interval missing only a lower-order amount near both extrema, and prove that for a genuine **one-defect order minimum** the physical exterior must contain a single nonbridge block whose maximum terminal path price is a fixed fraction of the maximum price around the whole Q/exterior ring. This receiver block must itself reach almost to the original ball boundary. This is a reduction of the remote escape obstruction to a dominant physical receiver, not a numerical bound or contradiction.

## 1. The chain's real consecutive interval is nearly its full terminal hull

Retain the actual Q of Pass 714 with real ends s,t on the original root geodesic. Its open interior has all original incidences, no original low vertex, and its order is strictly less than the true one-defect minimum N. Let \(d_Q,p_Q\) be its true terminal minimum and maximum. Recall
$$
           d_Q\ge c_K R^{1-\epsilon}, \qquad
               |B_R(v)|=m\le K R^{1+\epsilon},
$$
where \(0<\epsilon<\delta/32\) suffices for the previous parameter choices. Its whole physical chain lies in an induced smaller ball G=B_j with \(5R/8\le j<3R/4\) and actual boundary count \(O(m/R)\). The original low site and root were marked, so no ordinary constituent block of Q contains an original low site, even at its ports. Its constituent nonbridge blocks have exactly two ports, degree two at each, and all interior sites have degree at least three: higher degree at a port would give a proper smaller one-defect graph. Consecutive bridges cannot meet at an open joint of Q, since that would give an original degree-two site there.

For each nonbridge block \(A_i\) of Q let \(d_i,p_i\) be its actual port-path extrema. Use the precise ordinary-margin, unit passage and linear terminal cardinality statements already assembled in [Mabel's terminal forest, §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_forest_boxes.md#4-intervals-on-the-clean-chains): its translated menu has gcd one, cardinality minus one at least \(\beta p_i\) for absolute \(\beta>0\), and
$$
                     p_i-2d_i\ge1+\nu(p_i+1)                  \tag{1}
$$
for absolute \(\nu>0\). The independent choices in these blocks concatenate along actual joints. Bridge lengths contribute a fixed nonnegative count, at most one more than the number of ordinary blocks. Let \(U_Q=\max(1,\max_i p_i)\). Apply the uneven sumset theorem to these independent menus (widths ≤U_Q and total excess cardinality≥β times total width). The resulting full integer interval in Q's true menu has extrema with deficit at most \(C U_Q\) on each side:
$$
    [A_Q,B_Q],\quad
         d_Q\le A_Q\le d_Q+C U_Q,\quad
         p_Q-C U_Q\le B_Q\le p_Q.                              \tag{2}
$$
Use the standard singleton fallback if the proposed interval is empty; then the whole width is at most twice the stated trimming loss. The interval loss has no dependence on the total number of blocks. In our setting it is small: each constituent maximum is a path in one actual nonbridge block of G. The all-scale theorem of Mabel on G, with order≤m and damage \(O(m/R+1)\), bounds
$$
                         U_Q\le C m/R^\delta
                       =O_K(R^{1+\epsilon-\delta})=o(d_Q).      \tag{3}
$$
The case of a trivial bridge is harmless. In particular the nontrivial interval (2) reaches within \(o(d_Q)\) of **both** true extrema, and by summing (1) and paying the fixed bridge count we obtain
$$
                          p_Q-2d_Q\ge c p_Q-O(1).
$$
This gives a full near-extremal interval in the actual selected chain, not just its positive excess. It is a direct use of the previously written terminal forest interpolation with a new small *relative* maximum block cap.

## 2. The actual exterior is another serial arm

For the remainder of this pass work in a genuine one-defect order minimum H, of order N (the defect-free enlarged minimum is included). This is enough to study Erdős #64 because the existence of any full counterexample would imply such a minimum. It matters that every proper nonbridge block of H is smaller than N; we do not silently apply the comparison to a block larger than N in an unrestricted minimum.

Let \(K=H-\operatorname{int}(Q)\), retaining s,t and only the genuine exterior edges (Q is a multi-block chain and has no direct edge between its ends). Q has full open stars. By ambient 2-connectivity there is a genuine exterior s,t path. All exterior components must contain s or t since these are the only connections to the removed open region, and the exterior path connects them. Thus K is connected. Moreover the actual block-cut tree of K is exactly the chain from s to t, possibly a single block: if a branch hung off this chain at one vertex x and contained neither s nor t off its attachment, deletion of x would separate H as well. This uses ambient 2-connectivity and full physical stars, not the diameter of any quotient. The two arms Q and K together are thus a **ring of real nonbridge blocks and bridges**, with physical identifications at their ports. A choice of one true terminal passage in each constituent block, with all real bridge edges, produces a simple cycle of H going through both arms. Open block supports remain disjoint and consecutive blocks share only their relevant articulation contacts. No statement about independent paths through overlapping general blocks is needed.

Every nonbridge constituent block in both arms is proper in H. All off-port vertices have their full original degrees, except possibly the genuine original defect. If a block has no low interior defect, its two ports must have degree exactly two within the block: if either had higher degree, that block itself would violate the smaller one-defect comparison. The ports start with degree≥2 by 2-connectivity. Hence (1), unit variation, and ordinary cardinality apply to every such ordinary block. There is at most one exceptional nonbridge block if the original bivalent defect is in its interior. If the original defect is an articulation, its degree two forces consecutive bridges there and there is no exceptional interior block. The two global Q ends s,t are not the original defect (marked blocks were excluded in Pass 714). At any ring junction, two consecutive bridges would give an actual degree-two vertex and hence can occur at most once, at the genuine defect. So the ring's total fixed bridge count b is at most one more than its number of nonbridge blocks. This covers all actual interface types, including a port identification with no bridge edge.

## 3. A dominant-price block must occur in the receiver arm

Let \(P=\sum_i p_i\) over all ordinary constituent nonbridge blocks of both arms. Let \(U=\max_i p_i\), and let \(p_e\) be the maximum price of the one possible exceptional block; put \(p_e=d_e=0\) if absent. If present, let \(d_e\) be its minimum. There is at least one ordinary block in Q. Freeze the exceptional block at its actual shortest path and keep all fixed bridges. For the independent ordinary menus define their full cycle-hull extrema
$$
   A=b+d_e+\sum_i d_i,\qquad
   B=b+d_e+\sum_i p_i .
$$
If k is the number of ordinary blocks, \(b\le k+2\) by the bridge count just proved. The ordinary margin (1) gives
$$
                    B-2A\ge \nu P-d_e-2.                      \tag{4}
$$
The ordinary translated menus have gcd one and total excess cardinality at least β times their maximum-price sum and therefore at least β times their total widths. The uneven sumset theorem gives a consecutive set of actual cycle lengths
$$
                         [A+C U,\ B-C U]                      \tag{5}
$$
with integer rounding (absorb constants). If the interval is empty, its hull width is \(O(U)\); by \(p_i\ge2d_i\) the ordinary hull width is at least \(P/2\), so \(P=O(U)\). If nonempty, its upper endpoint minus twice its lower endpoint is at least \(\nu P-d_e-O(U)-2\). If \(P\) were a sufficiently large constant times \(U+d_e+1\), this quantity would be positive, and the actual consecutive interval would contain a power of two ≥4, contradicting dyadic avoidance. Thus in all cases
$$
                           \boxed{P\le C(U+p_e+1).}            \tag{6}
$$
In particular the maximum possible cycle price going through the two arms is
$$
                  P_{\rm cyc}=P+p_e+b
                         \le C'\max(U,p_e,1).
$$
This proves a **dominant physical block price** result: some real constituent nonbridge block has a true maximum port-to-port path price at least \(c P_{\rm cyc}\) once the total is large. The reasoning does not assume a priori that every block is small, does not assign an interval to the exceptional block, and does not infer simultaneous realizability from a list of overlapping maxima. The ring's actual serial geometry proves simultaneous realizability. This is a direct margin-and-interpolation argument in the spirit of the earlier Mabel serial alignment; it is being used here to identify where this particular genuine geodesic chain's exterior cost must reside.

By Pass 714 the exterior arm has an actual path of length \(\Omega(R)\) (indeed every exterior return has a linear detour), so \(P_{\rm cyc}\ge c R\). All Q's own constituent maxima obey \(U_Q=o(R)\) by (3). Therefore the dominant block must be in **K, the genuine exterior receiver**, with
$$
                     \boxed{p_{\rm dom}\ge c R.}               \tag{7}
$$
This cannot be explained solely by a serial concatenation of many small-price exterior blocks, even if that concatenation has large shortest or longest length. Some single physical receiver block must carry a comparable terminal maximum. It may be the exceptional defect block; no generic ordinary margin is assumed for it.

## 4. The dominant receiver block is itself remote

Choose any fixed \(\theta\) with \(\epsilon/\delta<\theta<1\), and put \(w=\lfloor R^\theta\rfloor\). Suppose the whole dominant block were contained inside \(B_{R-w}(v)\). By averaging among the actual root layers \(R-w,\ldots,R-1\), there is a completed ball \(G'=H[B_{j'}(v)]\) containing the whole block and having order ≤m and at most \(1+C m/w\) low sites. Its actual longest port path is a path in a **2-connected physical subgraph of \(G'\)**, because all vertices and edges of its genuine block are present. Thus the all-scale theorem on this damaged actual comparison graph bounds that path length by
$$
                C m^{1-\delta}(1+m/w)^\delta
                     \le C' m/w^\delta
                     =O_K(R^{1+\epsilon-\theta\delta})
                     =o(R).
$$
This contradicts (7). Hence
$$
          \boxed{V(\text{dominant exterior block})
                       \not\subseteq B_{R-R^\theta}(v).}       \tag{8}
$$
This is a statement about actual block location, not just the exterior route that contains it. We have not shown that most of the block lies beyond that depth, that its shortest paths are long, or that it is itself a counterexample. Its port maximum can be large even if its diameter is smaller. A further nonbridge receiver component is not a new independent copy of a smaller true minimum.

There is a corresponding arithmetic target for that same block. Fix any actual passage in each remaining constituent of K other than this dominant block; let their total plus the exterior fixed bridges be f. The independent Q interval (2) implies that no actual terminal length x of the dominant block lies in any of the intervals
$$
                    [D-f-B_Q,\ D-f-A_Q]\quad
                     (D=4,8,16,\ldots).
$$
These are omitted integer bands of width \(B_Q-A_Q=\Omega(p_Q)\) (up to end losses) in its menu, whenever those bands meet its real hull. This does not by itself ensure a band lies between that block's extrema for a given choice of f. To use the information for a contradiction one must force one of its real lengths into such a band or show the exterior dominant block cannot support the required gaps. Different f choices must be realized by true independent passages; replacing the block's menu by its convex interval is not legitimate.

## 5. Verification and frontier

[Deterministic controls](check_pass_715.js), [receipt](check_pass_715.txt) check physical ring cycle decomposition and actual independent block-price sums on small generic rings, and the interval-margin/dominant-price and local power-bound arithmetic. They are not counterexamples, not a dyadic-free search, and not a Lean verification of the ordinary margin or sumset inputs. The genuine exterior block conclusion relies on the one-defect minimum order license, not on an unrestricted comparison of a larger than N block.

The current obstruction is now a genuine positively priced near-complete chain on a geodesic and a **real dominant receiver block reaching the remote radial collar**. It is important not to confuse maximum terminal price with radius. The typical-root polynomial ball floor from Pass 712 remains valid under its hypotheses; none of the present claims forces a fixed-layer percentage growth or improves the numerical radius floor. No unrestricted solution or bound on the maximum receiver block size has been proved.
