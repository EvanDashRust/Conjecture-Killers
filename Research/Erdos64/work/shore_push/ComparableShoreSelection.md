# Shortening a chain of two-poles while keeping its opposite shore

## An exact reduction

All graphs below are finite, simple and undirected. A pole has distinct terminals of internal degree at least two, and every other vertex has degree at least three. Its charge set comprises the lengths of its simple terminal paths plus one. In a ring of disjoint poles joined by unit edges between successive terminals, any cycle outside the pieces traverses the entire ring, selecting one simple path per pole. Its length is the sum of the chosen charges. This includes a two-piece ring with two distinct seam endpoints in each piece.

Let one shore consist of a series chain of $r$ poles. Let their individual charge minima and maxima be $a_i,b_i$. Put $A=\sum a_i$, $B=\sum b_i$, $K=\max a_i$, and $\sigma=B-2A$. Assume the chain realizes **every integer charge from $A$ to $B$**, and that $\sigma>0$ and $\sigma\ge3(K-1)$. The opposite pole $Q$ may have arbitrary structure and maximum degree. Suppose its largest charge is at most $B$. Then there is a simple dyadic cycle in the original graph or a strictly smaller full minimum-degree-three comparison for which every dyadic cycle supplies a physical dyadic in the original graph. In particular this configuration cannot occur in a globally least counterexample. The two terminal spans can grow together without bound, or the chain can have much larger span. Either side can serve as the chain when it meets the conditions.

**Obtain a dyadic charge $p$ on $Q$.** If its terminals are adjacent use the one-edge path, of charge 2. Otherwise cap $Q$ by the terminal edge. The cap is strictly smaller than the original, simple, and has full minimum degree. A dyadic avoiding the new edge already exists in the original. A dyadic using it supplies a physical terminal path of charge $p$ equal to that dyadic. In the least-counterexample argument the cap must have a dyadic. This cap alternative also gives the stated reduction without assuming leastness.

If $p+[A,B]$ hits a dyadic, join the actual paths and finish. Otherwise $p<A$, since $p\in[A,B]$ would allow $p+p$. Write $D$ for the least power of two at least $A$, $u=D-A$, $v=2D-B$. Since $p+A\le 2A\le2D$ and $D\le B$,

$$
 u<p<v=2u-\sigma,\qquad p\le D/2 .
$$

For any charge $q$ of $Q$ that cannot close at either $D$ or $2D$ using $[A,B]$, there are only two possibilities:

$$
 u<q<v,\qquad\text{or}\qquad 2D-A<q\le B.
$$

Put $x=p-u$. Then $x>0$, $x<u-\sigma$ and $2x\le A-u$. Consequently $3x<A-\sigma$ and $A-x>B/3$.

**Select complete pieces.** Sort the pieces by nondecreasing $b_i/a_i$. Take the shortest prefix whose minimum sum $a'$ reaches $x$. Its maximum sum $b'$ satisfies

$$
 x\le a'\le x+K-1,\qquad b'\le (B/A)a'\le 2x+\sigma .
$$

The weighted average ratio of a prefix is at most the overall average. The last inequality follows from $\sigma(A-x)\ge B(K-1)$. In fact this last test suffices on its own for the chosen $p$; the hypothesis $3(K-1)$ makes it uniform. The selected prefix is proper since $2x+\sigma=2p-v<v<B$.

Rejoin precisely these selected whole poles and the unchanged $Q$ in a ring. All vertices retain the required degrees. The new joins are between distinct pieces and distinct terminal sites. Omission of an entire nonempty pole strictly reduces order. This is a rewiring operation. In particular it remains available in connected cubic graphs, where every nonempty proper induced deletion loses a required incidence.

**Decode a cycle.** An internal dyadic is physical without any changes. For a winding, keep its particular path in $Q$, of charge $q$. If $u<q<v$, all possible new windings lie strictly between $p$ and $2p$. If $2D-A<q\le B$, all lie strictly between $D$ and $2D$, since $b'\le2p-v<v$. Neither case produces a dyadic. Thus for a dyadic winding we can select $D-q$ or $2D-q$ in the original interval. Independently realize those piece paths, then restore both real seam edges. The resulting single simple cycle has exactly the selected power-of-two length. No simultaneous paths within $Q$ are requested.

## Interior intervals and smaller physical adjustments

The same proof works if only $[L,U]\subseteq[A,B]$ is known to be filled, $\max S_{\rm charge}(Q)\le U$, and $s=U-2L>0$. Use $D=\lceil L\rceil_{\rm dyadic}$, $u=D-L$, $v=2D-U$, $x=p-u$. One can check the physical prefix directly: $x\le a'$ and $b'\le2x+s$ suffice, provided it is nonempty and proper. To cover every possible $p$, sufficient bounds are $L/3+K\le A$ and

$$
 (B/A-2)\,(L-s)/3 +(B/A)(K-1)\le s.
$$

Indeed $0<3x<L-s$ in the only remaining branch. The original charge ratio $B/A$ is greater than two because $U>2L$. The prefix then exists and its maximum is less than $v\le U\le B$. This separates the needed uniform interval from possible holes near either endpoint.

For example assume each charge is at most a fixed $T$, the number of pieces is at least $T$, and each piece has a pair of consecutive charges. Use a pair in each of $T$ pieces. The resulting interval has width $T$. Adding the other pieces extends this to a filled interval, since successive choices of one piece have gap at most $T$. Thus $[A+T^2,B-T^2]$ is filled whenever it is nonempty. If $B\ge(2+\epsilon)A$ for fixed $\epsilon>0$, the two sufficient inequalities hold for sufficiently large $r$ depending only on $T,\epsilon$. In the second inequality the coefficient left over in $s-(B/A-2)(L-s)/3$ grows linearly in $A$. The conclusion therefore applies to **arbitrary** opposite shores with maximum charge at most $B-T^2$. The earlier globally least distinct-ended cut result can supply the consecutive charges. [Both-shore consecutive paths](BothSeamShoresConsecutive.md)

For actual cubic pieces with simple 3-connected capped graphs, nonadjacent terminals, and dyadic-free interiors, the archived width theorem gives $b_i-2a_i\ge2$ in charged units. With bounded $b_i\le T$ this gives $B\ge(2+2/T)A$. The cited width theorem depends on the stated small-pole censuses. It does not apply automatically to arbitrary pieces. [Written width theorem and dependencies](SerialWidthMargin.md)

## An opposite shore reaching the upper fringe

Keep the filled $[L,U]$ and allow the opposite maximum charge $q_{\max}\le U+c$, for an integer $0\le c\le s=U-2L$. Impose the preceding sufficient conditions with an extra $+c$ on the left of the second inequality. If the cap supplies $p\le U$, select the prefix as above with $b'\le2x+s-c$. For the high possible interval one has $q+b'\le U+c+b'<2D$. The low interval proof is unchanged. The argument still yields a smaller comparison or an actual cycle.

If the cap instead supplies $U<p\le U+c$, any opposite charge $q\le p/2-L$ closes at $p/2$. Any $p-U\le q\le p-L$ closes at $p$. These intervals cover all positive charges up to $p-L$, because $p/2-L\ge p-U$ follows from $p\le U+c\le2U-2L$. Also $p/2\le U$. In the large-span applications $p/2\ge4$; more generally a closing length is a sum of two charges at least two. In the absence of either cycle we have

$$
 q_{\min}>p-L,\qquad 2q_{\min}>2p-2L>U+c\ge q_{\max}.
$$

Thus the only extra alternative is an explicitly identified **narrow opposite pole**. If it is internally dyadic-free and complete, it gives a full counterexample by the physical ring construction: take $n\ge3$ so that $2^j<n q_{\min}\le n q_{\max}<2^{j+1}$. Such integers exist for large $j$ by strict narrowness. The counterexample's order need not be below that of the initial graph. This implication alone does not exclude a narrow shore under global order minimality. [Ring construction](../terminal_spectra/AbsoluteChainIsolation.md)

In particular if the opposite shore is cubic away from its two bivalent terminals and its longest terminal path misses at most one vertex, the archived width theorem rules out this strict narrowness. The same follows under the above simple 3-connected cap hypotheses. For fixed $T,\epsilon$, sufficiently many bounded pieces as above can therefore handle an opposite shore of either of these classes with $q_{\max}\le B$, including equal growing spans. The full upper fringe $c=T^2$ is covered by the linear surplus. [Almost-spanning path width and census dependency](TerminalWidth.md)

## Tests and limitations

The elementary comparison received independent mathematical review. The test enumerates 1–4 pieces with endpoints specified in the script and homogeneous lists of 5–80 pieces. It checks each opposite charge up to $B$ directly, including decoding to $D$ or $2D$. The explicit internally dyadic-free calibration has 13 donors with charge interval $[3,7]$ and opposite charges 32 and 90. The chosen three donors yield winding intervals $[41,53]$ and $[99,111]$. The unaltered winding intervals are $[71,123]$ and $[129,181]$. Interior degree-two sites prevent this example from satisfying the degree hypothesis. [Exact tests](interval_shore_selection.py) · [Physical edges and results](interval_shore_selection.json)

At zero or small slack even the stronger operation that permits contraction of joins can fail. The explicit examples quantify the obstruction at all scales, and the order-273 records include the singleton closures. [Small-slack obstruction](IntervalSlackObstruction.md)

The interval or its central substitute must be physically attained. Comparable maxima alone imply neither a filled interval nor a decomposition into complete pieces. An arbitrary opposite shore extending into the unfilled upper fringe is also a separate case. No formal proof assistant replay has been made for these statements.
