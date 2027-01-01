# A sub-square-root bound for dyadic bands of distances

1 January 2027 UTC. A finite one-dimensional lemma and its use for two independent physical strips. In the [mixed factor argument](mixed_ports.md) it applies in both orders of a matching. No degree or graph-order comparison is involved.

## 1. The distance set

Fix \(4/3\le w<17/12\). Let X be a finite set of real numbers whose positive pairwise distances all belong to
\[
                       \bigcup_{j\in\mathbb Z}[2^j,w2^j].
\]
If the smallest distance is at least one and the largest at most R, \(R\ge1\), then
\[
        |X|\le 3R^\theta,\qquad
                    \theta=\log_2(45/32)<1/2 .                    \tag{1}
\]
The endpoint at \(4/3\) is allowed, with **closed** bands. There is no assumption that X contains an interval.

Let \(\lambda=45/32\). For a nonsingleton let h be the index of the band of its diameter. We prove the stronger bound \(3\lambda^h\). The induction starts at h equal to zero and one.

Scale so the extremes are \(0,1+a\), \(0\le a\le w-1\). Put
\[
                  b=1-w/2,\qquad s=3w/4-1,\qquad
                        w/4=b+s,\quad 0\le s<1/16 .
\]
Points within a of either extreme belong to two outer groups, using the distances from the left and right ends respectively as coordinates. All other points are within \(w/2\) of both extremes. For a group of normalized diameter below \(2^{1-k}\), every nontrivial internal distance is in a band of index at most \(h-k\) on the original scale. We call k the drop, and can use a smaller drop if convenient.

* For \(a\le s\) there are at most five groups of diameter at most s. Indeed besides the two outer groups the remaining positions are in
  \[
               [1+a-w/2,w/4],\quad [1/2,1/2+a]
  \]
  or the reflection of the first interval. This uses the distance restriction at both ends. All drops are five.
* For \(a>s\) all middle points have both end distances in \([1/2,w/2]\). Denote the two outer spans by x,y and the middle span by z when present. Since \(a<1/2\), we have \(x,y\le w/4\). Also \(z\le\min(a,w-1-a)\le(w-1)/2\).
* If \(x+y>a\), the innermost two outer points have distance less than one, hence at most \(w/2\). Thus \(x+y\ge a+b\), and \(x,y\ge b\). Every left coordinate u then satisfies \(u\le a-y\le s\) or \(u\ge a+b-y\ge b\), by the distance to the innermost right point. Each of the two resulting clusters has span at most s. The right side splits the same way. Also \(z\le w-1-a\le2s\). The possible drops are \(5,5,5,5,4\).
* Suppose \(x+y\le a\). If the middle is empty, the two drops are at least 2 and 3 in a suitable order since \(\min(x,y)\le(w-1)/2<1/4\).
* With a middle present, suppose a left and middle point are separated by at most \(w/4\), interchanging left and right if necessary. The middle point is at least \(a+b\), so \(x\ge a-s\) and \(y\le s\). If \(x<1/4\) use drops \(3,3,5\). Otherwise every middle point has distance at most \(w/2-1/4<1/2\) from x, hence at most \(w/4\). This gives \(z\le x+w/4-(a+b)\le s\), so use \(2,5,5\).
* In the remaining case, distances from middle to outer groups are all at least \(1/2\), and are at most \(w/2\) by the bounds at both extremes. Thus \(x+z,y+z\le(w-1)/2\). If \(z\ge1/8\) use drops \(3,4,4\) since \(x,y<1/8\). Otherwise use \(3,3,4\).

For each listed row of drops the sum of \(\lambda^{-k}\) is at most one, by integer arithmetic. We use the recursion for \(h\ge2\). Even a singleton fits its charged \(3\lambda^{h-k}\), since \(3\lambda^{-3}>1\). Nontrivial children have nonnegative index and satisfy the bound by induction. For \(h=0,1\) the spacing estimate gives at most two and three respectively. This proves (1).

## 2. Ordered and reversed visits

Take two disjoint integer intervals of coordinates of span at most R each, with a matching of distinct positions between them. Coordinates on the different intervals need not be comparable. Suppose that for each two links, with endpoint gaps a,b in the two orders, a single true cycle supplies the entire integer interval
\[
                     [\,2v,3v\,],\qquad v=a+b+c,
\]
where \(c\in\{2,4\}\) is fixed. Assume every such interval misses dyadics. Then \(v\in(2^j,(4/3)2^j)\) for some j, since \(2v\) is above the previous dyadic and \(3v\) below the next.

Split the first coordinates into 128 residue classes. On an increasing or decreasing subsequence in the opposite coordinates, all the numbers \(a+b\) are differences of a single coordinate, namely the first plus or minus the second. Each difference is at least 128. Consequently the differences after multiplication by \(32/31\) are in the bands of §1 with \(w=128/93<17/12\). Indeed \(a+b=v-c\ge(31/32)v\). The new span is at most \(3R\).

The bound on the length of each monotone subsequence is at most \(3(3R)^\theta\) for \(R\ge1\). A list of distinct second coordinates has size at most the product of the longest increasing and decreasing lengths, by recording both lengths ending at each position. Thus the whole matching has size
\[
                              \le 2^{12} R^{2\theta}.               \tag{2}
\]
In particular the exponent is strictly below one. Allowing the two values of c in two separate edge classes costs a factor two if the test for each pair **within** a class uses that common value.
