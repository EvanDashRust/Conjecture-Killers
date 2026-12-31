# Inserting matched links while keeping prescribed gaps

31 December 2026 UTC. A finite determinant test for putting new links into an already constructed path. This does not require a choice of orientation at any link. The key cancellation is a common color column at the two contacts neighboring a protected gap. It can work for unboundedly many links and protected gaps.

## 1. Geometry and statement

On a simple circle take m links between \(2m\) distinct contact sites. Links are paths, mutually disjoint including their tips and with open interiors and edges off the circle. Allow a formal closing edge for the prescribed ends of an open path. In that case it must lie in one of the protected gaps.

Mark p gaps between successive contact sites as protected, \(p\ge1\). This cuts the circular contact order into p rows, with one row in the single-gap case. Form the multigraph on the rows with one edge per link according to its two contacts, allowing loops. Let r be its binary incidence rank, so \(r\le p-1\).

Choose b protected gaps, leaving at least one further protected gap unchosen. Require that the \(2b\) neighboring contacts of the chosen gaps belong to **different links**, one link per contact. If
\[
                                 b\ge r
\]
then some nonempty subset of the links can be installed, in fact at least \(b+1-r\) links, in a single circle retaining all protected gaps. The other changes only delete intervening portions within rows. Removing a retained formal edge gives the analogous prescribed-end traversal. We assume \(m\ge1\).

In particular it suffices to have distinct neighboring link names at both contacts of each gap **except one**. At that last gap both names may be arbitrary. When the row graph has more than one component, more unchosen gaps are allowed.

## 2. A color matrix

Work over the binary field, numbering the contacts from an unchosen protected gap g. For link variables \(x_i\), let \(p_j(x)\) be the sum of the variables written on the first j contacts in this linear order, repeating each name at its two occurrences. Require even parity per row, a homogeneous system of rank r. Write V for its kernel, of dimension \(m-r\). At a binary point in V, use each selected link, deleting the open rail intervals between successive selected contacts paired within each row from the first onward. This yields disjoint circuits and preserves every protected gap. All intervals between adjacent contacts with \(p_j(x)=0\) are retained. No endpoint of a selected link lies strictly inside a deleted interval.

Assign a color bit to each resulting circuit, making the circuit containing g zero. For every selected link i let \(v_i\) be its color, and set \(v_i=0\) on the others. At a retained gap after contact j its color is \(p_j(v)\). At a deleted gap \(p_j(v)=0\). Indeed moving through a selected contact changes from a retained gap to a deleted one, or conversely, adding exactly the color on that selected link. Passing an unselected contact does not change either value.

For each link i choose one representative contact, using both indicated neighbors of each chosen protected gap on their respective links. Take j just before this contact. The colors obey
\[
               v_i=x_i p_j(v)+p_j(x)v_i.                       \tag{1}
\]
If the link is not selected all terms are zero. When selected, a retained preceding gap has its color and a deleted one has value zero, proving the equality in either case. One may equally take j just **after** the contact since this adds \(x_i v_i+x_i v_i=0\).

Use \(B(x)\) for the m by m matrix on v on the right of (1). If \(\det(I+B(x))=1\), the result is connected. Indeed in a disconnected result there would be a nonzero such v by giving another component color one, since any other component must use a selected link.

## 3. One extra degree saved

Use formal independent indeterminates in place of the \(m-r\) free coordinates of x in V. Then \(B(x)x=0\) **as a polynomial identity**, by (1)'s alternating right side. At each chosen gap, take j in (1) at the gap on both neighboring links i,k. Since \(p_j(x)=0\), those two coordinates of every output of \(B(x)\) are proportional to \((x_i,x_k)\) by a common scalar, the value \(p_j(v)\).

Over the rational function field all outputs and also x itself therefore belong to a subspace W of dimension at most \(m-b\). To form W, take this one-dimensional span in the pair of coordinates at each chosen gap, and leave all other coordinates free. A pair of identically zero variables contributes no dimension. The pairs of coordinates are disjoint by hypothesis. The vector x is nonzero over that field since \(m-r\ge1\): for \(b>0\) use \(m\ge2b\ge2r\), and for \(b=0\) use \(r=0\).

It follows that \(\det(I+z B(x))\), in a new indeterminate z, has degree at most \(m-b-1\) in z. The action on the quotient by W is zero, and its restriction to W kills the nonzero x. The coefficient of \(z^a\) in the full determinant is homogeneous of degree a in the free coordinates before Boolean reduction. Thus the function \(\det(I+B(x))\) on V has degree at most \(m-b-1\). The use of the kernel vector on W is important when exactly one protected gap has been left unchosen.

Choose free coordinates from \(m-r\) actual link indices. The function is one at zero. As in [the diagonal test](diagonal_rung_rank.md#1-the-selection-theorem), complement these free bits and evaluate at the support of a least-degree nonvanishing monomial. A solution retains at least
\[
                     (m-r)-(m-b-1)=b+1-r
\]
links. This proves the claim.

## 4. A row application

Suppose an open path includes some disjoint subintervals in their present traversal order, and all other material must be retained. At the subinterval contacts choose links through disjoint fresh pieces of a second rail via two rungs apiece, with their two tips in the chosen subintervals. One may choose arbitrary sublists inside each fresh piece, pairing successively there; the open pieces of different links must be disjoint and must avoid the path. The first and last selected contact of every nonempty subinterval are its two exposed positions in the determinant test.

If the last contact of each nonfinal row and the first of each noninitial row are all on distinct chosen links, the test applies with all internal gaps protected between rows and the formal outside gap as the one exception. Thus there is an insertion preserving all existing path material outside these rows. Each installed link gives two new rungs. If each top and bottom row has bounded order, repeated insertions can retire the used rows and retain the previous gains. The exposed-contact condition must be rechecked after changes of order.

The hypothesis is not automatic. With two rows carrying a nested stack of links in opposite orders, the two contacts at their common boundary may be on the same link for every nonempty sublist. The theorem does not assert that the required exposed positions can always be supplied from arbitrary two orders.


[The checks](check_protected_gap_rank.py) and [receipt](check_protected_gap_rank.txt) include the color identities on actual disconnected layouts, the Boolean degree and the guaranteed size via explicit subset evaluation.
