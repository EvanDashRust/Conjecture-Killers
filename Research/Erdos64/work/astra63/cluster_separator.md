# A long gap among clustered attachments forces a strict detour

This finite argument allows arbitrarily slow sublinear errors in
the number of feet. It uses the [separator](distant_rails.md)
and [strict margin](geodesic_margin.md) with their indicated inputs.

Take finite connected F with a set T of incidences (u,x), where
u is a vertex of F and x a coordinate in [0,n], including 0,n.
Allow several coordinates on a site and up to Δ sites per
coordinate. Work along n→∞ with degree bound Δ. Assume

* F is dyadic-free inside a 3-connected host H. Its connected subgraphs
  pass the [site estimate](site_deficit.md) for all terminal pairs,
  **including F**.
* There are o(n) incidences. Except for O(n^(1−δ)) other sites
  with fixed δ>0, every site missing an H incidence in F carries
  a coordinate.
* For (u,x),(w,y) with **different coordinates**, every simple
  u–w path in F has length p with

      |x−y|/2 − o(n) ≤ p ≤ |x−y| + o(n).                       (1)

  These errors are uniform. Use length zero for u=w.
  No comparison between sites of the same coordinate is required.

Then consecutive occupied coordinates have gaps o(n). This also
applies to finite graphs inside an infinite host if they embed
in finite hosts with the indicated losses and comparisons.

## One separator per short group of contacts

Suppose x<y at a gap S≥cn with fixed c>0. Choose one site at each
and a shortest path P between them in F. Write d,b for their
distance and maximum. There are o(n) deficient sites in F. By (1)
and the site estimate,

    d = S/2 + o(n),      b = 2d + o(n).

Take J the middle half of P. **All sites with coordinates** have distance at least
d/4−o(n) from J. For a coordinate ≤x use the distance bound from
the site at y less the P distance to that end, and for one ≥y
use the other end.

Group the incidences by intervals of width cn/100, splitting each
into at most Δ lists so that a list has no repeated coordinate.
In each list there
cannot be two vertex-disjoint paths from different listed sites to J.
Trim each at the first hit and join along J. This gives a simple
path between them of length at least d/2−o(n), contradicting (1).
By Menger a set X of O_(c,Δ)(1) vertices hits **all** paths from the
listed sites to J, allowing the deletion of terminals. Use the union of
one separator per list.

## Keeping the middle with polynomially few losses

Delete X. Take a consecutive interval J' of J avoiding X of length
Ω_(c,Δ)(n). Let U be its component after deletion. No site in U carries
a coordinate. Thus in F[U] at most O_(c,Δ)(1+n^(1−δ)) sites lose incidences of H.

Form F' from F[U] and the entire path P, adding only P edges
outside F[U]. It is connected, with only O_(c,Δ)(1+n^(1−δ))
lost sites **off P**. It has the same geodesic P and terminal
maximum ≤b. Take I the middle half of J'. Put r=⌈n^(4/5)⌉.
Omit r P vertices immediately on each side of I, leaving P
intervals A,I,B in order.

Use the [distant-rails bound](distant_rails.md) in F' before
cleaning, with its additive cost for marks off P. Between
the P prefix and suffix at each omitted gap we get a separator
of size O_(c,Δ)(n^(4/5)+1+n^(1−δ)), since their distance is at
least r and b=O(n). Marks on P outside U have no role in this
count. Let Y be the union of the two separators, X and the
omitted vertices. In F delete Y, restoring deleted sites in
A,I,B only with their own interval edges.

The component of I now misses A and B. Indeed an offending
connection gives a segment with tips in I and another retained
interval, missing all retained intervals internally. It cannot
touch a restored vertex or an omitted vertex. Since it begins in
U and avoids X, it lies in F[U] and was cut in F'. The component
of I is contained in U even with restorations since I⊆U.
Every lost site here was a loss in F[U], is restored or is
adjacent to Y. Thus this whole middle section has at most
O_(c,Δ)(n^(4/5)+1+n^(1−δ)) losses.

In the remainder separate A and B if necessary. Use a separator
from A to B in the **original F**, of size o(n) by the same
distant-rails bound with all original losses. Apply it only
to the remainder, again restoring interval vertices with their
interval edges. No path remains between A and B by the same
segment test. Keep just their components. The total number of
losses here is o(n), since every boundary of the middle component
in F was paid at Y or its neighbors. This additional separation
does not increase losses inside the middle component.

## Summing three physical paths

Each interval is still a geodesic in its own component.
Use the strict margin on the middle interval. Its maximum is
at least (2+γ)|I| for some fixed γ>0, with lengths in edges.
On the other components the site estimate gives maxima summing
to at least 2(|A|+|B|)−o(n). The three passages concatenate
along the original omitted gaps with no repeated site. Their
sum with the gaps is at least 2d+γ|I|−o(n), contradicting
b=2d+o(n). The strict margin was used only in a part with a
genuine power saving on losses.
