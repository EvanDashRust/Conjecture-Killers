# Exact cuts in the three exceptional step systems

1 January 2027 UTC. For a finite set S of k different positive integers, let \(c(L)\) be the minimum number of internal sites separating 0 and L on \([0,L]\) with directed steps in S. Put \(c(L)=\infty\) for a direct step. At \(L>\max S\) the value is at most k. These numerical paths certify the [exact third-menu comparison](deficit.md#2-exact-optimum-with-endpoint-constraints). They do not entail using one graph slot more than once.

We give formulas needed for [the exact sparse range](sparse_reach.md). All are proved by exhibiting disjoint paths at each required distance and ruling out one possible first step at the last failure. We write \(d=k-1\).

## 1. A string of multiples and one more step

Suppose \(S=\{u,2u,\ldots,du,v\}\) with \(u\ge2,\ (u,v)=1,\ v\ge2d+2,\ v\ge d(d+1)/2\). Then the last L with \(c(L)<d+1\) is
\[
                  W=\max\{(v-1)u,\ (u-1)v+(d-1)u\}.                         \tag{1}
\]
At the first candidate no representation can use v since its count is a multiple of u. At the second the count of v is at least \(u-1\), so there is no room for a step du. Both exclusions imply a cut of size at most d whenever the target exceeds the largest step. In the stated parameter range the first candidate exceeds both v and du. We use the larger candidate for the lower bound.

Write \(L=iu+jv,\ 0\le i<v\) by reduction modulo v. For \(L>W\) we have \(j\ge1\), and if \(i<d\) then \(j\ge u\).

If \(i\ge d\), use the grid \([0,i]\times[0,j]\), mapping \((x,y)\mapsto xu+yv\). It is injective since \(i<v\). In each of the columns \(x=0,1,\ldots,d-1,i\) install the whole vertical path of j steps. On the bottom row go from zero to each indicated column by its own route: use a direct jump at \(x=1,\ldots,d-1\), the empty path for zero and a d jump then unit horizontal steps to i. They are disjoint after leaving zero. On the top row connect the first d columns to the end by successive d jumps in their own residues, finishing by the remaining positive jump of at most d. The column i ends at the goal already. These give \(d+1\) internally disjoint paths.

If \(i<d,\ j>u\), replace i,j by \(i+v,j-u\). Since \(i+v\ge d(d+1)/2\), we can represent this many units by sizes \(1,\ldots,d\), using every one at least once. We have v too, so [the ordering result](sparse_reach.md#2-representations-with-all-steps) applies. This case alone uses that result here.

Finally for \(i<d,\ j=u\), we have \(L=(v+i)u\). Reach the end by d paths visiting the separate residue classes modulo d of the **internal** multiples of u in order, each time using jumps from u through du. A further path uses v, then i copies of u and then \(u-1\) copies of v. It has no internal multiple of u by coprimality. This proves (1).

## 2. A full arithmetic progression

Let \(S=\{a,a+h,\ldots,a+dh=m\}\), \(h>0,\ (m,h)=1,\ d\ge2\). Suppose \(m>2dh\) and \(m\ge 8d\). Put
\[
              N=\left\lfloor\frac{m+d-2}{d}\right\rfloor .
\]
Then the last failure is
\[
                             W=Na+(d-1)h.                                 \tag{2}
\]
Indeed the N-step representation uses a total upward index \(d-1\) from a, hence no m step. Any other number of steps is congruent to N modulo h by coprimality. At \(N-h\) steps or fewer even the summed maximum is below W: the downward index at N, \(dN-(d-1)\), is less than m. At \(N+h\) steps or more the summed minimum exceeds W since \(a>d-1\). Thus m is impossible on any path and we may delete the other d initial choices. Here \(W>m\).

For \(L>W\), choose \(j\in[d,m+d-1]\) with \(jh\equiv-L\bmod m\), and write
\[
                     n=(L+jh)/m,\qquad r=dn-j,\qquad L=na+rh .
\]
If \(r\ge d\), use n steps indexed downwards from m. Choose any common sequence of \(n-2\) indices between 0 and d totaling \(j-d\), possible by \(d\le j\le d(n-1)\). Begin the \(d+1\) paths with all distinct indices s from 0 to d, and finish with \(d-s\). Internal points at the same step are distinct, and between successive steps the smallest possible increase across the paths is at least \(m-2dh>0\). Thus the paths are disjoint internally.

Suppose \(r<d\). Necessarily \(n>N\), giving \(dn\ge m+d-1\). Hence
\[
              j=m+e,\qquad 0\le r,e\le d-1,\qquad r+e\ge d-1.
\]
A second representation is \(L=zm-eh,\ z=n-h\ge3\), since \(L>W\) and \(W>3m\). Use two families.

* At the lower end take \(r+1\) paths of n steps from a upwards. The first and last upward indices are \(s,r-s\) for \(0\le s\le r\), with all middle indices zero.
* Write \(c=d-1-r\), so \(0\le c\le e\). At the upper end take \(c+1\) paths of z steps from m downwards. Use first and last downward indices \(j',c-j'\), \(0\le j'\le c\), and total middle deficit \(e-c\) in one fixed middle position.

Within either family distinct first indices and the same separation argument as above give disjoint interiors. An internal price on a lower path after i steps is \(im-h(id-s)\). On an upper path after l steps it is \(lm-hw\) for some \(w\in[0,e]\). Equality would require \(id-s\equiv w\bmod m\). The lower internal deficits range from \(d-r\) through
\[
                            (n-1)d=m+e+r-d <m+d.
\]
If the deficit equals w then \(i=1\) since \(w<d\), and equality of prices would give \(l=1\). But at the first upper step \(w\le c<d-r\). If the deficit equals \(m+w\), then \(i=n-1\) since \((n-2)d<m\). Equality would give \(l=i-h=z-1\). Now \(w\ge e-c\) by the upper final-index bound, while the lower penultimate deficit is at most \(m+e-c-1\). Again impossible. This proves (2) with all paths disjoint and no restriction on the residue of L.

## 3. Five steps from two basic prices

Take \(\gcd(u,v)=1,\ 5\le u<v\) and
\[
                    S=\{u,v,2u,u+v,2v\}.
\]
The last failure is
\[
                             W=uv+v-u .                                   \tag{3}
\]
At this target every representation in basic units has exactly \(v-1\) copies of u and one of v by reduction modulo v. Thus no \(2v\) step can occur. Delete the other four first steps.

For \(L>W\), write \(L=iu+jv,\ 0\le i<v\). Necessarily \(j\ge2\). If \(i\ge2\), use the injective grid \([0,i]\times[0,j]\) with right, up, double right, double up and diagonal \((1,1)\) steps. On the bottom and right boundary together use the two paths visiting alternate internal sites, skipping the corner if necessary by a diagonal. Each jump is a legal one- or two-site advance on that boundary. Similarly take two on the left and top boundaries. A fifth goes diagonally from the start to \((1,1)\), stays strictly internal up to \((i-1,j-1)\), and ends by another diagonal.

For \(i\le1\), one has \(j\ge u\). If \(j\ge u+2\), use the grid for \(i+v,j-u\) instead when \(j-u<u\), now injective since its second dimension is below u. If \(j-u\ge u\), both new coordinates are at least four, sufficient for all five types together, giving the ordering test. For \(j=u\) only \(i=1\) can occur. It remains to handle these pairs:
\[
                       (0,u+1),\quad(1,u),\quad(1,u+1).
\]

On a strip from \((0,0)\) to \((n,1)\), \(n\ge4\), use three paths whose internal first coordinates are strictly between 0 and n.

1. Go diagonally to \((1,1)\), then along odd top positions and finish at the target.
2. Go to \((2,0)\), then along every bottom position through \((n-1,0)\), and finish with a diagonal.
3. Go to \((1,0)\), then diagonally to \((2,1)\), then along even top positions and finish at the target.

Their interiors are disjoint. At \((0,u+1)\) use this strip with \(n=v\) in the alternate representation \((v,1)\). It misses all internal multiples of v, which give two more paths by taking alternate multiples to \((u+1)v\). At \((1,u)\) interchange the roles of u,v and use the strip \((1,u)\) itself together with the pure multiples to \((v+1)u\).

At \((1,u+1)\) take all three paths on the vertical version of this strip with width \(u+1\) in the v direction, so their internal v counts lie in \([1,u]\) and their u counts in \([0,1]\). In the other representation \((v+1,1)\) use **two** paths on the horizontal strip. Begin by going to \((1,0),(2,0)\) respectively. The first continues to \((3,0)\) and then \((3,1)\), the second directly to \((2,1)\). Continue in separate parities on the top row and finish. Their internal u counts are in \([1,v]\) and their v counts are either zero or one. An equality of prices across strips would require the difference of the u counts to be 0 or v. At 0 the common u count is one. The horizontal v count there is zero whereas the vertical count is positive. At v the horizontal point must have u count v and v count one. The vertical v count would have to be \(u+1\), impossible. Each strip alone is injective as well. This proves (3).

[Finite checks](check_models.py) and [receipt](check_models.txt) exercise the stated path constructions, the corresponding missing first steps, jump ordering with repeated sizes, the model comparison in [sparse reach](sparse_reach.md) and the [dense strip](dense_reach.md). All disjointness tests compare literal intermediate integers.
