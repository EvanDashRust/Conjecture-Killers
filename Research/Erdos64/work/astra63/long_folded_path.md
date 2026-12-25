# Long folded paths bound the switch modulus

This is a physical-graph argument conditional on the stated fold and smaller-order tests. It is useful even when the order of an individual edge expansion is unbounded. No asymptotic assumptions on the parameter g or a girth bound. No Lean claim.

## Statement

Take a chain of r two-root slots with distinct successive anchors. Slots are disjoint except for consecutive common roots. Each consists of a unit edge or a through graph 2-connected upon inserting the root edge, with optional components at its internal sites, as in [nested power spokes](nested_power_spokes.md). All nonroot sites, including the attached components, have at least three neighbors counting their edges to external labels. There is no requirement at the chain anchors. Suppose each slot has at most B sites including its roots and attachments, not counting the labels. Assume the following.

* Folding all labels to one extra vertex z leaves the **whole chain** simple and dyadic-free. In particular each nonroot site has at most one label edge. We retain no label edges at chain anchors.
* Every nonempty simple graph of order at most \(100 B+100\) with minimum degree two and at most one bivalent has a simple dyadic. This is a hypothesis. The slot argument uses only local comparisons.
* There is \(H\ge 1\), \(g=H/\gcd(H,2)\), such that all simple through lengths within any slot agree modulo H and each is a multiple of g. Different slots need not agree with each other.

Then
\[
                         g<100\quad\text{or}\quad r<100B.
\]
In particular the modulus can be bounded **independently of B** in a long chain. The proof uses Vivian's signed position idea, the [band theorem](clean_strands.md#decomposition-and-clean-pieces) with its [interior-link proof](interior_weights.md), and the two uses of smaller-order comparisons in [nested power spokes](nested_power_spokes.md). There is no requirement that H have an odd factor in this argument.

## Choosing the actual passage

Suppose \(g\ge100\). In each slot root the reduced series, parallel and rigid decomposition at the additional root edge. Every opened subpiece inherits congruence of its through prices modulo H by holding the rest of the passage fixed. All nonpath subpieces have bare degree at most two at each pole, by the pole argument of the nested-spoke note. To recall the justification, a nonpath has a nonbridge block and needs at least three nonpole bivalents by the [fixed two-spare step](fixed_two_spare_step.md), since H exceeds two. These give at least three incidences to z including their attachments. If a pole had bare degree at least three, leave the other one if of degree at least two or remove it if a leaf. With the marks and attachments in place there would be at most one bivalent, violating the test. The argument needs only \(H>2\), not the odd factor of the other note. In particular each parallel node has exactly two arms and each arm has just one incidence at either end.

At a series node use all links in order. At a parallel node use the arm with the larger **maximum** length, breaking ties arbitrarily. At a rigid node use one entry and one different exit in every band. This is possible from first band to last. The two available exit links always have distinct ends in the current band, including in the last band by simplicity at the last pole. The incoming link fixes a single entry. Join entry and exit by a simple internal band path using connectivity. This gives a simple passage, using **at least one internal link per band**. Apply the rules recursively to the traversed links. The resulting physical path P has length t, with \(t\ge rg\). All slot interiors, child expansions and attached branches used at distinct places are private. The anchors occur once each.

## Paying for the omissions

On P mark the following intervals, using physical edge coordinates.

1. Mark each traversed link internal to a band at a rigid node. Its length is zero modulo g by the band theorem (\(H\mid 2w\)), so at least g. If there are j such links at this node, its passage has at most 2j internal skeleton sites, since a band with k internal links on the passage contributes \(k+1\le2k\). Allow these sites and both poles to be unserved, at cost at most 4j.
2. At a parallel node at which the unused arm is just a path of one or two edges, mark the chosen arm. If the short price is a, the chosen price is congruent to a modulo H. The chosen price cannot be a, by simplicity for one and square exclusion for two. Hence its length is at least g and has residue 1 or 2 modulo g. Allow both poles to be unserved.
3. Allow all \(r+1\) chain anchors to be unserved as well.

For each of the three residues separately these intervals are laminar on edges. Distinct marked intervals of that residue have either disjoint edge sets or **strict** containment. Indeed in the recursion on a passage, the links used at an S or R node partition its edges with at least two nonempty parts. At a P node just one arm is used, but two P nodes cannot be consecutive, and at a rigid node an internal link omits both extreme links. A marked internal link may itself open at a P node with the whole interval, but then the two residues would be different.

Each family has at most \(2t/g\) intervals. Leaves and nodes with just one maximal child each pay for g distinct edges, using the whole leaf or the difference of the two lengths in strict containment. These payments are disjoint. Nodes with at least two children number at most the leaves. Thus even counting omissions with multiplicity, the number of unserved sites is at most
\[
           4(2t/g)+2(4t/g)+r+1\le 17t/g+1.
\]

## Supplying every other position

At every site not excused above with bare degree two take a power spoke to z (allow 1 and 2), direct or through its attachment as in the nested-spoke proof. At a site with an unused bare incidence, trace it to the first unchosen link or arm. Since it meets P at this site, it must either arise at a rigid skeleton site or pole, already excused, or be in an unchosen parallel arm at its pole. The remaining parallel arms available here have at least two label incidences, since a path has length at least three and a nonpath has at least three nonpole bivalents. Delete the opposite pole and merge the near pole with z, using only this arm with its own attachments and marks. A common neighbor gives price two. Otherwise the merged degree is at least three and only the former neighbor of the deleted pole can be bivalent. A forced dyadic must open between the merged preimages. This gives a power spoke missing the rest of P.

The spokes have lengths \(a_i\le B\), indexed by positions i on P. They are disjoint except at z, with the possible exception of a **matching** of pairs assigned the same unused arm from opposite ends. Nested unused arms do not overlap because the inner decision lies inside the chosen outer arm. Endpoints of a matched pair are in one slot and at distance at most B. Thus for any distinct, nonexceptional i,j, the number \(a_i+a_j+|i-j|\) is not dyadic. Indeed the two spokes and the actual intervening subpath would form one simple cycle.

## Counting the physical collisions

Choose a power of two \(4B<C\le8B\). For each served site write the integers
\[
                            i+a_i,\qquad i-a_i+C.
\]
An equality in either list alone would give the prohibited price twice the larger power, unless the pair is exceptional. A cross equality would give C and require separation at least \(C-2B>B\), so is impossible even for an exceptional pair. Each exceptional pair can lose at most one distinct value, since the two same-list equalities are incompatible. With m served sites there are therefore at least \(3m/2\) distinct integers, all between 1 and \(t+C\). But
\[
       m\ge t-17t/g\ge0.83t,\qquad 1.245t\le t+8B,
\]
which in fact gives \((g-51)r\le16B\) by the unrounded inequality and \(t\ge rg\), impossible for \(r\ge100B\).

This argument does not fold an arbitrary path for free. In a dyadic-free physical host, if the fold fails with simple label incidences, it produces a physical power path between two different labels. For disjoint such witnesses the number at any price is at most a constant times the number of labels, by the [projection argument](many_hubs.md). The separate task of obtaining a long path with the prescribed slots and an honest simultaneous fold is essential.
