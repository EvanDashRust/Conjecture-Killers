# Connected selection with sharp linear loss

30 December 2026 UTC. A binary determinant removes the logarithmic dependence on the number of names in [the cyclic word argument](even_word.md). In particular at a fixed ear length D, arbitrarily large ambient path packings no longer cost an extra logarithm in the external link test. This is a topological theorem. It uses no assumption about dyadic cycles.

## 1. A word with optional ordered pairs

Use p names with \(p\ge1\). Fix a cyclic word of occurrences visiting each name at least once. In each gap between consecutive fixed occurrences specify an ordered list of optional ordered pairs of names. Repeated names, parallel pairs and loops are allowed. There are m optional pairs altogether.

For choice bits x, read just the selected pairs. In a gap from u to v with selected list \((a_1,b_1),\ldots,(a_k,b_k)\) put in the retained graph the edges
\[
                      ua_1,\ b_1a_2,\ldots,\ b_kv,
\]
or just \(uv\) for an empty list. Use undirected edges with multiplicity. The degree parities in the retained graph equal those in the selected pair graph.

**Theorem.** One can keep the retained graph connected and even while selecting at least
\[
                              m-2p+2                              \tag{1}
\]
pairs. The loss is sharp for every p.

More generally prescribe any homogeneous linear restrictions of rank r on the bits, over the binary field. Every desired bit string can be changed in at most \(r+p-1\) coordinates to satisfy all restrictions and obtain connectivity. This includes forcing parity at any requested collection of names. The ordinary parity restrictions have rank at most \(p-1\).

### Proof

Choose \(p-1\) gaps whose fixed endpoints form a spanning tree. In the vector space with one coordinate per name write \(e_v\) for the unit vector. For each chosen gap uv form the row
\[
           e_u+e_v+\sum_{i\text{ in this gap}} x_i(e_{a_i}+e_{b_i}).
\]
For every selection this row is **the sum of the edge incidence rows actually retained in this gap**, regardless of their order. Thus independence of the chosen rows certifies connectivity, since in a disconnected graph every incidence row has even sum on each component.

Delete one fixed column and take the determinant of these rows. It has degree at most \(p-1\). Its constant coefficient is one by the tree, including the empty determinant. Multiply by \(1+\ell(x)\) for each of r independent equations \(\ell=0\). The resulting Boolean polynomial has degree at most \(d=r+p-1\), takes value one at zero, and can take value one only at a successful choice.

For any starting bit string t translate the polynomial by \(x=t+y\), then reduce repeated positive powers of every variable to the first power. The function is still nonzero. For any monomial with nonzero coefficient, sum the function over Boolean y supported inside that monomial's variable set. This recovers the coefficient, since all smaller supported monomials occur an even number of times. Thus some such y succeeds, with at most d ones. This proves the claim.

For sharpness use a central name 0 and the fixed word \(0,1,0,2,\ldots,0,p-1\) cyclically, for \(p\ge2\). Insert one optional pair in each gap with exactly the same endpoints in order as the gap. At a leaf name both incident choices must agree by evenness. Selecting both isolates the leaf. No pair can be selected. For p one all pairs can be selected.

## 2. Individual contacts and linked choices

In each gap allow individual optional names. Require an even number of selected contacts per gap. After selection pair successive selected contacts in that gap, first with second and so on, and interpret these as the ordered pairs in §1. The row for a gap is now just
\[
                     e_u+e_v+\sum_{i\text{ in gap}}x_i e_{a_i}.
\]
Evaluate that expression at every bit string. Its interpretation as a sum of actual incidence rows is only needed when the gap parity equations hold. With g gaps and evenness also imposed at the names, the rank is at most \(g+p-1\), by summing all the equations. The loss from the all-selected pattern is at most \(g+2p-2\) individual contacts. One bit can even control a whole batch of contacts in any gaps, since the rows remain linear. The bound then counts changed **bits**, thus changed batches. These conclusions also hold for any collection of fixed words whose initial graph on the names is connected.

## 3. Ladders on a rim or an optimal packing

Take the [six-port ladder setup](six_ports.md#the-global-assertion) on a simple rim. There are p ladders with disjoint rail intervals, at least two rungs on each. Individual rungs can be actual paths with mutually disjoint interiors off the rim. Require links to miss their interiors. There are k disjoint links, each from a designated source position in one ladder to a site **outside its own ladder's rails**. Use exactly the spacing requirement there, with at least six rung positions to either end and between every two sources of a ladder.

Suppose every single simple circuit can use at most A whole rungs. Then
\[
                              k\le8A+16p.                         \tag{2}
\]
Indeed independently activate ladders with probability one half. Keep links from active ladders to sites off all active rails. Some outcome retains at least \(k/4\), as the opposite end belongs to at most one different ladder. If k is zero we are done.

Use the two occurrences of each active ladder as fixed names, reading the rail intervals along the rim. On the passive stretches use the retained opposite endpoints as individual optional contacts, each carrying its active source name. Apply §2 with \(g\le2p\). At least \(k/4-4p\) links can be kept, with even counts on each active ladder and on each passive stretch and with the retained graph connected.

For every paired set of passive endpoints delete the one gap between them. Use both links. On each active ladder pair the chosen sources in its longitudinal order and use the disjoint six-port strips. Each strip has three internal paths using at least one rung. With no chosen sources allow either two straight rails or two opposite caps. In a routing minimizing circuit count every strip lies in one circuit, by the four actual six-port pairings against any exterior pairing. An active ladder without sources also lies in one circuit by its two alternatives. Rail intervals between successive strips then force all the strips of one ladder onto the same circuit. Each retained edge joins occurrences of such circuits, so connectivity gives just one. This last deduction uses the physical matching property in addition to the determinant. It would not follow for arbitrary six-port replacements. The circuit has at least \(k/8-2p\) whole rungs, proving (2).

### Formal closure for the path version

Take an optimal system of at most h vertex-disjoint paths maximizing the number m of covered sites in the entire physical graph. Join its paths cyclically by one **formal** edge after each, in arbitrary order and orientations. Use only real paths for rungs and links, with interiors off the system. Take rails lying along the original paths. Suppose each designated rung has length at least D edges. The conclusion becomes
\[
                               k\le8m/D+16p.                    \tag{3}
\]

In fact every single simple circuit, including in the augmented graph, has at most m sites. If it uses formal edges, remove them. What remains is a packing of at most h paths covering all its sites, allowing singletons. If none is used break one edge. Each rung used in full accounts for at least D distinct edges on a single circuit. The proof of (2) works as written even if passive gaps skip formal edges. No dyadic test uses an artificial edge. In the fixed-end longest path version a single artificial edge requires that it **remain** on the comparison, which may not happen in this proof. One can protect its two ends by introducing an extra fixed name on its interior before applying §2, as explained next.

Subdivide the artificial edge once by a dummy vertex and give that vertex a name occurring once, with no eligible source there. The vertex always has its two original edges retained. It is already a single visit and cannot break the one-circuit proof. Now \(g\le2p+1\) with at most \(p+1\) names, so \(g+2(p+1)-2\le4p+1\). The result is a single circuit through the prescribed two-edge dummy route. Deleting that route gives a physical path between the specified ends, hence at most m physical sites for a longest such path. This gives \(k\le8m/D+16p+4\). There is no parity assumption.

When k includes returns to a source's own ladder as in the six-port statement, charge these separately by the \(tA\) calculation there for at most t rungs per ladder. All applications here use the distinct-ladder part only.

[Finite tests](check_linear_word.py) with [receipt](check_linear_word.txt) check both selection models against literal connectedness, parity and the sharp examples. The older [local matching verifier](check_even_word.py) is unchanged.
