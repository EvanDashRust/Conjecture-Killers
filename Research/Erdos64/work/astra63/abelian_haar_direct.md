# Direct proof of the abelian three-shift case

31 December 2026 UTC. A short alternative to the three-edge part of the metabelian certificate, for [nilpotent Haar graphs](nilpotent_haar.md#2-the-haar-graph). The 16-word below comes from the theta entry of [the original certificate](abelian_circuit_witnesses.json). The argument only uses its explicit word, without its child tree.

Let a Haar graph have distinct shifts \(s_0=0,s_1=x,s_2=y\) in any additive abelian group. Read words from the left part by adding the indicated shifts at odd-numbered steps and subtracting at even-numbered steps. Call \((a,b)\) a relation when \(ax+by=0\), and put
\[
                      N(a,b)=\max(|a|,|b|,|a+b|).
\]
Then the shortest dyadic is four if the minimum nonzero relation norm is two, eight if the minimum is three or four, and sixteen otherwise. The last case includes no nonzero relations.

Indeed the signed count triple \((-a-b,a,b)\) sums to zero. Its entries are the signed counts for the three shifts in an even word of displacement \((a,b)\). The sum of the positive coefficients equals \(N(a,b)\). Relabeling the shifts and translating to make the first shift zero preserves the Haar graph. It permutes the signed counts and does not affect the relation condition or this norm.

Distinctness excludes norm one. For a shortest relation of norm two or four, order the positive coefficients as a list of labels with multiplicity and do likewise for the negative ones. Interleave the lists to get a closed word of length twice the norm. Every proper nonempty even subword has positive norm equal to half its length because the positive and negative label sets are disjoint. There is no repeat before closure by minimality.

At norm three, up to permutation and sign the only possible triples are \((0,3,-3)\) and \((-1,3,-2)\). The following two words have the corresponding displacements. The last column lists the only same-part differences of norm above two before the return, up to sign.

| Displacement | Word | Possible large difference |
| --- | --- | --- |
| \((3,-3)\) | \(12101202\) | \((3,-2)\) |
| \((3,-2)\) | \(10101202\) | \((3,-1)\) |

In each case that difference equals the word displacement plus \((0,1)\), so is nonzero in the group. For direct checking the left positions of the first word are \((0,0),(1,-1),(2,-1),(3,-2)\), its right positions are \((1,0),(2,-1),(3,-1),(3,-2)\). For the second word they are \((0,0),(1,0),(2,0),(3,-1)\) and \((1,0),(2,0),(3,0),(3,-1)\). Thus these returns are simple if there is no shorter relation.

A balanced four- or eight-letter word cannot be cyclically nonbacktracking. For four, each positive step is adjacent to both negative steps, including one of its own label in a balanced word. For eight, some label occurs positively at least twice, blocking at least three of the four negative positions. That label must also occur negatively twice. Thus the bounds above also exclude shorter dyadics, since any closed word of length at most eight with nonzero count triple supplies a relation of norm at most four.

Finally the word \(1212102120210102\) has zero displacement. Before its return the left positions are
\[
       (0,0),(1,-1),(2,-2),(3,-2),(2,-1),(2,0),(1,1),(0,1),
\]
and the right positions are
\[
       (1,0),(2,-1),(3,-2),(3,-1),(2,0),(2,1),(1,1),(0,1).
\]
Each list has distinct pairs, with the spread in each of \(a,b,a+b\) at most three. In the remaining case the images are therefore still distinct within each list. This is a simple physical 16-cycle.


[Local controls](check_haar_geometry_control.py) and [receipt](check_haar_geometry_control.txt) check the signs of the 54 small relations and the sixteen-letter placement. They also multiply the words for the separate nonabelian Haar argument in both nonabelian groups of order 27 and sample larger Heisenberg groups.
