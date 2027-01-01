# A power spoke even with unserved zero positions

1 January 2027 UTC. This extends [bounded spokes](../../astra63/bounded_spoke.md) for use when an opening may have other exterior routes at **zero residue**. The graph comparison is numerical. Let N be a one-defect cutoff, with the comparison strict below it.

## 1. Data

Let K be a simple graph on two poles a,b and all sites of its through core. Every edge belongs to a simple a,b path. The completion by the pole edge is 2-connected, with the single-edge case also allowed. Suppose that all simple a,b prices agree modulo an integer s having an odd factor greater than one, and each price is divisible by
\[
                           g=s/\gcd(s,2).
\]
Some internal sites are flagged. They obey the following rule.

* On any simple a,b path P, an internal site x from which a flag can be reached by a path meeting P only at x has position divisible by g. This includes a zero-length approach to a flag at x.

Every **unflagged** internal bivalent in K has a private decoration to one auxiliary site z. This is either a direct edge or a connected hanging part with incidences to its base and to z, all its own sites full counting these edges. Different decorations are private off z and the bases. Assume the graph with K, z and these decorations is simple, dyadic-free and of order strictly below N. It is enough to give such a decoration to the bivalents used in the test. No degree or decoration requirement is made at a flagged site.

Put \(k=\nu_2(s)\). Then there is a simple a,b passage with a power-length path to z from an internal position **not divisible by g**, avoiding that passage after the position, of length w satisfying
\[
                         2w\ge 2^k .                              \tag{1}
\]
Prices one and two are allowed for this path. In a fold use the actual final label edge when opening the spoke.

## 2. The part of a series-parallel expansion without flags

Run the [exact compression](../../astra63/bounded_spoke.md#compress-only-exact-lengths) on bare K at s and g. It uses only the simple bare through graph and the price hypothesis, not degrees in the folded graph. Stop at the first edge of weight at least g, which exists by the argument there. Its expansion is a series-parallel graph of exact terminal length at least g. Every parallel decision used to build it had arms of the same length **strictly below g**. Indeed the first crossing of that threshold is a series addition, and every earlier parallel merge had weights below g on both sides.

No such parallel decision has a flagged site strictly inside either arm. If it did, choose a full terminal passage through the other arm. Each of the two poles of that decision has an approach to the flag, with no other passage site, by connectivity of the arm off its poles at the flag's component. More explicitly the flagged site lies on an actual path between these two poles using the given arm, and its two portions give the approaches. The two poles therefore have positions zero modulo g. This holds also at a global terminal by the hypothesis on full lengths. But the other arm has positive price below g. This is impossible.

Consequently the internal positions of **every** parallel expansion have all the service assumptions of [the attachment and pole test](../../astra63/bounded_spoke.md#attachment-and-pole-tests). Its two alternatives have price at least three by simplicity and dyadic exclusion. Each alternative has at least two internal bivalents, as seen on a path or at a deepest parallel decision. All four or more thus have decorations. The folded site has degree at least four in the test retaining these decorations. If one pole had degree above two in this expansion, it and the other pole with the full interior and z would be a forbidden one-defect test. Thus each pole has degree two here, so each alternative has just one incidence at either pole.

Choose a passage of the stopping expansion and extend it to an a,b path in K. At each of its internal positions **other than the positions zero modulo g**, and only there, assign a power spoke by [the assignment proof](../../astra63/bounded_spoke.md#spokes-along-one-path). A bivalent has a decoration since it is unflagged. At any other position use an unused alternative. The pole comparison just verified and the absence of flags inside that alternative give exactly the needed comparison, including deletion of its far pole. The assignment uses no decoration elsewhere. There are at most paired conflicts, at opposite ends of a single unused alternative. Such pairs do not cross, their separations are not powers, and both spoke prices in a conflict pair are at least two. Other pairs together with the intervening passage give simple cycles in the folded graph.

## 3. One permitted gap among positions

For \(k\le1\), some nonzero position exists among the consecutive internal sites since \(g\ge3\), and any one assigned price works. Otherwise put \(M=2^{k-2}\), so \(g\ge6M\). Choose \(6M-1\) consecutive internal positions of the stopping passage, indexed locally from 1. At most **one** has absolute position zero modulo g. Suppose all assigned power prices are at most M. At each of the at least \(6M-2\) assigned positions put the two entries
\[
                           i+w_i,\qquad i-w_i+4M .
\]
There are at least \(12M-4\) entries within the \(10M-3\) integer buckets from 2 through \(10M-2\). Thus at least \(2M-1\) duplications beyond first occurrences are required. As in [the original collision argument](../../astra63/bounded_spoke.md#an-elementary-bound-for-the-matching), every duplication uses a conflict pair and no pair accounts for more than one. Their gaps come from the list
\[
       |a-b|\quad\text{or}\quad 4M-a-b,\qquad
                  a,b\in\{2,4,\ldots,M\}\ \text{powers},
\]
with zero and powers omitted. The extra allowance of a missing position requires a slightly stronger count than in that proof.

For \(M\le16\), the maximum number of noncrossing pairs of these gaps on \(6M-1\) positions is respectively \(0,0,2,9,22\) at \(M=1,2,4,8,16\), always below \(2M-1\). Compute with \(f(0)=0\) and
\[
             f(j)=\max\{ f(j-1),\ 1+f(d-1)+f(j-1-d):
                                      d<j\text{ an allowed gap}\}.
\]
This either leaves the first position unmatched or pairs it at separation d.

For \(M=2^r,\ r\ge5\), call pairs of gap \(4M-a-b\) large. Such a gap is at least \(5M/2\), since \(a=b=M\) is forbidden. Thus there are at most two disjoint maximal large intervals, and in each the large pairs are nested with different gaps. The total large count q is at most
\[
                    q\le r(r+1)-2\le M .
\]
The second inequality starts at \(r=5\) and follows by doubling. All other pairs are small and avoid the \(2q\) large endpoints. Each maximal small interval avoids them entirely by noncrossing, since a small pair cannot contain a large one. The [small-interval bound](../../astra63/bounded_spoke.md#an-elementary-bound-for-the-matching) gives at most one small pair per four positions in its intervals. Therefore the whole count is at most
\[
                    q+(6M-1-2q)/4 .
\]
Using \(q\le M-2\), which holds by \(r(r+1)\le M\) for \(r\ge5\), this is strictly less than \(2M-1\). This contradiction proves (1).
