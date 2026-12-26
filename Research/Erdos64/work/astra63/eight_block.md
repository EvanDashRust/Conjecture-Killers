# Powers of two at least eight in an intact finite block

Let \(B\) be simple and 2-connected, with distinct poles \(u,t\). Mark every bivalent vertex other than the poles D or W. Forbid simple paths of lengths two and six between distinct D's, adjacent W's, and three W neighbors at any site. Require no cycle of length four, eight or sixteen. Use one more exclusion from [contact entries](contact_entries.md#which-finite-openings-are-removed) when specified below.

**Claim.** If all simple \(u,t\) lengths are congruent modulo eight, \(B\) contains a six-cycle formed by two internally bivalent three-edge strands joining a pair of poles. The four open sites consist of one opposite D pair and one opposite W pair. Either there is a simple exterior return between those poles, meeting the cycle only at its ends, or \(B\) is this cycle with poles \(u,t\). The exterior-return version is excluded by the finite contact test, and in the latter case one open D is at distance two from \(t\), impossible if \(t\) is also marked D.

Consequently under that contact rule and the mark at \(t\), the difference gcd of the \(u,t\) paths is nonzero and is not divisible by eight. No assumption is made about the position of the spare \(w\).

## An innermost opening

Use the [rooted decomposition and bands](clean_strands.md#decomposition-and-clean-pieces) and [interior weight lemma](interior_weights.md). Root at an extra \(ut\) edge. As in [the block test](residue_block.md#taking-the-innermost-piece), take a deepest nonseries node. Its strands are true simple paths with bivalent interiors, avoiding the two original poles internally. Its two poles may be unmarked. By substitution all through lengths agree modulo eight.

Three successive D,W sites on a strand can only read WDD, DDW or WDW. Four can only read WDDW. Five are impossible. Thus each strand has length at most five.

In a parallel node all strand lengths agree, as they agree modulo eight. Consider two. Lengths one, two and four are excluded by simplicity and dyadic cycles. Two fives have a six-edge D,D path through one common pole from the two sites at distance three. For two threes, on each strand a D is necessary. There can be only one D adjacent to each pole. Thus each strand has one D and they are at opposite positions on the resulting cycle. This is the claimed pattern. If there is an exterior edge or path, some exterior return joins the poles, since the four open sites have degree two and \(B\) is 2-connected. Otherwise \(B\) is just this cycle, and the original terminals must both be its poles.

It remains to exclude a rigid node. Its internal band strands have length divisible by four, hence exactly four. Their three open sites include a D at the center. We use just the first band \(X\) and its real end pole \(a\), allowing another real end in the one-band case. Write \(A\subseteq X\) for the sites with an arm to \(a\). The open skeleton has at least two such arms. In a multiband case the two seam edges to the next band have distinct ends here.

The internal skeleton \(X\) is bipartite. Indeed any internal cycle has two disjoint links to the local poles in the local 2-connected opening. The two arcs between their hits must have congruent prices modulo eight by fixed continuation and substitution. As each internal edge has price four, the two arcs have the same number of edges modulo two. A four-cycle of \(X\) would give a physical sixteen-cycle.

## The end arms

The arms from \(a\) have lengths congruent modulo four. To compare two arms, from their tips take internal paths to the same exit site, where the same opposite arm or chosen seam and tail is used. Internal paths cost multiples of four. In fact when two arm lengths are equal their tips lie in the same bipartition class of \(X\), by the congruence modulo eight.

* Two unit arms are impossible. At each tip take the D center of an incident internal strand. These centers are distinct because the tips are in the same class and hence nonadjacent. The path through the two arms has length \(2+1+1+2=6\).
* A unit and a five are impossible. Use one such D center at the unit-arm tip and the D at distance three from \(a\) on the five. Two fives are impossible as before.
* Thus all the arms at \(a\) have the same length, either two, three or four. They put actual D or W neighbors at \(a\), so \(|A|\le3\), and the sites of \(A\) are in one bipartition class.
* For length three, the first position on every arm must be W. A D there could use another length-three arm, continuing two edges to its internal center D, for a path of length \(1+3+2=6\). Hence every length-three arm has D next to its band vertex.

These deductions apply separately at both real ends in a single band.

## Orient the internal strands

Every site with three incident internal strands or real arms has a D neighbor and two W neighbors, since these three neighbors are bivalent and more than one D or more than two W is impossible. No site has more than three such incidences. Call such a site full. At a site, at most one internal strand can have a D at distance three, by the six-edge test.

On any internal edge between full sites exactly one of its two near-end positions is D. Both are impossible at distance two along it. If neither were D, use the D neighbor at each endpoint, outside this strand, to make a six-edge path. They cannot be the same D, since the near neighbors being used belong to other strands or actual arms with private interiors and the logical skeleton is simple. Orient this edge from the D end. At a full site there is at most one outgoing and one incoming edge of this kind.

For a single band every site is full. Thus \(X\) is a path or a cycle. On a path the ends each need arms to both real poles. An adjacent vertex can have neither arm by the bipartition property, so cannot have total degree at least three. On a cycle there is one incoming and one outgoing strand at every site. Its required arm must therefore have a W next to the site. A length-three arm is impossible. A length-four arm must have W also at its terminal end, since another D at distance three from the site is forbidden by the incoming strand. A length-two arm also has W at its terminal. Thus at most four arms are available over both terminals, whereas a bipartite cycle other than a square has at least six sites.

For several bands, only the two seam sites of the first band can fail to be full. Write \(Z\) for the nonfull sites there. Each of these has just two internal or actual arm incidences, since its seam supplies at most one further edge. Any site with three internal neighbors must be adjacent to \(Z\) by the orientation bound. Every vertex of internal degree one has a real arm and a seam incidence, so lies in \(Z\).

If \(X\) is a tree, both its leaves must use the two seam incidences. Hence it is a path. Every site needs an arm at \(a\), contrary to independence of \(A\).

Otherwise let \(P,Q\) be its bipartition with \(A\subset P\), and set \(z_P=|P\cap Z|,\ z_Q=|Q\cap Z|\). Each side has at least three vertices. Every site of \(Q\) outside \(Z\) has three internal neighbors and must see \(P\cap Z\). Hence
\[
          3\le |Q|\le z_Q+2z_P,\qquad z_P+z_Q\le2.
\]
There are only two possibilities.

* \(z_P=z_Q=1\). Then \(|Q|=3\), so a six-cycle uses all three sites of \(Q\). The site in \(P\cap Z\) must see both full sites of \(Q\), so has degree two internally. Every further site of \(P\) off the six-cycle has internal degree at most one, since any two sites of \(Q\) already share a neighbor on that cycle and a square is prohibited. But such a leaf would have to be the site of \(P\cap Z\), impossible. Thus \(|P|=3\) too, and the full sites of \(Q\) cannot have three neighbors without making a square.
* \(z_P=2,\ z_Q=0\). Every site of \(Q\) has three neighbors and no site of \(P\) can have three. So \(P\subseteq A\cup Z\), giving \(3|Q|\le2|P|\le 2(3+2)=10\). Again \(|Q|=3\) and a six-cycle uses all of \(Q\). An extra site on \(P\) has degree at most one by the same no-square test. Each of the three sites on \(Q\) needs an extra neighbor outside the cycle, since a chord gives a square. This requires at least three leaves, impossible.

This excludes rigid openings and proves the claim. The only use of a mixed contact exclusion is the hexagon with its exterior return. As stated, that exclusion is imported in its finite-footprint setting and is not deduced from the bare D,D and W rules.
