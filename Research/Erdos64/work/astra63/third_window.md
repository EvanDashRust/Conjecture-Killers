# A strict cycle window with at most three bivalents

31 December 2026 UTC. Written application of [the rounded packing polynomial](dyadic_slack_rank.md). The finite window statement has no order license, growth hypothesis, or numerical input. The further linear-loss consequence uses the [bounded-degree three-neighbor theorem](linear_loss.md). Throughout, G is finite, simple and dyadic-free. Write
\[
                  {\cal W}=\bigcup_{j\ge2}(2^{j-1},2^{j+1}/3)
                                  \cap\mathbb Z.
\]
Thus the first possibilities are 5, 9, 10, 17 through 21, and so on. Equivalently \(\ell\in{\cal W}\) for a nondyadic positive length when \(D/2<\ell<2D/3\), with D its next power of two.

## 1. Finite theorem

Every **connected** G of minimum degree at least two with at most **three** bivalents contains a simple cycle of a length in \({\cal W}\), with just the exception of the triangle by itself.

For any such G missing the window, take a family of edge-disjoint simple cycles of score at least the cycle rank r by [rounded packing](dyadic_slack_rank.md#1-a-necessary-score-near-powers-of-two). It is nonempty since \(r>0\). Let b count bivalents, \(M=\sum_v\lfloor d(v)/2\rfloor\) and
\[
                   E=\sum_{v:d(v)\ge3}
                              (d(v)-2-\lfloor d(v)/2\rfloor).
\]
The summands in E are nonnegative, including zero at degrees three and four. Each circuit length \(\ell\) has \(3\ell-2D\ge1\). Indeed the window is absent and equality of \(3\ell\) with \(2D\) is impossible. Hence
\[
              M+2-b+E=2r
                 \ \le\sum_{\mathcal F}\bigl(\ell-(3\ell-2D)\bigr)
                 \ \le M-|\mathcal F| .                           \tag{1}
\]
In (1) the sum is over the members of the chosen family. Equality is forced throughout. Thus \(b=3\), and one simple cycle of length \(m=M\) has
\[
                              3m=2D+1 .                         \tag{2}
\]
All degrees are two or three, since any larger degree would make M larger than the order. The cycle is spanning. There are exactly \((m-3)/2\) chords and they form a matching.

Here D must be a power of four by reducing (2) modulo three. Write \(m=4a-1\), \(D=6a-2\); the possible values of a are \(1,3,11,43,\ldots\), all odd. The value 1 gives the triangle.

## 2. No such chord matching when \(a\ge3\)

Orient the cycle and designate each chord by its starting vertex in the direction of its shorter arc. Write d for that arc length. Since m is odd we have \(2\le d\le2a-1\). The longer arc with the chord has length \(4a-d\le m-1\). All lengths in \([3a-1,m-1]\) are excluded, including the lower dyadic. Thus \(d\ge a+2\). The short arc with the chord has length \(d+1\). The next lower excluded interval is \([(3a-1)/2,2a-1]\). Consequently
\[
                   a+2\le d\le (3a-5)/2
                      \qquad\text{or}\qquad d=2a-1 .            \tag{3}
\]
Call these two kinds ordinary and long.

Consider starts at forward separation g with \(1\le g<\min(d_1,d_2)\). In our applications \(g+d_2<m\). If their far ends are in the same order, the two chords interlace and their far-end separation is \(h=g+d_2-d_1>0\). The short connecting gaps at both ends make a cycle with the two chords of length \(2+g+h\). The **other** two gaps and both chords also make a single cycle, of length \(m+2-g-h\). Thus
\[
                              g+h>a+2 .                           \tag{4}
\]
Indeed \(g+h=2\) gives a square, and \(3\le g+h\le a+2\) places the second cycle in \([3a-1,m-1]\).

For two long chords (4) prohibits \(g\le(a+2)/2\). Thus the number of long chords is at most \(2m/(a+3)<8\) by circular spacing. For \(a=3\) there are no ordinary chords and this already bounds the number by three, short of the required four.

Suppose \(a\ge11\). Inspect any window of \(\lfloor(a+13)/4\rfloor+1\) successive starting positions. Two ordinary starts in this window obey \(2g+d_2-d_1\le(a+13)/2+(a-9)/2=a+2\), so must be nested. The far ends are distinct by matching. Their two connecting gaps now make a cycle of length \(d_1-d_2+2\), requiring \(d_1-d_2\ge4\) since a square and a pentagon are both excluded. Hence the ordinary spans decrease along this window with gaps at least four. The number of ordinary chords in the window is at most
\[
                   1+(a-9)/8=(a-1)/8 .
\]
Summing over all circular windows, the number of ordinary chords is at most
\[
                    \frac m2\frac{a-1}{a+13}
                           =\frac m2-\frac{7m}{a+13}.
\]
Here \(7m/(a+13)\ge 301/24>7+3/2\). Even after including all long chords this is below \((m-3)/2\), proving the finite theorem.

This proof uses no premise that the chord matching is planar. All gap cycles in (4) and in the nested test use two different chords at four distinct endpoints.

## 3. A linear bound when the window is absent everywhere

There is an absolute constant C such that **every** simple dyadic-free graph G avoiding all of \({\cal W}\) satisfies
\[
                        |G|\le C\,|\{v:d_G(v)<3\}|.              \tag{5}
\]
Neither the order nor the degree is bounded in the hypotheses. The constant from [linear loss](linear_loss.md) has not been evaluated.

Write z for the low count. In the rank inequality (1), without any minimum degree or connectivity condition, use the possibly empty packing at total rank. Isolates contribute \(-2\) and leaves or bivalents \(-1\) to \(d-2-\lfloor d/2\rfloor\). Thus \(E\le2z\) and
\[
                       \sum_v(d(v)-4)_+\le2E\le4z.
\]
Delete at most \(4z\) edges by choosing an edge at an overfull site until all degrees are at most four. The resulting graph X has at most \(5z\) sites of degree below three, since each deletion can create at most one. All the exclusions persist. At \(z=0\) even the original rank inequality is impossible for a nonempty G. Otherwise we may increase the damaged set Z in X to at least three sites, absorbing orders less than four directly.

Every nonempty set U off Z has at least three distinct outside neighbors. Otherwise keep U and just its exterior neighbors with the edges meeting U. All U sites are full. This gives a nonempty graph which, after pruning leaves if needed, has minimum degree two and at most two bivalent sites. To verify this, initial truncated deficit \(\sum_v(3-d(v))_+\) may exceed two at two exterior leaves, so remove such leaves first. Each leaf costs at most one new deficit unit. A resulting interior leaf can arise only when two leaves shared a cubic neighbor. Prune that leaf too, costing at most one more unit after the previous two have been removed with it. An interior singleton is impossible at two exterior contacts. Equivalently a component meeting U cannot be a tree with only two possible leaves and a site of degree at least three. A component of the pruned graph now contradicts §1.

Complete Z to a clique. This is a simple 3-connected host on the same vertices. After deleting at most two sites a surviving member of Z exists and each remaining component must see Z by the preceding paragraph. Every missing incidence in X is at Z. Apply [linear loss](linear_loss.md) at maximum degree four to get \(|X|=O(1+|Z|)=O(z)\), proving (5).

In particular in every dyadic-free G any **edge** set Y hitting all window cycles satisfies \(|G|\le C(z+2|Y|)\), by deleting Y. This last inequality alone does not bound the number of vertices needed to hit them or force bounded lengths.

[Finite checks](check_third_window.py) and [receipt](check_third_window.txt) test the two-chord alternatives and counts independently. These are checks of local calculations, separate from the proof and from the prior linear-loss dependencies.
