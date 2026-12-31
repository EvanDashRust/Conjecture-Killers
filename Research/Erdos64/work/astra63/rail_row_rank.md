# A common order on the free intervals if no insertion is possible

31 December 2026 UTC. This sharpens [the protected gap test](protected_gap_rank.md) by deferring all pairing decisions on the second rail until the final selection. It is independent of lengths and applies to any number of protected passages.

## 1. Rows and columns

In the [protected traversal model](rail_compression.md) call the P intervals rows and the Q intervals columns. Thus the rows have a fixed external wiring making one circle, the columns are free, and the open rungs are disjoint from everything else and each other. Use just the ordered contacts in every row and column, and read the rows in the directions induced by the old circle. Say an insertion is a single circle through all the external wiring using at least one rung. It may reverse or reorder the exterior sections. All statements also apply to a sublist of the available rungs, removing empty rows and columns from the list and retaining their old P wiring as needed.

Assume there are m available rungs with p nonempty rows, each with at least two contacts, and q nonempty columns. Let r be the rank of the row parity equations **on the subspace with all column counts even**. Equivalently \(r=p-c\), where c is the number of connected components of the bipartite incidence graph including only these nonempty rows and columns. This follows by the usual incidence rank, subtracting the q independent column equations.

Choose b of the gaps between successive rows in the circular order, leaving at least one gap unchosen. Designate the \(2b\) contacts immediately neighboring those gaps. These are distinct since every row has at least two contacts. Assume each column has at least one **nondesignated** contact. If \(b\ge r\), there is an insertion using at least \(b+1-r\) whole rungs, provided \(m>q\). In particular if each column has at least two contacts and has a contact strictly inside some row, this works by choosing all but any one gap.

## 2. The determinant

Use the binary field. Take the subspace V of words on the m rungs with even count in every column. It has dimension \(d=m-q\). Omit one nondesignated coordinate per column. All the remaining coordinates are then free on V and the designated ones are among them. The allowed selection words form the further subspace T of dimension \(d-r\) requiring even count in each row. This dimension is positive: \(d\ge2b\) when \(b>0\) and otherwise \(r=0\).

For any selection \(x\in T\), pair the selected contacts in each column consecutively and use the indicated Q sections. In each row remove the open portions between its selected contacts paired consecutively, retaining the other parts. Include all the selected rungs. This is a union of disjoint circuits and the designated gaps between rows are retained, as are all other exterior links. For the zero selection use the original P circle.

Give the circuits colors in the binary field, the one at a fixed unchosen gap colored zero. Let v record the color of every selected rung, zero otherwise. Then \(v\in V\): the two rungs paired in each actual column section have equal colors. Read the P contacts starting just after the unchosen gap. Let \(p_j\) denote the prefix sum of the first j coordinates in that order. For contact i, with j just before i,
\[
                       v_i=x_i p_j(v)+p_j(x)v_i .              \tag{1}
\]
In fact a retained P gap has color \(p_j(v)\), a removed gap has \(p_j(v)=0\), and \(p_j(x)\) indicates removal. These follow by walking around P from the zero gap. The formula holds also with j just after i.

Use (1) only at the d free coordinates and for each designated coordinate use j at its chosen gap. Let \(B(x)\) be the linear map on V described by the right sides on these free coordinates, filling in the omitted coordinates by the column equations. A nonzero selection with \(\det(I+B(x))=1\) gives an insertion. Otherwise a circuit missing the zero gap could be colored one, and it must use a rung.

As in [the extra saving](protected_gap_rank.md#3-one-extra-degree-saved), take x with formal independent indeterminates for the free coordinates on T. Both x and every image of \(B(x)\) belong to a subspace W over the rational function field of dimension at most \(d-b\). For each chosen gap the corresponding output pair on coordinates \(i,j\) is proportional to \((x_i,x_j)\) because the selection prefix sum there vanishes. These pairs use disjoint free coordinates. Also \(B(x)x=0\) identically and x is not the zero vector. Thus the degree in z of \(\det(I+zB(x))\) is at most \(d-b-1\), by restricting to W and using this kernel vector. The coefficient of \(z^a\) is homogeneous of degree a before Boolean reduction. Hence \(\det(I+B(x))\) has degree at most \(d-b-1\) in free coordinates chosen from the actual rung bits on T. It is one at zero. Complementing those bits and choosing a least-degree nonzero monomial gives the claimed selection size.

The column constraints here are the original parity constraints on **rung colors**, independent of which contacts will be selected. The argument did not choose any two contacts of a column for permanent pairing.

## 3. A necessary ordering of large incidence systems

If there is no insertion, no column repeats within a row. Otherwise its two rungs and intervening Q section give the insertion at once. In addition, the columns admit a **single linear ordering** in which the sequence of column ranks in **every row** increases to one maximum and then decreases, allowing a maximum at either end. The ordering is a common numerical labeling; the actual Q intervals are never moved.

Indeed work with any nonempty subset of columns. Suppose no column is extreme at every one of its occurrences. Then each has a contact strictly inside at least one of the current row lists, hence between two other retained members. Ignore any rows with at most one remaining contact. This leaves an interior occurrence in the table of each column. Moreover some column still has multiple contacts: otherwise the first entry of any remaining row could not have its own interior occurrence. Thus the retained table has more entries than columns. With the current row count denoted by p' choose all but one gap, so the b in §1 is p' minus one. The result of §1 gives an insertion. That is an insertion for the original system too, since all omitted row portions are retained on the exterior.

Consequently some column is extreme at all its occurrences. Give it the next rank in increasing order, remove it, and repeat. At each stage every occurrence removed in any row is at an end of the remaining list in that row. Choosing successive minima at ends gives exactly the stated order.

This constraint holds separately after any removal of incidences and after splitting any existing intervals into disjoint subintervals. In particular it rules out any nonempty set of columns in which every member occurs between two other retained members in some row. It does not rule out globally ordered high-girth incidence systems by itself.



[The finite checks](check_rail_row_rank.py) and their [receipt](check_rail_row_rank.txt) use the helper in [the gap checker](check_protected_gap_rank.py). They test delayed pairing in the actual column orders, the kernel vectors from disjoint circuits and the degree bound in positive-dimensional systems.


## 4. Connected free regions with three local incidences

The columns can instead be disjoint connected regions off the circle with one access from each of their listed contacts, provided the accesses are internally private and no vertex inside a region has more than three incidences in the graph of the region and its access edges. A single insertion still uses simple paths, even if there are more than two selected contacts at one region. Indeed take a spanning tree there with all the accesses added as pendant paths. For any even selected list take its unique binary join on this tree, namely all edges separating odd numbers of selected leaves. At every nonterminal the degree is even and at most three, so this join is a disjoint union of paths pairing the selected contacts. It may give a different pairing than in the ordered-column statement. Equation (1) uses only the P order, and the parity of v on the selected column still holds since those paths pair its contacts. No additional component occurs in a tree. The whole proof including the hereditary ordering therefore applies unchanged.

In particular, on a subcubic graph one may use actual off-circle components and take their incident edges as the list, restricting to contacts with one such edge. A direct chord can be subdivided as a separate column. The criterion says when there is an insertion. If applied to a shortest circle to deduce a contradiction, one must additionally verify an actual shortening on the selected intervals, for example by bounding the total length per selected contact from above and enforcing larger spacing of all contacts within each row. Such a metric bound was not assumed in this section.

## 5. A necessary condition on every residual system

Here is one use independent of the success of any particular greedy algorithm. Suppose the maximum number of rungs in a P-end path is \(m=o(n)\). Choose integer \(B\to\infty\) with \(Bm=o(n)\). First cut P and Q into successive rows and columns of at most B contacts, respectively, by rank in their original linear orders. Use at most \(\lceil n/B\rceil\) on each side. Starting with P and the formal closing edge, keep whole unused rows on the current circle and whole unused columns off it. Allow only rungs with both contacts still available. An insertion using any of these rows as is and these columns can now be made by §1 or by any method preserving the entire exterior and all unchanged rows. Retire all the rows and columns actually used by its selected rungs. Every retired row or column costs at least two rungs in the count of incidences, as each row and column is entered evenly. The installation preserves every earlier rung because these lie outside all still available pieces. Continue until no such insertion exists, keeping the actual new row order at every step.

At most \(Bm=o(n)\) occurrences are lost to the retirements, since a family of d new rungs uses at most d rows and columns together. All remaining rows lie on the circle, possibly reversed, but the common increasing-then-decreasing property is unaffected by reversing a row. Thus on at least \(n-o(n)\) contacts there is one ranking of the surviving Q blocks with respect to which every surviving P block is strictly increasing then decreasing in its **original** direction. Each row uses each remaining column at most once. Moreover the same ranking works on every subsequent restriction of these lists. The same conclusion with the roles interchanged holds if both end-to-end path maxima are sublinear; the two separate deletions can then be combined by taking the intersection.

One may also split into bounded short subintervals initially without choosing regular boundaries. Only the upper interval length and the total retirement estimate were used. No implication that the common order must coincide with the original Q order is intended.


In finite terms, partition initially into rows and columns with at most B contacts each. Let D be the minimum number of incidences whose erasure allows the remaining columns to be ranked with each row a strict increasing-then-decreasing list, without column repetitions. The same argument gives \(m\ge D/B\), even when no ranking was supplied in advance.
