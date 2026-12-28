# All scales of excursions from a shortest path

Take a shortest simple path P with d edges in a finite simple dyadic-free graph, \(d\ge1\). Label its sites \(0,\ldots,d\). An excursion joins different sites of P through a nonempty open interior off P. In a family, require private open interiors but allow repeated endpoints. A menu used on an excursion is supported there, and the entire prices of different excursions can be chosen independently whenever the indicated paths make a simple circuit. Use positive integral prices throughout.

Call the span of an excursion g, the distance between its sites on P. Suppose the menu contains the full integer interval
\[
                       [l,2l+a],\qquad a\ge-1 .
\]
Then \(l\ge g\) by geodesicity. With no cap on the lengths, arities or degrees, for every \(b>0\) we have
\[
         \boxed{\quad \#\{g\ge b\}\le30d/b .\quad}               \tag{1}
\]
This extends the short-span test of [Vivian 359](https://github.com/EvanDashRust/Conjecture-Killers/blob/8769bd5140c46fdc2995a0e1a993f2ab73a6c4e5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-359.md). In particular a positive fraction of path positions cannot all require ordinary excursions of diverging span. Below we also treat many contacts attached to a single center. The [tree application](geodesic_tree_bank.md) pays for every contact in a component, not just a single selected pair of its contacts.

## The two overlapping passages

Use the band notation from Pass 359. For one excursion, let \(P_i=l_i+r_i\) be the power immediately below the interval after closing with its spine segment. Allow the lower power two. The strict tests give
\[
                    g_i/2\le r_i\le g_i-1,
       \qquad  P_i/2<l_i,\qquad 3(g_i-r_i)\le P_i .
\]
In particular \(g_i\ge2\). The third inequality uses \(4r_i\ge2g_i\) and \(l_i\ge g_i\).

Let two spans with positive intersection length o be given. Use the two excursions and the complementary segments of P outside their overlap. These make a simple circuit even with a shared end or nested spans, since the open interiors are private. Write \(y=g_1+g_2-2o\), and let D be the preceding power. Then
\[
       (y-1)/2\le D-l_1-l_2\le y-1 .
\]
In particular \(D\ge l_1+l_2\) by integrality, including at zero, and \(y=0\) is impossible. The single tests show
\[
                  (P_1+P_2)/2<D<4(P_1+P_2)/3 .
\]
Thus at equal powers \(D=2P_1\) and \(y\ge r_1+r_2+1\). At \(P_2>P_1\) necessarily \(D=P_2\) and \(r_2\ge l_1\). Only these conclusions are used.

## Two per bin per scale

Take \(b\le d\). Use first the spans in \([b,3b/2)\) and divide their starting coordinates into half-open bins of length \(b/4\). Two in one bin have positive overlap and
\[
                  y\le2\,|\text{start difference}|+|g_1-g_2|<b .
\]
Thus their powers are different by the preceding calculation. Three in one bin, ordered by increasing powers, would have
\[
           g_3>r_3\ge l_2>P_2/2\ge P_1\ge 3g_1/2 ,
\]
impossible. This allows at most \(2(4d/b+1)\le10d/b\) at this scale. Summing over successive factors \(3/2\) gives (1). No comparison of the largest price with the ambient order was used.

## Leaves at one center

Now let one exterior center have k separate arms to k distinct sites \(x_i\) of P. Before reaching P the arms meet only at that center. They are either unit edges or have genuine intervals \([l_i,2l_i+1]\), with \(l_i=1\) for a unit edge. Let g be the span of their extreme sites, \(k\ge2\). Then
\[
                         k\le14(1+\lfloor\log_2 g\rfloor)^2 .    \tag{2}
\]

In fact \(l_i+l_j\ge |x_i-x_j|\), so the intervals \([x_i-l_i,x_i+l_i]\) have a common point t, which can be chosen within the span. At most four sites have \(|x_i-t|<2\). On each side separately take any group with \(b\le |x_i-t|<2b\), \(b=2,4,8,\ldots\). All these arms have \(l_i\ge b\), hence are nonbare. For every pair in the group, with \(g_{ij}=|x_i-x_j|\), the closing interval through the center has preceding power \(D_{ij}\) satisfying
\[
              g_{ij}/2\le D_{ij}-l_i-l_j < g_{ij}<b .
\]
All these powers exceed \(2b\). Opposite-pair sums of powers on any four sites must be equal. The lower prices cancel and the difference is smaller than \(2b\), yet divisible by the least of the four powers. This is the [four-spoke test](activation_hubs.md#three-elementary-path-tests).

For any remaining group of diameter s with at least two sites the first and last closed quarters cannot both contain two sites. Otherwise the two within-quarter offsets sum to less than \(s/2\) and two cross offsets sum to at least \(s/2\). So deleting one extreme reduces the diameter to at most \(3s/4\). Starting at diameter at most g, after at most \(1+\lfloor\log_{4/3}g\rfloor\) deletions we have at most one site. There are at most \(\lfloor\log_2 g\rfloor\) nonempty groups per side, and \(\log_{4/3}g\le3\log_2 g\), giving (2). This argument never uses two pairs of one star on a single cycle.

## A separate loss of service on every path

For a family of private excursions offering intervals with **positive** excess \(a_i\ge1\), at least \((d+1)/C-2\) internal sites of P have no endpoint in the family, where C is the constant of [arbitrary bare loss](arbitrary_bare_loss.md). Indeed take P with one logical link for each excursion. The graph is simple by the single and two-excursion tests. Every simple circuit lifts with independent choices by privacy. Each internal site with a link has degree at least three. The cited bound applies with the two path ends and the sites without a link marked.

For the ordinary components of Pass 359, when the tested smaller bodies pass, this rules out saturation even by **all spans together**. If the interior of P has z original bivalents and every other interior site is full, at least \((d+1)/C-2-z\) sites need a component with three or more different contacts or a component containing a deficient site. A chord cannot help, by geodesicity, and 2-connectivity of the ambient block is used here to guarantee two contacts. No bounded ratio of actual prices or degree bound enters.
