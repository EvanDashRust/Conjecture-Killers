# Split case for the fixed-edge theorem

Use the [general proof](general_steps.md), with \(C\) of length
\(2h\), and \(X,Y\) the components of \(K-V(C)\) containing \(x,y\)
respectively. Assume there is no pair of paths differing by two.

Each side contacts at least two distinct sites of \(C\). If adjacent
sites in the index graph \(F\) have links to opposite sides,
the two disjoint tails and the two arcs prove the theorem. Hence
every nontrivial component of \(F\) belongs to just one side.
In particular only a possible isolated site \(j\) can be touched
by both. There is a site of \(Y\) untouched by \(X\).

Consider any component \(W\) of \(X-x\). Its contacts on \(C\)
together with \(x\) separate it, so there are at least two.
With three contacts, the tree parity argument in \(W\), using
an arc omitting a site of \(Y\) untouched by \(X\), would enlarge
\(Y\). With two contacts \(p,q\), take \(T\) to consist of \(W\),
the contacts, and the edges within \(W\) and from \(W\) to them.
It has no even cycle, since this would again allow \(Y\) to grow.
Likewise it has no \(p\)–\(q\) path agreeing in parity with their
separation on \(C\). Thus the auxiliary path lemma with exterior
vertex \(x\) gives \(|W|\le2\), with every vertex of \(W\)
adjacent to \(x\).

Consequently each \(X\)-site can be reached from \(x\) in **one
or two** edges internally off the cycle. Make one such choice
at each site. Two \(X\)-sites at cyclic separation two, neither
shared with \(Y\), must have different chosen lengths. Indeed
choose a \(Y\)-site outside their short closed two-edge arc,
possible since at most one \(Y\)-site lies on that arc. Take
the same-direction arcs from the two \(X\)-sites to this \(Y\)-site,
one longer by exactly two. Use a common tail in \(Y\) and the
chosen routes in \(X\). Equal chosen lengths would finish the proof.

## Odd h

Number the cycle so any missing sites are even. The full odd
class must be on the \(Y\) side, since alternating lengths one
and two on this odd number of sites is impossible. All contacts
of \(X\) are therefore even. There are two with equal route
lengths, allowing a new choice of routes. Indeed if there is a
component \(W\) as above, both its contacts can be reached in
two edges. Otherwise all contacts are direct.

The two arcs between those sites have even lengths summing to
\(2\bmod4\). On the one of length divisible by four take an odd
site one step from the midpoint. It is on the \(Y\) side. Its
two segments to the chosen sites differ by two, giving the claim
with the equal-length routes and the same tail in \(Y\).

## Even h

Here \(h\ge4\). Before removing any sites \(F\) is a single
cyclic order. Both ends of the chord must be unavailable and
the two remaining components must each have size at least two.
Indeed if there were only one nontrivial component and at most
one isolate, one side could touch at most one site.

Multiplication of indices by \(h-1\) modulo \(2h\) carries this
cyclic order to the ordinary order since \((h-1)^2\equiv1\bmod
2h\). It negates even indices. By choosing the origin at one
chord end and orienting the cycle, the missing sites are \(0,2h-2b\)
and the \(X\) component is the interval \(1,\ldots,2b-1\) in the
transformed indices, with \(2\le b\le h-2\). Its physical sites are
\[
 h-1,h-3,\ldots,h-(2b-1),\qquad
 2h-2,2h-4,\ldots,2h-2(b-1)
 \pmod {2h}.
\]

* For \(3\le b\le h/2\), the sites \(h-1,h-3,h-5\) lie on the
  \(X\) side. The first and last have equal chosen lengths by
  alternation. The site \(h-2\) lies on the \(Y\) side and is at
  distances one and three from them along this four-edge arc.
* For \(b>h/2\), sites \(1,3,5\) all belong to \(X\) and site
  \(2\) to \(Y\). Again use the first and last sites with equal
  lengths and the intervening \(Y\)-site.
* For \(b=2\) and \(h\ge6\), the \(X\)-sites are \(h-1,h-3,2h-2\). The first
  two have different chosen lengths. By reflecting the cycle via
  \(i\mapsto 2h-4-i\) if necessary, take the lengths \(u,v\)
  at \(h-1,2h-2\) to be different. On the ascending arc of length
  \(h-1\) between them, take the site at distance
  \[
                 k=(h-1+v-u-2)/2
  \]
  from \(h-1\). This is an integer with \(1\le k\le h-4\), so
  the site is on the \(Y\) side. The two routes to it have lengths
  \(u+k\) and \(v+h-1-k\), differing by two.
* For \(h=4\) we must have \(b=2\), with \(X\)-sites \(1,3,6\)
  and \(Y\)-sites \(2,5,7\). Reflect by \(i\mapsto 4-i\bmod 8\)
  if needed to give access length one at \(3\) and two at \(1\).
  Reach \(2\) via \(1,2\), or via \(3,4,0,1,2\), of total lengths
  three and five.

Extend in each case with the same tail in \(Y\). The two sides
are disjoint, and neither tail meets the cycle internally. All
paths used in this argument are simple.
