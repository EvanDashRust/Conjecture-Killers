# A local expansion lower bound around a prescribed cycle quotient

1 January 2027 UTC. This extends [first-activation growth](radial_uniform_annuli.md) to simultaneous critical directions with no common center, no chosen return paths, no initial sphere and no assumption that one cycle suffices. The price of the smallest actual support is the expansion scale. Its own boundary and those of **all** small supersets have a common lower bound. The ratio used here is the price of a minimum support divided by the dimension of a fixed binary quotient.

## 1. Statement

Take H simple dyadic-free, of order \(n\le2N\), with z sites below degree three. Use \(\delta,p,q,b\) as in [the uniform annulus proof](radial_uniform_annuli.md#1-a-common-cut-choice). Put \(F(x)=x^q/\ln^p(2x)\). Work with a surjective linear map
\[
                   \pi:\mathcal C(H)\longrightarrow\mathbf F_2^h
\]
at any \(h\ge1\). Let m be the least number of physical edges of a subgraph whose cycle space still maps onto that image. The subgraph can be disconnected. Set
\[
           D=m/h,\qquad V=h F(D)=m(D/\ln(2D))^p .
\]
For **every** vertex set S on which the restriction still surjects,
\[
             \boxed{\quad |S|\gg V\qquad\text{or}\qquad
                           z+|\partial_H S|\gg m .\quad}        \tag{1}
\]
Here \(\partial_H S\) is the actual outside vertex boundary; parallel missing incidences to one outside label cost one. There is a version using the number of inside boundary sites instead. No connectedness assumption on H or S is needed for (1).

In particular take the vertex set A of any edge-minimizing support, with isolated vertices omitted. Suppose \(D\) exceeds a sufficiently large fixed constant and \(z\le c m\) for a sufficiently small absolute c. Then \(|A|=\Theta(m)\) and for every set \(A\subseteq S\subseteq V(H)\) of order at most \(c V\),
\[
                    |\partial_H S|\gg m .                       \tag{2}
\]
At orders at most \(K m\) this gives a lower bound of a fixed multiple of \(1/K\) on the boundary-to-volume ratio of **every such superset**. Equivalently any deletion of \(o(m)\) vertices leaves components meeting the remaining sites of A of total order \(\Omega(V)\). This is conditional only on the size and rank of the chosen image and the stated degree-loss assumption. The lower bound does not apply to arbitrary subsets avoiding A.

## 2. Proof

Every edge of a minimizing support is cyclic, since deletion of a bridge leaves its cycle space unchanged. No nonzero cycle vector on that support maps to zero: deletion of one edge of the vector still permits every required preimage, by toggling that vector when needed. Thus the support has rank h, has at most h components, and
\[
                       |A|=m-h+c(A)
\]
where \(c(A)\) denotes its number of edge-containing components in this support.

In any subgraph X of H with surjective image, the [blockwise minimization](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host) gives a representative with cyclic edge count at most
\[
                  C\bigl\{z(X)+u^{1/q}
                                (h\ln(2+u/h))^b\bigr\}
\]
at \(u=|X|\), with \(z(X)\) counting the original low sites in X itself. Deleting its bridges preserves the image of rank h. Its cyclic edge count is therefore at least m by definition. If \(u<c_0 V\), the logarithm is \(O(\ln(2+D))\) since \(V/h=F(D)\). Thus the second term can be made at most \(m/2\) by decreasing \(c_0\).

Take \(X=H[S\cup\partial_H S]\). We have \(z(X)\le z+|\partial_H S|\). Either this pays at least a fixed multiple of m, or \(u\gg V\). In the latter case either \(|S|\gg V\) or \(|\partial_H S|\gg V\gg m\), giving (1). Taking \(X=H[S]\) gives the inside-boundary version. Every superset of A retains the required image, proving (2). For a deletion Z take the union of Z and all components off Z meeting \(A-Z\), apply the inside version and subtract \(|Z|\). The same argument works at any small absolute fraction of m. It needs neither many disjoint individual cycles nor any repetition of the projection cost on each component.

## 3. Annular consequences and all centers at once

Under the assumptions of (2) let \(B_j(A)\) and \(S_j(A)\) denote actual distance neighborhoods and layers of A, including A at level zero. At each j before reaching size \(c V\), \(|S_{j+1}(A)|\gg m\). Consequently
\[
                  |B_L(A)|\gg\min\{V,m(L+1)\}.                 \tag{3}
\]
In particular every fixed volume factor M is reached within \(O(M)\) further layers if D is sufficiently large in terms of M.

Suppose H is also 2-connected. For \(L\ge8\) one has
\[
     \boxed{\quad |B_L(A)|\gg\min\{V,mL^p\}
                         \qquad\text{or}\qquad n\gg m F(L).\quad}       \tag{4}
\]
Indeed before saturation any cut between two consecutive tested distance levels has size \(\Omega(m)\), by restoring the separator and the inside components to retain A. A minimum cut can lie entirely in the indicated band, since every path can be trimmed at its last visit to the smaller neighborhood. Use the successive halved widths and first separator pair with ratio at most sixteen as in [the geometric proof](radial_uniform_annuli.md#2-superquadratic-growth-or-a-larger-global-volume). The first cut gives k disjoint paths with \(k\gtrsim m\); the next cut bounds the low count of the test by \(z+16k=O(k)\). The smaller neighborhood has at most h components since each meets the original support. If many paths have a transition between blocks, the [disconnected-source lemma](radial_uniform_components.md#3-an-omitted-common-core-costs-only-its-number-of-labels) loses at most \(5h\) of their outward components. This is negligible by the assumed sufficiently large D. The remaining parity charges apply in the whole H, with the extra z term absorbed by \(z\le c m\). The two resulting bounds are precisely (4). The numerical doubling comparison does not require a cost for separate copies of sites shared by different centers.

For example choose a shortest simple cycle C with a specified nonzero parity, of length l. Here \(h=1,\ m=l\), by decomposition into simple circuits. Thus (3)–(4) hold with A the entire cycle. **Every** center on C has first activation of that parity at exactly \(\lfloor l/2\rfloor\). The whole cycle is inside the ball of that radius. In a smaller ball, each shortest-path-tree fundamental cycle has length at most \(2(\lfloor l/2\rfloor-1)+1<l\), so the functional vanishes on the whole cycle space there. In particular at radius
\[
                    \lfloor l/2\rfloor+\lceil l/\ln(2l)\rceil
\]
all these centers simultaneously have volume \(\Omega(F(l))\), or \(n\gg l^{q+1}/\ln^{p+q}(2l)\). The same two conclusions already apply to the neighborhood of C of the additional radius alone. An arbitrary long cycle need not be the shortest for any nonzero functional.

## 4. Which weak sides survive

If \(G\) is a globally minimal counterexample and a weak side S has \(|\partial_G S|\le\epsilon|S|\), the comparison (1) is available with z zero in G. Thus for any critical image of cost m retained on S with \(m\gg\epsilon|S|\) in the sense of a sufficiently large absolute multiple, S already has to contain a fixed fraction of the volume V. For example a supposed large minimal-cost support of order \(m\gg h\) cannot have its own low-exposure induced closure of order \(O(m)\). This supplies local pressure in arbitrary regions while keeping its dependence on the ratio \(m/h\). Turning it into an absolute ceiling would require a supply of such low-dimensional images with large cost inside every candidate weak side, or another argument for the exceptional sides.

Run `python -B radial_uniform_support_check.py` with NetworkX for [finite checks](radial_uniform_support_check.py) of minimum supports, first activations around all centers of a shortest witness, and [the simultaneous inner-layer profile](radial_uniform_mergers.md#7-one-bound-across-every-earlier-radius). [Receipt](radial_uniform_support_check.txt). The examples need not be dyadic-free and check no asymptotic constants.
