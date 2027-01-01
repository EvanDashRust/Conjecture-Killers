# Where a minimum can have widely separated sites of a single layer

1 January 2027 UTC. This is a simultaneous, all-root consequence of [the square trace](square_trace.md). The containing cycles can overlap, the roots can differ from test to test, and there is no upper bound on their actual activation times. Only the centers are packed. At a minimum there can be few disjoint witnesses at the square-area scale, giving a further possible lower-side contradiction.

## 1. Scale and test

Use a 2-connected minimum G of order n, ordinary or one-defect. Use the [uniform path exponent](radial_uniform_all.md) \(0<\delta\le1/4\) and the [basis tail](expander_basis_moment.md) with its [uniform inputs](radial_uniform_turn.md#1-parameters-and-statement). Write
\[
                  q=1+1/(1-\delta),\qquad
                \sigma=\delta(q-2)/4>0 .
\]
The assumptions are extra to the local sub-half expansion theorem. In a cutvertex ordinary minimum one can work separately in either lobe.

At integer \(r\ge2\), a site x passes the distance test if there exist sites o,y such that
\[
 d(o,x)=d(o,y)=a,\qquad d(x,y)\ge3r,
 \qquad x,y\text{ are connected on levels at least a from o}.
\]
Every distance in this definition is in G. Neither o nor y is fixed. Then **every** list of t such x at pairwise distances greater than \(6r\) satisfies
\[
                         \boxed{t\ll n/r^{2+\sigma}.}            \tag{1}
\]
In particular the entire set of passing sites lies in that many radius-\(6r\) balls. A list of order \(n/r^{2+o(1)}\) for growing r with exponent loss tending to zero would suffice for a contradiction. This is not inferred merely from the existence of one long path or from the number of fundamental cycles at a root.

## 2. A local part of the square

For each chosen x use a simple high-level x-to-y path together with the return through a shortest-path tree rooted at o. This gives a simple cycle as in [the layer argument](physical_squares.md#4-a-tree-of-thin-layers-at-every-root). Now use the two coordinates
\[
      U(v)=[d(x,v)-r]_0^r,\qquad V(v)=[d(o,v)-a+r]_0^r ,
\]
where brackets clamp between 0 and r. On the high path \(V=r\), on the first r edges down from x one has \(U=0\), on the last r at y one has \(U=r\), and on the remaining bottom passage \(V=0\). There is room for these segments since the meeting depth is at most \(a-3r/2\). Both coordinates are 1-Lipschitz.

Rotate the [recursive trace](square_trace.md#3-a-separated-recursive-arc) to cross from bottom to top. Every event comes from an edge whose U coordinate somewhere lies strictly between 0 and r. Consequently both its vertices are in \(B_{2r}(x)\). Only the cycles **having events** are needed in the parity pairing and every test of consecutive entries of the erased path. We may therefore ignore any basis members missing this ball. In the argument on bad ancestral squares use only the members with events, including on the extensions. When all these have length below r, every edge of the resulting simple path lies in \(B_{3r}(x)\). In particular it does not have to follow the entire high-level connection.

## 3. Total cost

Use one minimum-length binary basis on G for the whole list, selecting separately the sublist representing each real cycle. Basis members of length \(\ell\ge r\) can hit at most \(O(\ell/r)\) different \(B_{2r}(x)\). For at least two hits, take one site per ball in cyclic order and use separation between balls. The total count of tainted tests, up to fixed constants, is at most
\[
             r^{-1}\sum_{\ell\ge r}\ell
                       \ll n r^{-q}\ln^{2q-1}(2r).
\]
A member of length below r can hit only one tested ball. Thus across all remaining x the sum of their squared lengths for members above \(t_0=r^{\delta/2}\) and meeting the tested balls is at most
\[
                  \sum_{\ell>t_0}\ell^2
                 \ll n r^{-2\sigma}\ln^{2q-1}(2r).              \tag{2}
\]
Both estimates are sums over doubling ranges from [the basis tail](expander_basis_moment.md#1-statements), using \(q>2\).

If \(t\ge n/r^{2+\sigma}\) along a sequence with \(r\to\infty\), the first loss is \(o(t)\). The mean in (2) is \(O(r^{2-\sigma}\ln^{2q-1}(2r))\), so all but \(o(t)\) of these x satisfy [the square-trace test](square_trace.md#1-a-square-on-a-physical-cycle) uniformly at \(m=r,\ t_0\) with zero residual, using the restriction in §2. Each contributes a simple path with at least \(c r^{2-\delta/2}/\ln^2(2r)\) sites by (4) there. The different paths are vertex-disjoint by §2. The path estimate, applied **simultaneously in G**, gives
\[
        t r^{2-\delta/2}/\ln^2(2r)\ll n^{1-\delta} t^\delta .
\]
This contradicts the assumed lower bound on t since \(2-\delta/2>(2+\sigma)(1-\delta)\). It proves (1). The same proof starting with \(t\ge c n/r^{2+\sigma}\) at arbitrary fixed \(c>0\) gives a little-o conclusion.

## 4. An all-scale exclusion at almost every site

Fix \(0<\epsilon<\sigma\). For **all but** \(O_\epsilon(n R^{-\epsilon})\) sites x the following holds simultaneously for every integer \(r\ge R\), for every choice of root, and without any degree bound. If x passes the distance test at r, then
\[
                         |B_{6r}(x)|\gg r^{2+\sigma-\epsilon}.   \tag{3}
\]
Indeed at a dyadic r greedily choose a maximal separated list of passing x with \(|B_{6r}(x)|< r^{2+\sigma-\epsilon}\). The radius-\(6r\) balls around this list cover all failed tests at this scale and their summed order is \(O(n r^{-\epsilon})\) by (1). Sum over dyadics starting at the predecessor of R. Passing is monotone toward smaller scales and the volume is monotone toward larger ones, giving (3) with a fixed constant.

Consequently a region of ordinary ball growth through the square-area scale at typical x has no such widely separated contacts in its high-level components at these scales, even for roots far away. This applies to much more than radii where a particular root has an early articulation. A high-level component may still have very many contacts within a small diameter. Moreover there is no general upper bound on the volume of balls at passing sites, so (3) does not by itself make the passing sites rare.
