# Pricing a complete physical arm after omitting its two terminal sites

This calculation imposes no raw menu condition. Use a finite simple dyadic-free graph A of order strictly below the one-defect minimum N. Take two distinct sites \(x,y\) each incident with an edge, with every other site of degree at least three. Assume A connected. It may be a bare edge. Suppose every simple cycle of \(A-\{x,y\}\) has physical length less than G, \(G\ge4\). There is no bound on cycles using x or y.

Write p for the longest simple \(x,y\) passage in A. For some absolute \(c,C>0\) its actual menu contains an interval, possibly a singleton, of signed cost at most
\[
                         C G\log(2G) - c p .                  \tag{1}
\]
Here the signed cost of \([a,b]\) is \(2a-b\). Only lengths in edges are used. This is applicable at a hub terminal lying on the old rim. It is also applicable at a *specified* actual exit of a successful physical single-joint fold when the other exit is omitted, with the same estimate up to an absolute constant, as detailed below.

## Terminal counting and the two deleted sites

Both terminals of A have degree at most two. If one has degree at least three then only the other can be deficient. A bivalent or full site there already contradicts N. A leaf can be pruned, costing at most one bivalent in the connected nonempty remainder. Thus deleting x and y can affect at most four interior sites. The hypothesis on G concerns the surviving graph only.

Here is a slightly stronger auxiliary statement. In any connected physical graph B of order below N and circumference below G, dyadic-free, allow at most d sites of degree below three. Between two fixed distinct roots \(s,t\) with longest through price q there is an actual interval of signed cost
\[
                           C(G\log(2G)+d) - c q .           \tag{2}
\]
Every site is counted at most once in d. There is no restriction on rooted connectivity other than connectedness.

## Proof along one fixed-end longest path

Take a longest \(s,t\) path P of length q. Every chord of P and every connected component off its vertices has contact span at most G. Indeed a proper connection between the extreme contacts closes a simple cycle on the corresponding part of P whenever those contacts are distinct.

Let \(B=\lceil K G\rceil\), where K is an absolute constant to be specified. Divide P into consecutive sections of B edges with a possibly shorter last section. Keep all chords and off-path components having all their contacts in one section, assigning a tie at a single endpoint only once. Each resulting tile has the following properties.

* Its longest price between its endpoints is exactly the length of the original section, by substitution into the fixed-end path.
* Its number of low sites including both ends is at most \(2G+4+d_i\), with \(\sum_i d_i\le2d\). Indeed every omitted incident direction at a section site more than G from the ends would violate the contact-span test. Each original low site belongs to at most two tiles, and all retained off-track components have kept all their incidences.

Use the good-piece threshold J from [the physical tile estimate](physical_tile_cut.md#longest-physical-cycle). For a full section with \(B>J(2G+4+d_i)\) the terminal spectrum has a unit step, the true excess of its extrema is at least \(\xi B\) for some fixed \(\xi>0\), and the signed cardinality suffices for the [explicit interval loss](route_trim.md#an-explicit-interval-loss). In detail, (1) of the physical tile estimate supplies the unit step without requiring a 3-connected completion of the original graph. The damaged margin gives the excess, and the physical signed count uses just the number of low sites in the tile. These are all tests inside actual graphs below N.

Choose \(K\ge8J+1\), so every full section failing the threshold has \(B\le2Jd_i\). The total length of these sections and the possible short last one is
\[
                                  w\le4Jd+B .
\]
Use the independent sums of all good spectra and the original physical paths on every other section. The resulting interval has signed cost at most
\[
              -\xi(q-w)+w +2^{39}B(1+\lceil\log_2(B+1)\rceil).
\]
If there are no good sections use the singleton original price. The independence is literal, since distinct tile interiors are disjoint and the endpoints are traversed consecutively. This proves (2), including the stated additive charge on d.

## Recovering the arm and prescribing a label

On a longest \(x,y\) path in A, fix the first and last edge. The remaining passage lies in one component of \(A-\{x,y\}\) of circumference below G, with at most four sites of degree below three. It has maximum \(p-2\) between its ends, since every improvement would preserve both fixed edges. Apply (2) and restore the two edges. If \(p\le2\) the singleton suffices. This proves (1).

More generally take one successful single-joint comparison with joint x and ends at one or more exterior labels, merged to y. All contacts and edges of its open interior were retained in that test. The contact-degree proof gives at most two incident edges of x and at most two of y. For a specified final physical edge to y take the longest transit ending in that edge. Again fix its first edge and omit both terminal sites. At most four interior vertices have lost incidence, counting even the unused final edge. Thus (1) holds with p the prescribed-exit maximum, and the passage at each price in the resulting interval reaches that **actual label**. This statement also works without folding whenever x and all the label sites together have at most four incidences to the open component.

## A single repeated hub

Take a path of r physical sites and a single hub z outside that path. Consider full arms at distinct path sites, private outside z. Suppose the tested maxima are at least T, including the possibility of fixing an output label as above, and the sum of the prefix cost and \(CG\log(2G)\) is at most \(cT/2\) on each. Here a fixed prefix before x may be appended, provided the complete route remains simple and the full support meets the path only at its own start.

Two such starts must be more than \(cT/2\) apart for large T. Otherwise take the earlier and later arm intervals and the intervening path. Their total signed cost is at most \(-cT/2\), and their independent sum is a genuine cycle interval starting above two, impossible. Thus at most \(1+2r/(cT)\) such arms occur.

For instance over a path of \(O(F)\) sites, if the maxima are at least \(\epsilon F\) with \(\epsilon>0\) fixed, all but \(O_\epsilon(1)\) such arms of prefix length \(o(F)\) must contain an internal cycle, missing both terminal sites, of length at least
\[
                          c_\epsilon F/\log(2F)
\]
for a sufficiently small absolute multiple \(c_\epsilon>0\). The arms at different sites supply disjoint internal cycles. This includes single and double leads and does not assume that long prices on two arms can be compared in isolation from the actual ray segment between their tips.

An optimizer permitting the free addition of disjoint cycles of length G outside the old rims can therefore ignore this large-arm class when \(G\log(2G)=o(F)\). If it requires length F itself, this does not exclude large transits supported by smaller cycles.
