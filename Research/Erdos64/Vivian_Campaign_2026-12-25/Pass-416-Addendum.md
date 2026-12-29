# Pass 416 addendum — bounded menus of difference gcd one or two suffice for a distinct-pair projection

29 December 2026 UTC. This addresses a specific open local issue in [Mabel's new bounded all-pairs patches](https://github.com/EvanDashRust/Conjecture-Killers/blob/431c4edf0f9dc1fc10ef8372031bdcc284381cd1/Research/Erdos64/work/astra63/weak_all_pairs.md): a patch menu may have difference gcd one or two without containing a power or a weak doubling interval. A dense collection of **distinct** label pairs carrying bounded such menus nevertheless forces a dyadic circuit.

## Theorem

Fix an integer H. Let Y be a set of actual labels in a finite simple physical graph. A private route support joins two distinct labels and admits a nonconstant finite menu \(A\subseteq[1,H]\cap\mathbb Z\) of actual simple through lengths, with difference gcd \(g(A)\in\{1,2\}\). Every realization stays inside that support, with open interior disjoint from Y and all other supports. One may count different supports with the same pair of labels, but for the conclusion count each pair only once.

There is a constant C_H, independent of |Y| and graph order, such that a dyadic-free graph has at most \(C_H |Y|\) distinct represented pairs. No assumption on actual minimum degree, packing maximality or relative price gap is needed. If the menu bound applies to only chosen alternatives, no unchosen lengths are required.

## Step 1. Sum of one finite menu

Let a=min A, b=max A, g=g(A), and \(B=(A-a)/g\). Thus B contains 0 and \(M=(b-a)/g\ge1\) and has gcd one. Every residue r modulo M is attained by a nonnegative sum of members of B: the set of attainable residues is a submonoid of the finite cyclic group and hence a subgroup, and gcd one means the entire group. Choose a path with at most M−1 summands to each residue, by taking a shortest path in its finite directed residue graph. For the zero residue take the empty sum. Write v_r for the chosen nonnegative sum and k_r for its number of summands. Define
\[
                 V=\max_r v_r,\qquad E=\max_r(Mk_r-v_r).
\]
Both lie in \([0,M(M-1)]\).

For any integer x with \(V\le x\le sM-E\), choose residue r=x mod M. Write x=v_r+jM with j≥0. Then
\[
                     k_r+j=(x+Mk_r-v_r)/M\le s.
\]
Pad the representation with zeros from B. Hence the s-fold genuine independent sum of A includes a progression
\[
                   [sa+gV,\;sb-gE]_g                         \tag{1}
\]
whenever the endpoints are in order. This is a finite exact Frobenius-type argument. It works even if A misses all powers or has several odd factors in its individual prices, because only its **difference** gcd is used for the progression. For g=2 and even s, the progression consists entirely of even lengths.

## Step 2. A balanced complete subdivision supplies variable total route count

Choose an even K≥4, depending only on A, so large that
\[
 (b-a)K\ge 2a+g(V+E),\qquad
 (4b-2a)K\ge g(E+2V),\qquad
 K\ge V+E+1.
\]
This is possible since b>a. Suppose a simple label projection has every edge carrying exactly the same menu A on a fixed private support. If it contains a balanced subdivision of a complete graph on 4K sites, with every branch path of length \(\tau\ge1\) in projected edges, then for every even k between K and 4K the subdivision contains a simple circuit of s=τk projected edges. It lifts to a **real simple physical cycle** at all independent route selections, since different branches have disjoint interiors, labels are actual, and all supports avoid the other labels.

Its physical length progression (1) is
\[
                  I_k=[a\tau k+gV,\;b\tau k-gE]_g.
\]
All these progressions have the same residue zero modulo g because k is even and g is one or two. For consecutive even k their next lower and previous upper differ by
\[
       2a\tau-(b-a)\tau k+g(V+E)\le 0 .
\]
They therefore overlap in the common arithmetic progression, including at all subdivision lengths τ, even if τ is arbitrarily large. The first lower endpoint and last upper endpoint cover a factor of at least two:
\[
        b\tau(4K)-gE\ge 2(a\tau K+gV).
\]
The union contains a dyadic of size at least four, since the common progression is step one or even step two. It belongs to one of the I_k and lifts to an actual simple physical cycle. We never assume the same circuit realizes prices from the progressions of two different k.

By the [balanced-clique subdivision theorem of Luan, Tang, Wang and Yang](https://arxiv.org/abs/2204.12012), for each fixed complete graph size there is an absolute average-degree threshold for such a balanced subdivision. Thus the density of a simple projection with one uniform A is bounded by a constant depending only on A. For all menus contained in [1,H], take a single representative for each label pair, partition by exact chosen A (at most 2^H possible sets), and apply this result to each class. This proves the theorem. The constants from that published theorem are not evaluated.

## Step 3. Alternative choices in a bounded patch

Suppose instead each private patch off Y meets at most three distinct labels of Y, and for each pair of those labels it admits a through menu of the above kind avoiding the third label. Only one route per patch will be used. Form the **simple availability graph** on Y: put an edge when at least one patch supplies the pair.

For any subset Y' and its induced availability graph, greedily choose a pair and one supporting patch, then remove all pairs supported by that chosen patch. At most three different pairs are removed per chosen patch. Continuing gives a simple subgraph with at least one-third of the original pair count and a private support for every edge. Thus every induced availability graph has at most \(3 C_H |Y'|\) edges. In particular the availability graph is \(\lceil6 C_H\rceil\)-degenerate (averaging and iterative vertex removal).

Consequently there are only O_H(|Y|) **distinct supported triples**: they are triangles of this availability graph, and in a degeneracy order each triangle is counted at its first vertex by a pair of later neighbors. The same argument extends to any fixed maximum size of patch label set, with that many possible pair choices charged per support, and counts all possible supported label cliques. It is not an assumption that the three routes through a single patch can be used simultaneously.

This is an explicit density restriction for fixed bounded all-pairs patches when their actual passage menus, including the chosen end spokes, are uniformly bounded in **absolute** price. It does not follow from a bound on the translated difference menu alone if actual spoke lows are unbounded. For finitely many pattern types with bounded end lows, the maximum absolute menu value can be taken as H.

## Step 4. Remaining multiplicity obstruction

The theorem does not bound the number of supports with identical boundary labels. In fact arbitrary parallel multiplicity is possible from the finite-menu assumptions alone. Between two labels take arbitrarily many private supports, each made of internally disjoint bare paths of lengths 5 and 7. A support offers \(A=\{5,7\}\), with difference gcd two. Every simple cycle in their union uses two of the original disjoint paths and has length 10, 12 or 14, all non-dyadic. This is a genuine ordinary graph with bivalent internal vertices, **not** a minimum-degree-three obstruction. It shows why counting each repeated pair as another edge of a dense simple graph would be invalid.

For actual patches whose disjoint interiors have their full logical stars and whose entire boundary is their stated label set, the pin/minimum comparison does control repeated identical boundary sets: three private copies with identical boundary labels and distinct actual spokes have a union plus those labels of minimum degree at least three. This argument applies only if the retained actual body is smaller than N and the full allowed expansion preserves every required degree. Without those conditions the comparison does not apply to leaf-block subpaths. Indeed Mabel's stronger component-count argument already handles genuine full-star components. The principal remaining case for the enlarged-patch program is repeated boundary configurations with incomplete stars, shared joints or expensive spokes. We have not claimed a bound on the number of patches from gcd one or two alone.

## Verification

[Independent arithmetic controls](Pass416AddendumControl.js) test every nonconstant subset of prices through 12 having difference gcd at most two (7,883 menus), verifying exact iterated sumsets at 10,815,670 interval positions and 55,181 subdivision-length overlap instances. [Receipt](Pass416AddendumControl.json). These checks are not a replay of the balanced clique theorem, nor a new Lean certification. The argument provides a new bridge from Mabel's all-pairs patch result to a dense-label obstruction. It does not yield an absolute vertex ceiling.
