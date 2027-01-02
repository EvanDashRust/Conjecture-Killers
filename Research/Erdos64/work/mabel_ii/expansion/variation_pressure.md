# At a width witness nearly a full cycle of distinct exits is compulsory

2 January 2027 UTC. The [circumference-scale support](variation_lower.md) measures width and volume together. One can first choose the block by penalizing circumference. Then the **same** induced expanding region has nearly spanning circumference, and large damage is unavoidable in every extension of comparable size. The number of exterior sites in this argument is an actual matching count, not a degree sum.

## 1. Selecting a stable width scale

Take any finite graph G of order n with \(w=1+\operatorname{tw}(G)\ge n^\beta\) for fixed \(\beta>0\). Write \(p(K)\) for circumference. Among 2-connected subgraphs K maximize
\[
                 (1+\operatorname{tw}(K))/p(K)^\theta
\]
at fixed \(0<\theta<\beta/2\), and put \(p=p(K)\), \(h=1+\operatorname{tw}(K)\). A width-attaining block of G is eligible, so \(h\ge w n^{-\theta}\). Every block of polynomial width at least \(h n^{-o(1)}\) in **any** subgraph of G has circumference at least \(p n^{-o(1)}\), by this comparison. In particular p is polynomial by the [one-cycle test](width_cycle.md#1-the-terminal-and-path-assertions).

Use [the induced lower extraction](variation_lower.md#1-extracting-the-physical-region) in K including both U and its 2-connected X. Take induced closures in G on the same sites. The resulting X has order u with
\[
             p n^{-o(1)}\le u\le |U|\le p n^{o(1)},\quad
             \alpha(X)u\ge h n^{-o(1)},\quad
             1+\operatorname{tw}(X)\ge h n^{-o(1)} .             \tag{1}
\]
For the lower order use the circumference comparison on X. The induced closure only increases width and outside vertex expansion. The containing U has intrinsic diameter at most \((p/h)n^{o(1)}\). In particular after deleting any list of at most half the bag size of X, a largest-width block of the remainder still contains a cycle C of length \(m\ge p n^{-o(1)}\). This follows by restoring the deleted sites to all the bags. No lower bound on degree in X was used.

Use a slow diagonal of fixed \(\theta\) tending to zero while choosing the accuracy in the lower extraction sufficiently high compared to \(\theta\). This yields
\[
             h=w n^{-o(1)},\qquad m=u n^{-o(1)},\qquad
                m/\operatorname{diam}_G V(C)\ge w n^{-o(1)}.     \tag{2}
\]
Explicitly at the stage \(\theta\) use a width loss at most \(n^{\theta^2}\) and the same upper bound for the volume and diameter losses. The comparison for the cycle then costs at most \((2 n^{\theta^2})^{1/\theta}\), at most \(n^{2\theta}\) beyond a fixed threshold. This gives the uniform assertion over the deletion lists. The diameter is measured in G **before** those deletions.

## 2. Two actual disjoint-path bills in every extension

Assume G simple and dyadic-free with \(n\le2N\), strict numerical comparison and the additional [uniform all-scale path estimate](radial_uniform_all.md#1-statement-and-order-convention) at \(0<\delta<1\). For **any** m-cycle C in G, take an arbitrary induced J of order v containing C. Write \(D_J\) for the sites of degree below three in J and z for the original count in G. Write \(r_{\rm low}\) for the maximum number of vertex-disjoint paths from C to \(D_J\) in J and \(r_{\rm out}\) for that from C to \(V(G)-V(J)\) in G. Both count endpoints and allow trivial paths when applicable. Put
\[
                    B(m,v)=m (m/v)^{(1-\delta)/\delta}.
\]
Then
\[
            1+r_{\rm low}\gtrsim B(m,v),\qquad
                 1+z+r_{\rm out}\gtrsim B(m,v).                 \tag{3}
\]
Indeed take a minimum vertex cut S for the first demand, allowing removal of ends. Keep all sites reachable from \(V(C)-S\) in \(J-S\), then restore all of S. The induced graph F on those sites contains the **entire original C**, even if the cut hit many C sites. Off S it has no low vertex since those sites keep their whole J stars and miss \(D_J\). Apply the path estimate to C opened at one edge, in the actual 2-connected subgraph C of F, with the order allowance \(v/N\le2\). Thus
\[
                          m\ll v^{1-\delta}(1+|S|)^\delta .
\]
Menger proves the first bound. For the second demand do this in G. A minimum cut has order through m, so after restoring the cut the physical order is at most \(v+m\le 2v\) and of course at most n. The low count is at most \(z+|S|\). The same comparison proves the second bound.

The first paths may stop on the cycle itself. For the second stop on the **first** exterior vertex. In either list one may also trim to the last cycle visit before the terminal. At least half of any nonempty list can be taken with individual order \(O(v/r+1)\) at the respective count r. The exterior list uses different last vertices even at unbounded degrees. Every last edge is a genuine lost incidence of J and its inside ends are different, whether or not these inside ends are internally low. We have not prescribed any pairing between the two lists.

With C as in (2), at **any**
\[
          u\le v\le u^{1+\nu},\qquad 0\le\nu<\delta/(1-\delta),
\]
both counts for an original minimum are at least \(u^{1-\nu(1-\delta)/\delta-o(1)}\). This includes a subpower enlargement of u at \(\nu=0\) by keeping the loss explicit. The corresponding individual order after trimming is at most \(u^{\nu/\delta+o(1)}\). Taking J to be X proves \(d_X\ge u^{1-o(1)}\). For \(w\le u^{1-\epsilon}\) the defect ratio on X is at least \(u^{\epsilon-o(1)}\) by \(\alpha(X)u\le8w\). At \(w=u^{1-o(1)}\) no such power divergence is inferred.

Even when the geometric lower exponent in (1) falls strictly below one half, the selected region necessarily fails every test asking \(d_X=o(u^{1-a})\) at fixed \(a>0\). The same holds in any extension of subpower relative size. These near-volume lower bounds alone do **not** exclude \(d_X=o(u)\).

## 3. A direct price for the large-turn escape

Apply the choice in §1 in the whole 2-connected minimum G, using also [private turns](expander_private_turns.md#1-result) and [summation at separate punctures](expander_separate_turns.md#1-statement) on their inputs. Suppose
\[
                          w\ge(1+\Delta(G)) n^\sigma
\]
for fixed \(\sigma>0\). Then \(m\ge (1+\Delta(G))\operatorname{diam}_G(V(C))\,n^{\sigma/2}\) at large order. Thus there are \(\Omega(m)\) disjoint tests with the protected initial balls in the first cited result. Use its final reduction to a common length \(D\ge n^b\) for some fixed \(b>0\). Consequently there are at least
\[
                   u n^{b-o(1)}
\]
different genuine private open parts charged in G, each with a maximum at least \(n^{b-o(1)}\) at an actual fixed last label. Under [the receiver inputs](shared_rank_colors.md) these give different internal receivers of degree at least \(n^{b-o(1)}\) each. Their charged neighbors are disjoint because they are in different private open parts. Thus for any fixed \(0<b'<b\) we have
\[
            \sum_{\deg_G v\ge n^{b'}}\deg_G v\ge u n^{2b-o(1)},
                              \qquad u\le n^{1-2b+o(1)} .
\]
Here b is obtained for the fixed power margin, without an evaluated value. Each conclusion applies on the corresponding subsequences of the angular comparison. This deduction uses **no premise** that punctured distances are small. Nor does it put the new receivers in X automatically. The cost after (2) is in terms of the physical u, which can exceed w by a power.

The numerical clauses in §§2–3 have different assumptions. The ordinary and one-defect orders have not been identified. At an ordinary cutvertex use the respective conclusions inside one genuine minimum lobe, with its own order and at most one marked joint.

[Controls](variation_pressure_check.py) and [receipt](variation_pressure_check.txt) test restoration through actual cuts, stable-width choices and the rate arithmetic.
