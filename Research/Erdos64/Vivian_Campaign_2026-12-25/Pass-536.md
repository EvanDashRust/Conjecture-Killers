# Pass 536 — Rank-seven extension rigidity at weights 4, 8 and 16

30 December 2026 UTC. Computer-assisted extension of Mabel's [rank-six bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/649c3541ab68a35bbda54ba155d5049001fdc378/Research/Erdos64/work/astra63/rank_six.md) and [its equality classification](https://github.com/EvanDashRust/Conjecture-Killers/blob/649c3541ab68a35bbda54ba155d5049001fdc378/Research/Erdos64/work/astra63/rank_six_equality.md). The new finite tests concern rank-six **even** spaces, not the seven-dimensional space with odd words in rank_six §2. We distinguish ordinary nonzero words from inclusion-minimal words. The strong negative controls in Mabel's [primitive subspaces](https://github.com/EvanDashRust/Conjecture-Killers/blob/649c3541ab68a35bbda54ba155d5049001fdc378/Research/Erdos64/work/astra63/primitive_cycle_subspaces.md) show why local binary tests are not a general dyadic cycle proof.

## 1. Results

The following are for arbitrary binary linear codes, with physical Hamming weights and all words even.

1. Dimension at least seven and length at most 22 forces a word of weight 4, 8 or 16.
2. A seven-dimensional code of length at most 23 avoiding those three weights must have exactly 23 distinct nonzero coordinate forms.
3. An eight-dimensional code of length at most 24 avoiding those weights must have exactly 24 distinct nonzero coordinate forms, and no three of them sum to zero.
4. More generally if an even code has rank r>=8, length at most r+16 and avoids the weights, it has length exactly r+16 and the binary matroid of its coordinate forms has no circuit of size at most r-5. In fact each dependency has size at least r-4. For r>=11, the code is impossible.

There is also a separate **minimal-word** extension test. Suppose the space of words supported in a distinguished 21-coordinate block is exactly an even six-space L with no word of 4, 8 or 16. It is one of five types defined below. Suppose a projected minimal word outside the block has weight d in {1,2,4}. Assume its lift has even total weight. Then there is an inclusion-minimal word of weight 4, 8 or 16, except that for d=1 or 2 it may instead have weight 2. The latter is impossible in a full cycle space of a simple graph. For d=3 the exact exceptional coset menus are listed in the receipt. The same minimal-word conclusion at d=0 holds for a **one-dimensional even extension on the original coordinates**, taking a nonzero coset of L.

These are finite rank or restricted-block statements. The unrestricted large-rank case does not follow merely by repeatedly shortening a code of length about 3r, and a nonminimal even word of dyadic weight may be disconnected.

## 2. Reduce to five equality types

Let L be six-dimensional, even, length at most 21, and contain no word of 4, 8 or 16. The rank-six theorem requires exactly 21 nonzero coordinates. The equality analysis gives a nondegenerate quadratic form q(x)=|x|/2 modulo two, with polar form B.

For the negative Gauss sum case (28 singular words), the equality proof constructs a multiset M of three distinct nonzero vectors summing to zero: the excess singular weights contribute t_x copies, where |x|=12+4t_x, and the other members are the nonsingular coordinate forms, represented via B. The absence of 16 and distinctness of M imply t_x=0. Hence M is the set of three nonzero vectors of an anisotropic plane. For a singular nonzero y its coordinate multiplicity is \(\#\{x\in M:B(y,x)=1\}/2\). A nonsingular y occurs once exactly when in M. Each coordinate is the function \(B(y,\cdot)\).

In coordinates on six bits we can take
\[
                    q(x)=x_1x_2+x_1+x_2+x_3x_4+x_5x_6,
\]
with polar form the direct sum of three hyperbolic pairings. There are 120 possible M, enumerated directly below. They all give equivalent codes up to a linear basis change and coordinate permutation. Indeed an anisotropic plane is determined up to isometry by two basis vectors of q-value one paired by one. Its nondegenerate orthogonal complement has dimension four and positive Gauss sum, so is an orthogonal sum of two split hyperbolic planes, by the same splitting argument as the equality proof. Hence an isometry of the anisotropic planes extends by an isometry of their complements.

For the positive Gauss sum case use the equality proof's pair model (even subsets of eight points modulo complementation). Each coordinate is the form paired with a two-element subset ij. For nonzero multiplicities:

* Type P0: pair multiplicities \(a_i+a_j-1\), where the eight a_i consist of one zero and seven ones.
* Types P1,P2,P3: \(a_i+a_j\), with nonzero parts respectively (3), (2,1), (1,1,1), and the remaining parts zero.

All coordinate types are fixed up to permuting points. They give 21 coordinates. For explicit six-bit generator columns take the six even subsets \(\{i,7\}\), i=0,...,5, as a basis (point 6 omitted). At column ij its bit for basis k is one if exactly one of k and 7 is in the pair. The negative model and these four positive types are the five types used here. Each of their 63 nonzero word weights avoids 4,8,16, checked in the controls. We rely on the written rank-six classification for its exhaustiveness, not the numerical check alone.

## 3. A finite coset ledger for extensions

For one type choose any code basis and perform binary Gaussian elimination. Reduce a support vector to its 15 nonpivot coordinates after eliminating the six pivot positions. This gives a syndrome labelling the 32768 cosets of L. Because every L-word is even, parity is invariant and is the parity of the reduced syndrome. There are 16384 cosets of each parity.

A coset y+L contains a word of weight w exactly when some w-subset has its syndrome. For ordinary weight coverage at d=1 and d=2, enumerate subset sizes (3,7,15) and (2,6,14), respectively. Every syndrome of the required parity occurs, for each of all 120 negative realizations and four positive types. This enumerates only three subset sizes per shift, not an assumed weight distribution.

For the minimal-word ledger, a support F is inclusion-minimal within its coset exactly when F contains no nonempty L-word. One direction follows by removing such a word. In the other direction the binary difference of a smaller member of the same coset is a nonempty L-word contained in F. The empty support is the only minimal representative of the zero coset. Compute the masks of attainable minimal weights for each syndrome by enumerating all 2^21 subsets, discarding any containing a nonzero L-word. This is done for the five types, with negative equivalence justified above. The receipt tabulates the types and the exceptional cosets. In particular:

* d=0: every nonzero even coset has a minimal weight 4,8,16 (zero coset irrelevant to an independent extension on the same coordinates).
* d=1: exactly 21 odd cosets miss those targets after the shift. They are precisely the distinct cosets of the 21 singleton supports, since L has minimum weight at least six and the direct checked missing menus all contain weight one. Their lift has minimal weight two.
* d=2: only the zero coset misses the target shifts, and its lift has minimal weight two.
* d=4: all even cosets hit, including zero.

For d=3 the missing nonzero odd coset counts for negative, P0, P1, P2, P3 are respectively 7,1,1,161,1. Their exact minimal weight menus are recorded in the test. We do not round this into an unrestricted block-combination assertion; for example the singleton menu {3} in the repeated-form theta type can genuinely obstruct a sum of several such menus.

To use the test with a larger space C, require the subspace supported in the block to be **exactly** L. If the outside projected word is minimal nonzero, every proper nonzero support subset of a chosen lift would either project to zero, giving a nonzero L-word inside the chosen block part, or project to the entire same outside word, contradicting the inclusion-minimal coset choice. Thus the lift is truly minimal in C. The same reasoning holds when C extends L by just one independent word on the old coordinates. This proves the minimal-word claims with the weight-two exceptions. It is a finite rigidity result about a whole specified kernel, not arbitrary small subspaces that may omit untested words.

## 4. Shortening propagation for ordinary words

Shortening at a nonzero coordinate f means restricting the space to the kernel of f and deleting all coordinates zero on that kernel. It reduces rank by one. It deletes at least one physical coordinate, and deletes at least two if f had a repeated coordinate form. No weights of surviving words change.

If an even seven-space on at most 22 coordinates avoids all three targets, shorten at any nonzero coordinate. The rank-six result forces the shortened code to have exactly 21 nonzero coordinates. Therefore the original had exactly 22, and the extension is obtained by one lift with a one at the deleted coordinate and an odd coset part. Its shifted ordinary menu must hit a target by §3, contradiction. This proves claim 1, including larger dimensions by restriction.

A seven-space of length at most 23 avoiding the targets now must have exactly 23 nonzero coordinates. If a form repeats, shorten on it, removing at least two coordinates. The surviving six-space must have exactly 21 nonzero coordinates, so exactly two were deleted and the lift has both one. Its coset part is even. The d=2 ordinary coverage gives a contradiction. Thus its forms are distinct (claim 2).

For an eight-space at length at most 24, claim 1 after shortening rules out widths below 24 or a repeated form. A zero column could be deleted without decreasing rank, so no zero either. If three different forms sum to zero, shortening on one makes the other two repeat as nonzero forms in a seven-space on at most 23 coordinates, contrary to claim 2. This proves claim 3.

For rank r>=8 at length <=r+16, shortening on r-8 independent coordinate forms leaves dimension eight. Such forms can be selected since the coordinate forms span the dual. At least r-8 coordinates are deleted; claim 3 requires exactly 24 nonzero survivors. Thus the original width was r+16 and any such shortening deletes exactly r-8 coordinates.

Suppose there is a circuit of s coordinate forms with \(3\le s\le r-5\), i.e. a minimal nonempty linear dependence. Select s-3 of these forms for shortening. The remaining three restrict to a rank-two triple summing to zero. Extend the selected forms by additional independent coordinate forms to a total of r-8 in such a way that their span misses the remaining two independent directions. This is possible by extending a basis that includes those two directions and picking the required number from its other entries; at least eight directions are left after shortening. The resulting eight-space then has three distinct nonzero forms summing to zero, contrary to claim 3. Circuits of size one or two (zero/repeated forms) are likewise impossible: extend a basis including the repeated nonzero form and shorten on it, deleting more than r-8 coordinates when r>8; for r=8 use claim 3 directly. Zero forms have already been excluded by the exact length. This proves the asserted coordinate-matroid girth >=r-4.

In particular a rank-eleven example would have length 27, and its binary dual code has dimension 16 and minimum distance at least seven (a nonzero dual word is exactly a dependence of columns). Disjoint Hamming balls of radius three must obey
\[
          2^{16}\left(1+27+\binom{27}{2}+\binom{27}{3}\right)
                  \le 2^{27}.
\]
The term in parentheses is 3304>2048. Contradiction. Shortening any r>=11 code to dimension eleven and length at most 27 proves claim 4. The Hamming estimate is an elementary packing of balls; no classification of length-23 or length-24 codes was used.

## 5. Physical graph consequence and its limitation

Let G be simple, let r be the dimension of the even-cardinality subspace of its full cycle space, and let e be its edge count. If r>=7 and e<=r+16, some physical even support has weight 4,8,16. Indeed in a space avoiding these weights we have exact e=r+16 by shortening. There are no zero columns. For r=7 all forms distinct, hence every nonisolated vertex has degree at least three by the parity relation on its incident forms. The full cycle rank is either r or r+1, so the number of nonisolated vertices is at least e-(r+1)+1=16. Degree sum would give 46>=48, impossible. For r>=8 the same parity relation gives min positive degree at least r-4 (there are no smaller coordinate dependencies). There are still at least 16 nonisolated vertices. Therefore \(2(r+16)\ge16(r-4)\), impossible for r>=8. The argument applies to a subgraph at its own physical rank.

For triangle-free graphs avoiding squares and octagons, a support of weight 4 or 8 would be a dyadic cycle or contain a square. If the graph also avoids 16-cycles, every resulting weight-16 support splits into edge-disjoint simple cycles with lengths (5,11), (6,10), (7,9), or (5,5,6). In the bipartite case only (6,10) is possible. This is a new finite local restriction on the whole cycle space. It does **not** mistake the disconnected support for a dyadic cycle. The minimal block-lift test of §3 does supply a genuine single circuit when the projected word and block kernel conditions hold.

In particular an even code of rank comparable to its length cannot evade all weights by simply repeating the rank-six extremal block and extending it through a small even projection, subject to the stated kernel requirement. But the asymptotic length restriction here is additive r+16, not the cubic density e=3r-3 for unbounded r. The primitive-subspace constructions demonstrate why rank alone does not bridge that gap. The controls and receipt independently account for all required small syndromes and the five minimal coset ledgers. This is a computer-assisted finite obstruction, not an unrestricted proof or a new Lean verification.
