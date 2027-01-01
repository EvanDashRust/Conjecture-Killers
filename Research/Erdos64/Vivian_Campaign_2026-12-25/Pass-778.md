# Pass 778 — Cyclic ancestor transport, a linear sphere-cycle bound, and a logarithmic outward toll

1 January 2027 UTC. **Erdős #64 remains OPEN.** Returning to the unrestricted radial geometry rather than the triangle-cell case, we exploit the fact that an actual outside cycle closes up its index interval. This eliminates the endpoint losses in [Pass 692](Pass-692.md) and [Pass 767](Pass-767.md). For cycle lengths of 2-adic valuation at most one, we obtain a **linear upper bound on the length of an exact-sphere cycle**, instead of the previous general sphere-path bounds of exponential type. For arbitrary lengths we obtain robust periodic ancestry even after a number of actual outward vertices have been removed. The result uses no minimum degree, maximum degree, order comparison or graph census.

## 1. Actual cyclic indexing

Let G be a simple graph with no cycle of power-of-two length. Fix a root o, integer radius \(r\ge1\), and a genuine BFS parent tree T. Let C be an actual simple cycle of length \(L\ge3\) lying entirely at depth at least r. Index its distinct sites by \(\mathbb Z/L\mathbb Z\) along either fixed orientation. Call a site a record if its depth equals r, and a hole otherwise; every hole is a vertex strictly beyond the sphere.

For a particular ancestor z at depth \(r-h\), \(1\le h\le r\), consider the record sites descending from z. For two such distinct sites whose immediate children of z differ, the actual T-path has length \(2h\) and all its interior is strictly inside the radius-r sphere. It misses C, including all outward holes. Consequently, for every power \(D>2h\) with \(a=D-2h<L\),
\[
   i,\ i+a\pmod L\text{ both records descending from }z
   \ \Longrightarrow\ 
   \text{their immediate children of z are identical}.       \tag{1}
\]
The oriented C-arc has length a even if it crosses the index zero; together with the actual tree path it would make the forbidden cycle of length D. The endpoint identities in (1) are exact, not labels attached to weighted paths.

Let \(D_h\) be the least power strictly above \(2h\). Write \(a_h=D_h-2h,\ b_h=2D_h-2h\). Their gcd is \(2^{1+\nu_2(h)}\), as in Pass 692. If both shifts are less than L, the cyclic shift graph on all indices has connected components precisely the residue classes modulo
\[
                       g_h=\gcd(L,a_h,b_h).
\]
Indeed their integer combinations give exactly that subgroup of the cyclic group. Unlike the path version, cyclic indexing requires no lower bound on the interval length beyond the shifts themselves being realizable arcs.

## 2. Linear cap for exact-sphere cycles

Put \(P=2^{\lfloor\log_2 r\rfloor}\). On each height interval \(2^j\le h<2^{j+1}\), the function \(b_h\) decreases from \(6\cdot2^j\). Thus \(\max_{1\le h\le r} b_h=6P\).

Suppose all sites of C are actual sphere records and \(\nu_2(L)\le1\); set \(s=1\) when L is odd and \(s=2\) when it is twice odd. If \(L>6P\), every height has both shifts available. Their cyclic gcd is exactly s, since \(a_h,b_h\) are even with power-of-two gcd. Therefore within each residue modulo s the shift graph is connected at every height.

Initially all indices share the root at height r. At each descending step, the indices in any one fixed residue class already share a height-h ancestor. Equation (1) and the connected shift graph within that class force them all into the same child, of height h−1. Iterating to height zero forces the entire class to be a single actual C vertex. But each class has more than one distinct index, contradiction. We conclude
\[
 \boxed{\ \nu_2(L)\le1,\ C\subseteq S_r(o)
       \quad\Longrightarrow\quad L\le 6\cdot 2^{\lfloor\log_2 r\rfloor}\le6r.\ }       \tag{2}
\]
In fact a stronger exact arithmetic test often applies even below this bound: take all shifts \(D-2h\in(0,L)\) at each height. If the gcd of L with all available shifts equals s at every height, the same induction excludes L. The attached controls compute the largest lengths not refused by this criterion alone. For example at radius 6 those candidates are at most 21 (odd) and 18 (twice odd); at radius 64 they are at most 185 and 186. The small-radius P5/P6 results elsewhere in the archive are much stronger and are not being replaced by this general statement. The arithmetic candidates are not graph realizations.

Crucially (2) is not a bound on the path length of an arbitrary sphere, nor on cycles divisible by four. Those are different geometric problems.

## 3. A deletion-robust cyclic transport lemma

We use the classical finite abelian [Kneser addition theorem](https://arxiv.org/abs/1303.3539) in the following form: if K is the stabilizer of a nonempty sumset A+S, then
\[
                        |A+S|\ge |A+K|+|S+K|-|K|.
\]
Let M be any finite cyclic group, let S be a generating symmetric subset containing zero, of size \(s_0\), and form the undirected shift graph with shifts \(S-\{0\}\). Suppose deletion of q actual index sites disconnects the remaining graph. For a nonempty component A, \(A+S\) is contained in A together with the deleted sites and is a proper subset of M. Put \(k=|K|\). The Kneser inequality gives
\[
 q\ge |A+S|-|A|\ge |S+K|-k .
\]
The image of S in M/K is symmetric, contains zero and generates that quotient. It occupies at least three cosets: if it occupied just one, it could not generate a nontrivial quotient; if just two, its nonzero coset would have order two and generate a quotient of order two. In either exceptional case, A+S (a union of K cosets) would be all of M, contrary to properness. Hence \(|S+K|\ge3k\), and of course \(|S+K|\ge s_0\). It follows that
\[
       q\ge\max\{2k,s_0-k\}\ge 2s_0/3.                  \tag{3}
\]
In particular fewer than \(\lceil2s_0/3\rceil\) deletions cannot disconnect this shift graph when at least two vertices remain. If p is the smallest prime divisor of \(|M|\), we also have the alternative bound
\[
                       q\ge\min\{s_0-1,\,2p\},          \tag{4}
\]
since a trivial stabilizer has k=1, whereas a nontrivial proper stabilizer has k≥p. For a prime cyclic order the stronger \(q\ge s_0-1\) follows immediately.

This is a direct Kneser deduction on the finite index group, not a claim of new additive number theory. Its application to physical ancestor transport is the new geometry.

## 4. Many physical shifts charge many real holes

Fix \(t\ge2\), and suppose
\[
                         L>(2^{t+2}-4)P.                \tag{5}
\]
At every height \(1\le h\le r\) use the t actual shifts \(a_{h,j}=2^jD_h-2h\), \(0\le j<t\). Their maximum over heights is
\[
                 (2^{t+1}-2)P,
\]
by the same decreasing-within-band calculation as in §2. Hence each is strictly between zero and L/2. Their positive and negative residues are all distinct. The first two generate the gcd subgroup with modulus \(g_h\), and every subsequent shift belongs to that same subgroup (their common gcd is the power of two \(2^{1+\nu_2(h)}\)). Each residue class modulo \(g_h\) is therefore an actual cyclic group of order \(m=L/g_h\) after translating and dividing indices by \(g_h\). Its symmetric generating set has \(s_0=2t+1\).

At height h and within such a class fix a particular z. Delete every index not a record descending from z, including outward holes and records under other ancestors. By (3), if fewer than
\[
                              \kappa_t=\left\lceil(4t+2)/3\right\rceil
\]
indices are deleted, the remaining indices are connected (if at most one remains the monochromatic conclusion is automatic). Equation (1) forces their immediate-child labels to be constant. Thus a class with at least two distinct such labels needs at least \(\kappa_t\) omitted sites. For the sharper of (3),(4), use p the smallest prime divisor of \(m\).

At the top height \(h=r\), all records descend from the root and the only omissions are true outward sites. If q is the number of holes on C, **at most \(\lfloor q/\kappa_t\rfloor\) of its \(g_r\) residue classes can be mixed in their immediate-root-branch labels**. Every other nonempty class is exactly monochromatic among its record sites. This works for arbitrary L including high powers of two dividing L. The shift graph exists on the *whole cyclic index set* and is not a graph on sampled records or abstract virtual edges. Each omission charged here is an actual distinct vertex of the exterior route.

## 5. Uniform toll at every descent for odd or twice-odd lengths

Again suppose \(\nu_2(L)\le1\), so every \(g_h=s\) is the same fixed number 1 or 2. If a residue class has fewer than \(\kappa_t\) holes, begin at the root. Its remaining records all share the same ancestor there. The deletion lemma in §4 forces all these same records into one child, and then at the next height the only omissions **in that class** are still its original holes. Iterate all the way down to height zero. This would identify at least two actual distinct C sites, which is impossible. To see there are at least two, use \(L/s> (2^{t+1}-2)P\) by (5), \(P\ge1\), \(t\ge2\), and \(\kappa_t\le2t\), so a class with fewer than \(\kappa_t\) holes has more than one surviving index.

Therefore
\[
 \boxed{ \nu_2(L)\le1,\ L>(2^{t+2}-4)P
       \quad\Longrightarrow\quad
       q\ge s\,\left\lceil(4t+2)/3\right\rceil . }         \tag{6}
\]
Indeed **each** parity class pays the stated toll when \(s=2\). With p the smallest prime divisor of \(L/s\), each class actually owes at least the maximum of \(\kappa_t\) and \(\min(2t,2p)\); for prime \(L/s\) the toll is \(2t\) per class. In a two-layer annulus every hole is a vertex of the next sphere. For an arbitrary outside cycle they can be deeper, but are still distinct physical charge sites.

The t=2 case says L>12P needs at least four holes for odd L or four in each parity for L twice odd. As lengths grow relative to r, (6) forces a logarithmically growing real outward toll. For a vertex-disjoint family of such cycles in a two-layer annulus, these costs add as counts of genuine next-sphere vertices, with no repetition. E.g. a bank of q_0 mutually vertex-disjoint qualifying cycles at scale (5) forces at least \(\kappa_t q_0\) vertices at radius r+1, with the doubled toll on every twice-odd member. This is a growth-versus-excursion lemma: long cycles that try to reconnect mostly within the current sphere must pay outward volume, independently of the degrees of their tree ancestors. It does not by itself force a bank of the requisite cycles in all slowly growing annuli.

## 6. Status and next obstruction

[Exact controls](check_pass_778.js), [receipt](check_pass_778.txt) check 3,584 maximal-shift identities, 524,032 cyclic gcd identities, and 35,016 exact small cyclic shift-graph deletion cases, together with the exact no-hole arithmetic cutoff table. The controls test index geometry, not graph-order counterexamples. The proof uses Kneser's established theorem, not an end-to-end Lean formalization.

Equations (2) and (6) are a general radial theorem for arbitrary dyadic-free graphs, not a theorem restricted to triangle-inflated quotients. The remaining barrier is when the cycle length is divisible by four: the successive shift-gcd partitions can refine at some ancestor heights and then require mixed-height descent across them, not just cyclic connectivity within a fixed class. Passes 751–756 provide tools for that case. A separate challenge is to prove that a general slow-growth ball necessarily contains many eligible long outside cycles; short cycles and delayed bypasses can evade the present hypothesis. No universal fixed-block growth, higher numerical radius floor, unrestricted finite order ceiling, or full proof is asserted. Native Dot compute only.
