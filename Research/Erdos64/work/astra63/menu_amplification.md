# Amplifying dense local menus into an exact interval

All intervals here consist of **all integers** between their endpoints.
The elementary argument works for different menus and different scales.
For the graph application the menus must be independently usable in
one simple path or cycle.

## Integer lemma

Let \(A_1,\ldots,A_r\) be finite nonempty sets of integers. Put
\(a_i=\min A_i,\ b_i=\max A_i,\ w_i=b_i-a_i\). Assume that
\(w_i\le B\), \(B\ge1\), and, for a fixed \(F\ge1\), each menu of
positive width contains a consecutive pair and has
\(|A_i|\ge w_i/F\). Let
\[
       J=1+\lceil16F\log(B+1)\rceil .
\]
There is a set E of at most J indices so that the sumset contains
an interval
\[
       [\,\textstyle\sum_i a_i+u,\ \sum_i b_i-v\,],
       \qquad u,v\ge0,\qquad u+v\le\sum_{i\in E} w_i.       \tag{1}
\]
In particular the total loss is at most the sum of the J largest
widths, and at most JB. If there are at least J positive-width
menus one can reserve the J widest of them for E. One can also use
the trivial option of taking E to contain every positive-width
index when there are fewer than J.

Start with a singleton interval and add menus in any order.
Let h denote the current interval's width, so it has \(h+1\)
integers. If \(w_i\le h+1\) then just the two endpoints of the
new menu suffice to give the entire extended interval. Otherwise
choose two elements at distance t with
\[
                   (h+1)/(8F)\le t\le h+1 .
\]
For \(h+1\le8F\) use the consecutive pair. Otherwise partition
\([a_i,b_i]\) into bins of \(h+1\) consecutive integers, the last
possibly shorter. Their number is at most \(3w_i/(h+1)\), so
one contains at least \((h+1)/(3F)\) elements. Its two extreme
elements suffice, since \((h+1)/(3F)-1\ge(h+1)/(8F)\).

The two translates overlap or abut. The interval size increases
by a factor at least \(1+1/(8F)\) whenever \(w_i>h+1\). This can
happen at most J times since once the size reaches B every
remaining menu extends fully. Indeed
\(\log(1+1/(8F))\ge1/(16F)\).
Each such partial addition sacrifices at most \(w_i\) in the sum
of the two endpoint losses. The same growth factor holds for a
fully added menu of positive width as long as the size is at most
\(8F\), but need not hold later for a small menu.

For the reservation assertion process first J positive-width menus
**of largest widths**, in nonincreasing order. If one is added
fully then every remaining width fits. Otherwise the J partial
additions suffice. More generally the same proof gives a prescribed
reserve of J positive-width menus whenever these menus have width at least
the largest width outside the reserve. Arbitrary smaller menus
cannot in general serve as a prescribed reserve for larger ones.

## Serial application at the one-defect minimum

Use N as in terminal_comparison.md, allowing infinity. For each i
take a finite connected simple dyadic-free graph \(F_i\) of order
**strictly below N**, with distinct specified terminals of degree
at least two in \(F_i\) and all other vertices of degree at least
three there. Let \(A_i\) be all lengths of simple paths between
these terminals, so \(a_i,b_i\) are the physical extrema. There
is no maximum degree or order-to-length assumption. The ambient
graph can be larger than the comparison order. We require that
some fixed route concatenates one independently selected terminal
path from each of these pieces and c additional fixed edges to
give a simple path with fixed ends, or a simple cycle, for every
selection. Disjoint interiors and a simple underlying serial route
with only the prescribed successive contacts in common suffice.
Here c may include compulsory leaf leads after trimming. Nothing
below produces simultaneous passage through pieces known only
to be individually traversable.

By unit_passage.md every \(A_i\) contains a consecutive pair.
By length_growth.md with the rank refinement length_rank.md, for
\(B=\max_i b_i\) we may take
\[
        F(B)=\exp\!\big(C\sqrt{\log(2B)\log\log(4B)}\big)
\]
with an absolute sufficiently large C. Indeed each graph has
at most two low sites, so \(|A_i|+2\) satisfies the lower bound
at \(b_i\). Since \(|A_i|\ge2\), the additive two is absorbed
by doubling the constant factor. Thus \(|A_i|\ge b_i/F(B)\).
The original length_growth.md without the rank refinement also
suffices, with the corresponding larger subpower F.

Write
\[
           d=c+\sum_i a_i,\qquad m=c+\sum_i b_i .
\]
The attainable route lengths contain
\[
 [\,d+u,m-v\,],\qquad
 u+v\le \sum_{\text{J largest}} w_i
       \le O\big(B F(B)\log(2B)\big).                       \tag{2}
\]
In particular if \(m\to\infty\) and \(B\le m^{1-\delta}\) for a
fixed \(\delta>0\), the total loss is \(m^{1-\delta+o(1)}\)
or smaller. This covers subpower maximum piece length
\(B=m^{o(1)}\), with loss \(m^{o(1)}\). It also covers some
nearly linear B, whenever \(BF(B)\log(2B)=o(m)\).
If all the \(b_i\)'s are comparable to B, it suffices to have
\(r/(F(B)\log(2B))\to\infty\) to get loss \(o(\sum_i b_i)\).

## Dyadic consequence under a connector budget

Only here use the computer-assisted detour inputs. By
ordinary_margin.md and full_third.md there is an absolute
\(0<\tau<1\) with
\[
                        b_i\ge(2+\tau)a_i+2 .
\]
Take the convex combination with weight one third on the
multiplicative estimate and two thirds on \(b_i\ge2a_i+3\),
decreasing \(\tau\) if necessary. Consequently
\[
                 m-(2+\tau)d\ge2r-(1+\tau)c .
\]
For example \(c\le r+o(m)\) gives \(d\le m/(2+\tau)+o(m)\).
This includes a serial chain with at most one bridge between
successive pieces and at most two extra end edges. Whenever the
loss in (2) is \(o(m)\), the upper endpoint then exceeds twice
the lower one by a linear amount. After adding any prescribed
integer shift \(s=o(m)\), the shifted interval contains a dyadic
\(D\ge4\) for all sufficiently large m. Thus the original route
has a length \(D-s\). In particular a closed simple route with
these hypotheses contradicts dyadic exclusion by taking \(s=0\).
A fixed disjoint return of length s for an open route works as well.

For a **finite sufficient criterion** independent of asymptotic
notation, it is enough that
\[
 m+s-JB\ \ge\ \max\{4,\,2(d+s+JB)\}.
\]
Indeed (2) includes the full interval from \(d+s+JB\) to
\(m+s-JB\) after translation, and if its lower endpoint is at
most four the interval contains four. Otherwise round the lower
endpoint up to the next power of two. The constants entering F
are not numerically evaluated. The argument does not guarantee
a dyadic for arbitrarily long fixed connectors with no length
budget, or for systems whose total width is concentrated on a
few large pieces.
