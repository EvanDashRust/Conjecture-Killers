# A two-defect packing inequality with smaller factors

29 December 2026 UTC. This combines the [two-loss incidence packing](incidence_packing.md) and the [all-degree product estimate](capacity_product.md), with their **different** order comparisons kept separate. Here we use the former order license.

Let A be branches and B middles in a bipartite subgraph of a finite simple dyadic-free graph. Omit isolated vertices. Write \(a=|A|,\ b=|B|\), and M for the minimum order in the [two-defect class](two_defect_hubs.md), allowing infinity. Assume
\[
                         \min(a,\lfloor(2b+2)/3\rfloor)<M .
\]
At each middle allow the following local incidence words.

| Degree d | Basic words | Exceptional words |
|---|---|---|
| \(1,2,3\) | even | odd |
| \(d\ge4\) | weight one | weight zero or two |

Write \(L(d),J(d)\) for the two counts. Set \(R(d)=d+1\) for odd d and \(R(d)=d+2\) for positive even d. Then
\[
 \boxed{\displaystyle
       \frac{\prod_{x\in A} R(d_x)}{\prod_{y\in B}L(d_y)}
       \ \ge\
       1+\sum_{x\in A}(R(d_x)-d_x-1)
           +\sum_{y\in B}\frac{J(d_y)}{L(d_y)} .}                \tag{1}
\]
In particular a branch of degree four or five now has factor six. The original tag version uses eight at either degree.

## Orthogonal functions

At each branch choose independent random masks, with the following local law on d bits. For odd d choose the empty mask with probability \(1/(d+1)\), otherwise a uniform mask of weight \((d+1)/2\). For positive even d use this construction at \(d+1\), then erase the dummy coordinate. Each bit is fair and the bits are pairwise independent within each branch, by direct sampling. The empty mask has probability \(1/R(d)\).

In the real inner product space of functions on one mask's support with expectation inner product, the constant one and all single-bit signs \((-1)^{S_i}\) are orthonormal. Extend these to an orthonormal basis and call the added functions the auxiliary ones. At the empty outcome their squared values sum to \(R(d)-d-1\), by applying Parseval to the indicator of that outcome and subtracting the original \(d+1\) squared values.

For a global incidence word X let \(\chi_X=(-1)^{\langle X,S\rangle}\), with all masked incidences counted. Use the following functions on the product space.

* Include \(\chi_X\) for every basic word and every word having one exceptional middle and otherwise basic entries.
* For each basic X and any single branch, include \(\chi_X f\) for every auxiliary function f there.

These functions have norm one. At identical X the different choices are orthogonal by the local basis and independence. For different words X,Y, let r count their exceptional middle entries and c their auxiliary factors, with multiplicity. Thus \(r+c\le2\). Look at the incidence difference in bits. A branch hit by one or two differences, without a factor there, makes the inner product zero. At a branch with one auxiliary factor a single difference does the same by orthogonality to its sign.

If neither cancellation applies, the active branches have total deficit at most c: a branch with one factor and nonzero difference starts at degree at least two, and with two factors at degree at least one. At each basic-basic middle the difference has weight zero or two. With one exceptional entry it has weight one or three, and with two it may be zero, two or four. Drop one incidence at weight one or three, and two at weight four. This loses at most r incidences, leaving the total deficit on the **originally active** branches at most \(c+r\le2\). None became isolated. Pairing through the retained middles now contradicts [the physical two-loss test](incidence_packing.md#the-projection-and-its-budget). In detail the projection is nonempty, simple by square exclusion and dyadic-free by lifting every cycle at twice its length. It has at most \(\min(a,\lfloor(2b+2)/3\rfloor)\) sites. A possible leaf consumes both deficit units and can be pruned to leave a nonempty graph with at most one bivalent.

This proves orthogonality. At the all-empty outcome every character equals one. Bessel's inequality on its indicator bounds the sum of all squared function values there by \(\prod R(d_x)\). Divide by \(\prod L(d_y)\) to get (1). This proof uses the positivity of a finite real inner product; no assertion about simultaneous physical choices among these functions is involved.
