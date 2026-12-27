# Three reflections exclude linearly many large returns

**Lemma.** On an integer line take distinct positions \(x_1<\dots<x_h\) in \([0,Cn]\), for fixed C and \(n\to\infty\). At each take a nonempty set \(A_i\) of positive integers with
\[
       b_i=\max A_i\le Cn,\qquad |A_i|\ge b_i/2-o(n)
\]
uniformly in i. Assume for every \(i<j\)
\[
                (A_i+A_j+x_j-x_i)\cap\{4,8,16,\ldots\}
                    =\varnothing .                              \tag{1}
\]
Then for every fixed \(\epsilon>0\), only \(o(n)\) positions have \(b_i\ge\epsilon n\).

This strengthens the [tail counting method](rail_tail.md) at a macroscopic scale in two ways. The density requirement is on the entire price set, with a vanishing relative error at this scale. The positions need not be consecutive or even. We use physical price units in (1).

## Truncating at a suitable upper endpoint

Suppose linearly many maxima are at least \(\epsilon n\). We can keep linearly many positions and truncate each set at some \(r_i\in A_i\) of order \(\Omega(n)\) so that every integer suffix of \([1,r_i]\) of length t contains at least \(t/2-o(n)\) retained prices, uniformly in i,t.

Indeed take the maximum of \(2|A_i\cap[1,u]|-u\) for integer \(0\le u\le b_i\). If for some fixed \(\delta>0\) linearly many of these maxima are at least \(\delta n\) along a subsequence, use only these positions and stop at a maximizing u. It is occupied, is at least \(\delta n\), and subtracting a prefix gives at least half in every suffix. Otherwise remove \(o(n)\) exceptional positions by diagonal choice, leaving the maxima of this function uniformly \(o(n)\). Use \(r_i=b_i\) and the assumed total count. We keep the notation \(A_i\) for the retained sets.

There are a power P of order \(\Theta(n)\) and a constant \(c>0\) such that on a further subsequence linearly many positions have
\[
                       P-o(n)\le r_i\le 2P-cn .                    \tag{2}
\]
For detail, group by dyadic floor, with only a bounded number of possible floors on this scale. In a linear class of floor R, either linearly many values stay at least \(cn\) below \(2R\) for some c, or linearly many are within \(o(n)\) of \(2R\). Take \(P=R\) or \(P=2R\) respectively. Keep a linear subfamily in an interval of positions of length at most \(\min(cn/4,P/4)\).

## Almost complementary sets

For any \(i<k\) in this family define
\[
                  B_i=A_i-x_i,\qquad C_k=2P-A_k-x_k.
\]
They are disjoint by (1). The two ambient intervals are \([1-x_i,r_i-x_i]\) and \([2P-r_k-x_k,2P-1-x_k]\). Their overlap, if nonempty, is from \(2P-r_k-x_k\) to \(r_i-x_i\), by (2) and the span choice. It corresponds to a suffix of the same length in the two original intervals, reversing the second. Thus all but \(o(n)\) integers there belong to exactly one of \(B_i,C_k\), uniformly for every pair. An integer \(P-x_u\) for \(i<u<k\) lies in this overlap except possibly when one of its two distances in position from the endpoints is \(o(n)\). Indeed the two tested unshifted positions are \(P-(x_u-x_i)\) and \(P-(x_k-x_u)\), both positive, and at most the respective maxima away from that uniform end error.

### Three centers, with no density theorem needed

Fix the first and last indices i,k in this subfamily. Write h for an integral \(o(n)\) upper bound on the end error in (2), increased by one. Color **all integers** w in the interior interval \([x_i+h,x_k-h]\) by the bit
\[
                            f(w)=1_{B_i}(P-w).
\]
For a center \(r=x_j\) from the middle half of the subfamily, we claim that
\[
                         f(r-d)\ne f(r+d)                         \tag{3}
\]
for all but \(o(n)\) positive integers d keeping both arguments in this interval.

Discard \(d<h\). The pair i,j at \(P-(r-d)\) shows that the left color is complementary to membership there in \(C_j\), apart from \(o(n)\) choices of d. All these test points lie in the specified overlaps by the same endpoint bounds as above, which only require integer positions. But
\[
               P-(r-d)\in C_j
                 \quad\Longleftrightarrow\quad P-(r+d)\in B_j
\]
since \(r=x_j\). The pairs j,k and i,k at \(P-(r+d)\) show that this last membership equals the right color outside \(o(n)\) exceptions. This proves (3) with uniform error per center.

The central positions have distance \(\Omega(n)\) from the two ends by integrality and the number of earlier and later positions. Keep linearly many central positions in a common shorter interval of length less than half this guaranteed distance. For any three different retained positions \(r,s,t\), the three integers
\[
                       r+s-t,\quad r+t-s,\quad s+t-r
\]
are distinct and in the coloring interval. Their three pairwise midpoints are exactly \(r,s,t\), so (3) would need three different colors. Each fixed center r has \(o(n)\) exceptional distances \(d=|s-t|\), each costing \(O(n)\) choices of the other two centers. The same count applies at s and t. Only \(o(n^3)\) triples can have any exception. This contradicts the number of triples available and proves the lemma.

## Using actual caps

Suppose a layer has an entering and a leaving pair of sites, with two fixed disjoint tracks between the pairs of combined cost t. Include two joining edges to the next layer. A return can run via a private crossing with menu A, attached from the tracks by two paths of total cost c, each joining its track at just one point. Let d be the sum of the track distances to those points from the entering ends. The cap menus on the two sides are \(A+c+d\) and \(A+c+t-d\). These are alternatives, never required together in one layer. For distinct layers i before j use the leaving cap of i, the entering cap of j and all intermediate tracks. Use \(F_{i+1}=F_i+t_i+2\). The resulting total is
\[
          (A_i+c_i)+(A_j+c_j)+(F_j+d_j)-(F_i+d_i).
\]
The positions \(F_i+d_i\) increase strictly. Thus (1) applies when each such choice lifts to a simple cycle. If \(c_i=O(1)\), the shift in each menu does not affect the half-density hypothesis. The identity is why there is no unknown parity correction in the progression count.
