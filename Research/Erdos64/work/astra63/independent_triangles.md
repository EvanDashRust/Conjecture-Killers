# Independent triangle sites amid pentagons

**Written finite proof, 27 December 2026 UTC.** Let a nonempty finite simple
cubic graph have a spanning factor of triangles and pentagons. Call the
designated polygons sites, their vertices sockets and the other edges
seams. Suppose no seam joins two triangle sites, and each triangle site
has three distinct pentagon neighbors. Then there is a simple physical
cycle of length a power of two at least four. The same conclusion holds
when there is just one triangle even if two of its seams lead to the
same pentagon. We give the latter variant at the end.

The proof extends the [spaced-turn argument](pentagon_factor.md). No
minimum-order or girth assumption is used. Work under dyadic avoidance.
A seam within a pentagon gives a square with its three-edge arc. A pair
of seams between two pentagons gives a square or eight-cycle. With the
two turns consecutive take both unit arcs. With one consecutive and one
diagonal take arcs of lengths 4 and 2. With both diagonal take two arcs
of length 3. A triangle has no available internal seam by simplicity.
Thus the quotient \(Q\) of the first assertion is simple. Write \(P\)
for pentagon sites and \(T\) for triangle sites. The degrees are five
and three respectively.

## Cycle prices

At a pentagon call a turn good if its sockets are consecutive and bad
otherwise. Triangle turns are always good. For a simple quotient cycle
of \(h\ge3\) sites let \(a\) count triangles and \(b\) bad pentagon
turns. The number of \(P\)-\(P\) seams is \(\delta=h-2a\ge0\). The
independent arc choices realize

\[
  2h+b+3i+j,\qquad 0\le i\le h-a-b,\quad 0\le j\le a+b.
\]

The \(h\) seams are included. Good pentagons contribute internal prices
1 and 4, bad pentagons 2 and 3, triangles 1 and 2. Each site is visited
once, so all choices give simple physical cycles. If \(a+b\ge2\) the
whole interval
\[
 [2h+b,\ 4h+\delta-b]
\]
is attained. It doubles whenever \(\delta\ge3b\).

We use three consequences.

1. Suppose \(a+b\ge2\) and \(b\le2\). The only possible miss requires
   \(b>0\), \(h\) a power of two and \(\delta=0\), hence strict
   alternation. Indeed if \(b=0\) the interval doubles. Otherwise the
   first dyadic strictly above \(2h\) is at least \(2h+2\), and at most
   \(4h-4\) for nonpower \(h\). For power \(h\) use \(4h\) unless
   \(\delta=0\), since \(\delta\) is then even.
2. If \(b=3\) and \(\delta\ge7\) the interval contains
   \([2h+3,4h+4]\), which contains the first dyadic strictly
   above \(2h+2\).
3. On a pure pentagon cycle, two bad turns always work by rule 1.
   Three work for \(h\ge4\), using 16 for \(4\le h\le6\) and rule 2
   thereafter. One bad turn works for \(h=3,4,6,7\), using 8 for three
   and 16 otherwise by the displayed sum. Every pure pentagon square
   works, since zero bad turns allow 8 and four bad turns allow 16.

## Optimized paths

Choose a longest simple ordered path \(x_0,\ldots,x_m=v\) under the
following two restrictions, breaking ties by fewest bad internal turns.

* Every bad internal turn has a \(P\)-\(P\) seam immediately before it.
* The path segment between successive bad turns has at least seven
  \(P\)-\(P\) seams.

The path has at least one edge. A good exit at \(v\) must lead to an
earlier site other than its predecessor, as an extension at a new site
would be legal. For a pivot \(x_i\) linked to \(v\), \(i\le m-2\), its
forward and backward turns use the link and the path edge toward
\(x_{i+1}\) and \(x_{i-1}\), respectively, the latter only when defined.
At an internal pentagon with a good path turn they cannot both be good,
since two consecutive sockets have no common consecutive neighbor.

Closing the suffix \(x_i,\ldots,v\) via a good exit of \(v\), let \(r\)
count old bad turns strictly inside. Then \(r\le b\le r+1\). For
\(r\ge1\) the cycle has
\[
 \delta\ge 1+7(r-1).
\]
The first old bad turn has a preceding \(P\)-\(P\) seam within the
suffix, and the later gaps are disjoint from that seam. Thus \(r\ge2\)
is impossible. For \(r=2\) use rules 1 and 2, while for \(r\ge3\) we
have \(1+7(r-1)\ge3(r+1)\). For \(r=1\), rule 1 forces \(a=0,b=1\).
So if any old bad turn occurs inside this suffix it is unique, the whole
suffix is pure pentagons and the pivot's forward turn is good.

## A triangle cannot be terminal

If \(v\) is a triangle, both other seams lead to distinct earlier
pentagons \(x_p,x_q\) with \(p<q\le m-2\). Both suffixes have no old
bad turn strictly inside. By rule 1 a miss must either have just the
terminal triangle and no bad turn, or be strictly alternating with a
power-of-two site count and one bad turn. The nested suffixes must be
of the same type. A shorter suffix of the alternating one is still
alternating, since its closing link goes from \(v\) to a pentagon.

In the alternating case the two site counts \(h_1>h_2\) are multiples
of four. The middle cycle on \(x_p,\ldots,x_q,v\) is alternating with
\(h=h_1-h_2+2\ge6\), congruent to two modulo four. At most two turns
are bad, and rule 1 works. In the other case both pivots have good
forward turns. The path turn at \(x_q\) is good, so its backward turn
is bad. The middle cycle has the sole triangle \(v\) and just this one
bad turn, so \(\delta=h-2>0\) and rule 1 works again.

## A pure pentagon tail

We therefore have a pentagon endpoint \(v\). Its two good exits reach
pivots \(p<q\le m-2\). At \(v\) these two exits are diagonal to one
another. If there is any old bad turn let \(s\) be the last such index.

Suppose \(p<s\). The good-exit suffix result gives only pentagons from
\(p\) through \(v\), the unique internal bad turn at \(s\), and a good
forward turn at \(p\). Consider the middle cycle on
\(x_p,\ldots,x_q,v\).

* If \(q<s\), the suffix at \(q\) also gives a good forward turn. Its
  original path turn is good, so the backward turn at \(q\) is bad.
  The middle cycle has exactly two bad turns.
* If \(q>s\), the middle cycle contains \(s\) internally and has at
  least four sites with two or three bad turns.
* If \(q=s\), the backward turn at \(q\) must be good to avoid two bad
  turns. Rotate to \(x_0,\ldots,x_q,v,x_{m-1},\ldots,x_{q+1}\). The
  turns at \(q,v\) are good. All other retained turns are unchanged
  up to reversal. The reversed part has no bad turn, so every remaining
  bad turn keeps its original predecessor and all earlier gaps survive.
  The tie-break is contradicted.

Rule 3 excludes the first two cases. Thus \(p\ge s\) whenever \(s\)
exists. In particular no old bad turn is strictly inside either suffix.

In fact the longer suffix from \(p\) through \(v\) has only pentagons.
Otherwise its miss requires exactly one triangle and a good forward
turn at \(p\). Indeed a bad forward turn would mean \(p\) is a pentagon
and its closing link to \(v\) makes \(\delta>0\), so rule 1 applies.
Two or more triangles also give rule 1. If the sole triangle lies on
\(x_p,\ldots,x_q\), the middle cycle has one triangle and one or two
bad turns with \(\delta=h-2>0\), again impossible. If it lies after
\(q\), the same suffix argument shows that \(q\) has a good forward
turn. Its backward turn is bad, yielding exactly two bad turns in a
pure pentagon middle cycle.

In particular the incoming seam at \(v\) is \(P\)-\(P\). If \(s\)
exists there are at least seven \(P\)-\(P\) seams between \(s\) and
\(v\). To see this, the pure middle cycle has a bad turn at \(v\).
By rule 3 either both pivot turns are good or this is an all-bad
triangle. In the first case the middle has at least five sites, so
\(q-p\ge3\). The backward turn at \(q\) being good forces its forward
turn bad. Its suffix has just one bad turn and hence at least five
sites, giving \(m-q\ge4\). In the second case \(q=p+1\) and the
suffix from \(p\) has exactly one bad turn. It cannot have 3, 4, 6 or
7 sites. Five would give a square on closing the suffix from \(q\).
Thus \(m-p\ge7\) in both cases, entirely in the pure tail.

## Closing the last two exits

A bad extension at \(v\) is now legal. Hence all four exits lead to
distinct earlier pivots, other than the predecessor. A bad exit cannot
reach an index before \(s\) if it exists. For such a suffix with
\(r\ge1\) internal old bad turns we have
\(\delta\ge7r\) from their intervening gaps and the final gap, and
\(r+1\le b\le r+2\). For \(r=1\) use rules 1 and 2, and for \(r\ge2\)
we have \(7r\ge3(r+2)\).

Call the four exits \(A,B,C,D\) in order following the incoming socket,
reversing the cyclic naming if necessary so that \(A\) reaches \(p\)
and \(D\) reaches \(q\). The bad exits \(B,C\) have good forward turns
at their pivots. A bad forward turn would give exactly two bad turns in
the suffix and a \(P\)-\(P\) closing seam, so rule 1 would apply.
The two good exits \(A,D\) give the pure middle cycle considered above.

* If that cycle is not an all-bad triangle, \(A\) has a good forward
  turn. Use the diagonal pair \(A,C\). Both forward turns are good.
  The later pivot is in the pure pentagon tail, is internal with a good
  path turn, and therefore has a bad backward turn. This cycle has two
  bad turns and a \(P\)-\(P\) link at \(A\), giving rule 1.
* Otherwise \(D\) has a bad backward turn. Use the diagonal pair \(B,D\).
  If \(B\) is earlier its forward turn is good, giving two bad turns
  and a \(P\)-\(P\) link at \(D\). If \(D\) is earlier then \(B\) lies
  in the pure tail with a bad backward turn. The new pure middle cycle
  has two or three bad turns, so it too would have to be an all-bad
  triangle. These two distinct triangles share the edge from \(D\)
  to \(v\). Their other edges form a pure pentagon square, impossible
  by rule 3.

This proves the first assertion. The proof needs no case of two
all-diagonal triangles sharing just one site.

## One triangle, allowing a doubled seam

With only one designated triangle, three seams from it to one pentagon
would reach two consecutive sockets there and give a physical square.
Thus the sole possible repeated pair is a double between the triangle
and one pentagon. In this case prescribe the triangle as \(x_0\) and
that pentagon as \(x_1\), using one fixed seam for the first step.
Equivalently delete the other parallel seam in the quotient for the
path argument. A path with this prefix can be extended to at least two
edges by a good exit at \(x_1\), since at most one of its two good exits
uses the deleted seam. All possible endpoints of an optimized path are
therefore full pentagons with distinct neighbors. Only endpoints need
full degree, and the only rotation occurs at \(q=s\ge1\), preserving
the prefix. Every cycle used is on distinct sites with the same prices
as before. The preceding argument applies.

Likewise the pure pentagon proof permits an arbitrary number of missing
sockets at one fixed site, provided it retains at least one seam to a
different pentagon and every other site has all five sockets attached.
Start at that exceptional site. The endpoint is always a full pentagon.
