# How much degree concentration can remain?

Use [linear loss](linear_loss.md) and its written hypotheses.
All dyadics are simple cycles on \(2^j\) physical edges, \(j\ge2\).
Let G be any dyadic-free finite simple subgraph of a finite
3-connected simple graph H. Let n be the order of G and let z
count its sites missing at least one host incidence. Degrees are
measured in G. Fix any integer \(D\ge3\) and put
\[
  Y_D=\{v:d(v)>D\},\qquad B_D=Y_D\cup N_G(Y_D).
\]
Then, for the same constant as in linear loss,
\[
 n\le |Y_D|+C_D(1+z+|B_D\setminus Y_D|).                  \tag{1}
\]
Indeed in \(G-Y_D\) the lost sites are covered by the old ones
and surviving neighbors of removed sites. This counts **sites**.
It follows in particular that in any growing such sequence with
\(z=o(n)\), the closed neighborhood of vertices above each fixed
threshold has positive lower density.

## A path-relative statement without a maximum-degree bound

Let \(m\to\infty\) be the total number of vertices on any
vertex-disjoint family of paths and cycles in G whose shortest
member tends to infinity. A single path or cycle suffices. Suppose
\(z=o(m)\). The following two conditions cannot both hold.

1. The degrees of G are uniformly integrable at the uniform vertex,
   i.e. \(\lim_{K\to\infty}\limsup n^{-1}\sum_{v:d(v)>K}d(v)=0\).
2. For **one fixed** \(D\ge3\) the number \(|B_D|\) is \(O(m)\).

Indeed (1) gives \(n=O(m)\), so the family covers a positive
proportion of all vertices. The no-line argument below rules this
out. In particular (without condition 2) under condition 1 we
must have \(|B_D|/m\to\infty\) for every fixed D, since even
a bounded subsequence would give the contradiction.

For clarity, here is the no-line argument in this setting. Pass to
a subsequential uniform-vertex limit retaining orientations on all
packed objects. By uniform integrability every fixed neighborhood
of an \(o(n)\) set has \(o(n)\) sites, by splitting the degree sum
at a fixed threshold and iterating. This also gives tightness of
fixed-radius balls. Endpoints and lost sites are negligible even
in fixed neighborhoods. The limiting law is unimodular, locally
finite with finite expected degree. It contains a stationary
family of disjoint oriented double rays with positive probability
at the root. It is infinite since bounded components would need a
loss and the host is growing. The whole component is dyadic-free,
has minimum degree three, and has no nonempty finite set behind
at most two sites by host transfer. These assertions use only
local tests at undamaged sites.

Apply the [splitting proof for integrable degrees](integrable_ends.md)
to G with losses included as initial damage. Split disconnected
components individually. The comparison behind a nonprivate
corner of a block holds since an undamaged direction there would
violate connectivity of H after that corner is removed. The other
inputs are the hereditary linear size bound and absolute bivalent
tolerance in the physical expander argument. This gives joint
finite-component cut flags of arbitrarily small expected incident
count in the limit and at most two ends. The rest is precisely
the [unmarked case of the hub proof](one_hub.md#unmarked-components).
With no finite sets behind two vertices, the two-ended case is
excluded by the two- and three-track arguments there. The one-ended
component is 3-connected, so the [integrable no-line theorem](diffuse_unbounded.md)
applies with the joint cut flags. This contradiction proves the claim.
This proof uses no test at the minimum order of a possible
counterexample.

In particular it is impossible even for a single path of growing
order m with \(z=o(m)\) to satisfy the **path-normalized** condition
\[
         \lim_{K\to\infty}\limsup
         \frac1m\sum_{v:d(v)>K}d(v)=0.                       \tag{2}
\]
It implies condition 1 since \(m\le n\), and condition 2 by choosing
K large and fixed. The same exclusion holds for
\(\sum_{d(v)>D}d(v)^p=O(m)\) at any fixed p>1 by tail truncation.
No parity or maximality assumption on the paths is needed.
The normalization in (2) is consequential when \(m=o(n)\).
Uniform integrability at the uniform vertex alone has not been
excluded for sublinear paths.

## Sparse hub exceptions

For a 3-connected H of order n, take G=H−X for a set of
\(o(n)\) **edges** meeting all dyadics. Then \(z\le2|X|\).
Suppose \(H-Y\) is 2-connected for some \(o(n)\) sites Y
and the degrees in H off Y are uniformly integrable on the
n scale. The [hub theorem](one_hub.md) already implies
\(m=o(n)\) for any family in H of the kind above.
By (1), for every fixed D the high-degree closed neighborhood
in G still has size \(\Omega_D(n)\) and hence size \(\omega(m)\).
In particular, if there is just one hub and all other degrees
are bounded by a fixed D, its degree in G is \(\Omega_D(n)\).
For every set U of nonhub sites,
\[
 |U| \le C_D(1+z+|\partial_G^{\rm in} U|),
\]
where the last term counts sites in U with any G neighbor outside,
including the hub. Apply linear loss to G[U]. For example the
numbers \(n_r\) of sites at G-distance at least r from the hub,
including infinite distances, satisfy
\[
        n_{r+1}\le (1-1/C_D)n_r+1+z\qquad(r\ge1)
\]
by charging the layer at distance r. This gives a geometric upper
tail down to the scale \(O_D(1+z)\), without ruling out arbitrarily
deep exceptional parts. A linear-degree hub and the finite cases
remain genuine issues.
