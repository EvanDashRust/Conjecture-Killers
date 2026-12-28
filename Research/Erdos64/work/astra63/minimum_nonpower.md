# A lower-price comparison from whole circuit widths

Use a finite connected simple graph X. The unit graph L is what remains on deleting a set F of links, keeping all vertices. Every link e has a true independent interval \([\ell_e,u_e]\) of positive integers with \(u_e\ge2\ell_e+1\), and every simple circuit of X avoids the dyadics under these choices and the unit prices. Contract the components of L to form Q. A projected simple circuit may be a loop or a parallel pair. For one such circuit C let \(j(C)\) be the sum of the **shortest** turn lengths within its visited unit components, zero for coincident contacts. Assume for \(h\ge1\) that

* \(j(C)\le h\) for every simple circuit C of Q,
* any two incidences of links in the same unit component have distance at most h there, even when those links need not occur together on any simple circuit of Q,
* every simple circuit C of Q has \(w(C)=\sum_{e\in C}(u_e-\ell_e)\ge W>250h\).

**Finite claim.** There are real coefficients p on the links such that the shortest lift of every simple circuit C of Q has lower band power \(p(C)=\sum_{e\in C}p_e\). More importantly, writing \(r_e=p_e-\ell_e\),
\[
           r(A)<\min\{|J|: J\subseteq E(L),\ A\cup J\ {\rm even}\}
                 \quad(\varnothing\ne A\ {\rm even\ in}\ Q).       \tag{1}
\]
In particular every actual circuit using links satisfies the strict lower price test. There is no bound on the size or longest path of Q and no minimum *individual* width. This calculation concerns the lower test. To pass an upper test one still needs real choices within the band.

The point is to minimize the number of links on a circuit for which the **assigned sum is not a power**. We do not require every long turn to stay in its shortest band. The only candidate needing actual turn control will have few repeated components.

## Projection

Write P for the least dyadic at least \(W+2\). We may take W integral, rounding up if needed. A shortest lift of a simple projected circuit C is a simple circuit of X. With \(D(C)\) the preceding power, the two strict endpoint tests give
\[
         D(C)\ge w(C)+2,\qquad 0<D(C)-\ell(C)<j(C).
\]
Thus \(D(C)\) is a multiple of P. Apply [circuit interpolation](turn_cost_interpolation.md) with incidence distances in L and zero tolls. It gives p with the prescribed circuit sums. For any nonempty even A in Q and any decomposition into t simple circuits this implies
\[
    p(A)\in P\mathbb Z,\qquad p(A)>tW,\qquad
    0<p(A)-\ell(A)<th,\qquad \ell(A)>\tfrac{23}{24}p(A).          \tag{2}
\]
The last inequality uses only \(W>24h\). No sign on a single coefficient p is required.

## A minimal nonpower in a forest

Take any spanning forest of L, one tree per component, with the distance between any two link contacts in one tree at most \(6h\). Such a forest exists by rooting at a contact and using shortest paths. We will later impose that it contain a specified minimum join. Suppose there is a simple circuit Z in the forest plus F whose assigned sum over its link set A is not a power. Choose one with fewest links. A visit to a component is a maximal intervening unit section on Z, possibly a single vertex. A component must repeat, for otherwise A is a simple circuit in Q.

For each repeated component join two visits when they have a connector in its tree meeting Z only at its ends, one on each visit. The graph of these adjacencies on the visits is connected, by splitting walks at the visits. A connector splits Z into two smaller simple circuits, each with a nonempty proper link subset. Hence
\[
                         p(A)=D+K,\qquad D\ge 2K                 \tag{3}
\]
for two distinct powers \(D,K\). The unordered pair is unique by binary expansion. For every such connector, one of the two sides has p-sum K, the other D. Call the former its short arc, without any claim on its number of edges.

At a single repeated component the visits occur on a circle of p-length \(D+K\). Indeed each intervening excursion has a nonempty even projected link set and hence positive p-sum by (2). Every adjacency is one K-step in one direction or the other. Thus the visit graph lies on a translate of the K-grid by connectivity. When \(D=2K\), there are at most three positions. Otherwise \(D\ge4K\), and four or more visits give four consecutive positions 0,1,2,3 with all three successive adjacencies, as in [the two-shortcut argument](repeated_visits.md#two-separated-shortcuts-on-a-minimal-failure). The connectors for 01 and 23 are disjoint, since an intersection would also give adjacency 02. Replacing both short arcs by these connectors gives a smaller simple circuit of p-sum \(D-K\), a positive nonpower. Its remaining p-sum ensures a link survives. This contradicts minimality. Every repeated component therefore has at most three visits.

## Few different components can repeat

Choose one connector and its short arc per repeated component. Orient all short arcs in the order of Z. Different connectors are disjoint, their endpoints on Z are different, and between any endpoints belonging to distinct components there is at least one link.

No two short arcs are strictly nested. Their difference would be a nonempty even projected set of p-sum zero. For two crossing arcs, start at the first start and write \(U,V,X',T\) for the four successive link portions, with the second start between U and V and the first end between V and \(X'\). All four are nonempty. Using both connectors gives the two smaller simple circuits with link sets \(U\cup X'\) and \(V\cup T\). Indeed the connectors join alternate points and are internally off the old circuit. The assigned sums are powers by minimality and hence are D and K in some order. Also
\[
             p(U)+p(V)=p(V)+p(X')=K,\qquad p(U)=p(X').
\]
Thus \(p(U)=K/2\) whenever \(p(U\cup X')\ne D\).

Measure positions on Z now by the **positive** link lowers \(\ell_e\), giving unit portions zero length. Every short arc has this length strictly between \(23K/24\) and K, by (2). Its link set is even in Q since the endpoints lie in the same unit component.

* If \(D\ge4K\), two short arcs cannot be disjoint, since shortcutting them both again gives p-sum \(D-K\). Any three short arcs miss a common link by their combined length below \(3K\), while \(\ell(A)>23(D+K)/24>3K\). Cut there to view them as intervals. They would cross pairwise. In each crossing \(p(U\cup X')=D\) is impossible, since \(\ell(U\cup X')<2K\) whereas (2) would give more than \(23D/24\). Thus each of the three portions from an earlier start to a later start has p-sum \(K/2\). The first two successive portions add to K, impossible. There are at most two repeated components in this case.
* If \(D=2K\), use six consecutive bins of length at most \(K/2\) on the circle of length \(\ell(A)<3K\). Use half-open bins and allow empty ones. Two starts in the same bin have forward lower distance at most \(K/2\) in their bin order. Their short arcs therefore overlap, cannot nest, and have their ends in the same order. In this crossing \(\ell(U)\le K/2\) and \(\ell(X')<K\), so again (2) excludes p-sum D on \(U\cup X'\). The same three-start addition shows there can be at most two starts per bin. This argument allows an end to wrap beyond the cut defining the bins, since the three arcs starting in a bin can be unrolled using less than \(3K/2<\ell(A)\).

In either case at most twelve components repeat. The connected projected support on its incident vertices has rank at most \(1+2\cdot12=25\), since the degree at a repeated site is twice the visit count and at most six, while all other degrees are two. Any edge-disjoint simple circuit decomposition has at most that many members, by linear independence of the circuit vectors.

## Shorten only single visits

In Z replace every unit visit to a component visited once by a shortest actual path inside that component, leaving all repeated visits intact. This is simple, even if a shortest path leaves the chosen forest. Its component occurs nowhere else in Z. Use any decomposition of A into t simple projected circuits. At every singly visited site its two incidences are paired in this decomposition, so **the sum of all shortened costs** is at most \(th\). The at most 36 repeated visits each cost at most \(6h\) by the tree assumption. Consequently the new simple circuit has total unit length
\[
                            y\le (25+216)h=241h .
\]

Its preceding power differs from \(\ell(A)\) by strictly less than y and is a multiple of P by its link width. By (2) the assigned sum is also a multiple of P, strictly between \(\ell(A)\) and \(\ell(A)+25h\). Since \(P>250h\) these values agree, the required contradiction. The shortened circuit need not itself have been in the forest used for minimality. We used minimality only before shortening. This proves that every circuit in that forest plus F has a power as its assigned sum.

## Pass back to a minimum join

For a nonempty even A take a shortest unit join J as in (1), and require the spanning forest to contain J. The [tailored-tree proof](metric_exterior.md#a-forest-tailored-to-a-parity-join) gives this with all contact distances at most \(6h\). It only uses the distances among contacts for this conclusion. Decompose \(A\cup J\) into simple circuits. Each uses links. On one such circuit with link set B and unit cost b, the assigned value \(p(B)\) is a power. It fits below the offered upper endpoint since \(p(B)-\ell(B)<th<tW\) in any decomposition of B into t projected circuits. If \(b\le p(B)-\ell(B)\), it also meets the lower endpoint, giving an actual dyadic by the independent interval test. Hence \(b>r(B)\). Summing proves (1).

The same proof allows different additive assignments giving identical projected simple-circuit sums, since their sums on any even set agree. When all of Q is one 2-connected block, the incidence-distance hypothesis within that block follows from the first bound on \(j(C)\). Any two incident edges are consecutive on some simple projected circuit, by connecting the other ends after deleting their common site, with a trivial route allowed at parallel edges. For different blocks at a shared projected site we retain the second hypothesis explicitly.

## A damaged consequence

In the [damaged-offset setup](damaged_offsets.md#hypotheses-and-conclusion), let \(\Delta\ge1\) bound the unit-component diameters and take \(h=\max(\Delta,\max_C j(C))\). Then
\[
    \min_{C\ {\rm simple\ in}\ Q}w(C)>250h
                \quad\Longrightarrow\quad |F|\le596|Z|
\]
for connected X, with impossibility for a 2-connected X with at most two marks and a link. If Q is a forest the links are bridges and the marked tree count applies directly. In other cases (1) is the strict lower test on every genuine circuit. On a simple quotient circuit start with shortest turns and use [the block thresholds](metric_exterior.md#the-upper-tests-actually-needed-in-a-block) in the full unit graph. Each individual upgrade is at most \(6\Delta+3\), less than the **whole** width plus two. No band change occurs, giving the same upper test. The [damaged comparison](priced_light_bridges.md#verification-of-the-bridge-charges) now applies. No order comparison is used to obtain (1) itself.
