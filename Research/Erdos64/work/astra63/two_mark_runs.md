# Short runs of contacts outside a least two-mark linkage

Use the [two-mark assumptions](two_mark_contacts.md),
including triangle exclusion in \(W\). Take a minimum
linkage, oriented from the two sources toward the sinks.
For each vertex outside its two rails \(P,Q\), record
its adjacent sites on the rails. There is at most one
per rail.

**Claim.** There is no simple path on six vertices
outside the rails each of which has a rail neighbor.
On five vertices, up to reversal and exchanging rails,
the only possibility is
\[
                     P_i,P_{i+3s},Q_j,Q_{j+3s},P_{i+3s}
                       \quad(s=\pm1).
\]
In particular on such a path no site touches both rails.
Every cycle outside the rails contains a vertex having
at least three neighbors off the rails and no rail contact.

## Local comparisons

Call the path sites positions and choose one rail label
per site. The [single-rail table](two_mark_contacts.md#the-remaining-tree)
works unchanged with path distance \(t\), whether or
not the path induces a tree. At distance two the only
possible gap on the same rail is **one**, since the
overestimate four there gives an actual octagon.
Adjacent same-rail labels differ by three.

Two subpaths on disjoint position intervals, each
joining labels on different rails, give two crossing
routes between the rails by including the edges to
their labels. If their total length is \(h\) and
the two rail gaps are \(p,q\), they close a cycle
of length \(h+p+q\), even when a gap vanishes.
With strict inversion in the rail orders they also
give a linkage change \(h-p-q\), using prefixes
on both rails to the lower attachment indices and
the two opposite suffixes. All linkage changes are
nonnegative, and any two changes including zero
cannot differ by one or two.

## Words of five positions

A monochromatic triple cannot occur by the one- and
two-step gaps. Alternation on four positions would
give \(h=6,\ p=q=1\), an octagon. Also \(PPQPP\)
cannot occur. Normalize the first two \(P\) indices
to \(0,3\), allowing simultaneous reflection of both
index orders. The fourth is \(2\), since \(4\) is
excluded by the distance-three column from the first.
The last is then \(5\) or \(-1\), excluded respectively
by distances four from the first and three from the
second.

The remaining words up to symmetry are \(PQPPQ\)
and \(PPQQP\). In \(PQPPQ\) normalize the labels to
\[
                       P_0,Q_u,P_1,P_{-2},Q_v,
\]
using again the distance-three column. Here \(P_0\)
is a translated origin. The first and third positions
give linkage change three. Put \(d=|v-u|\), belonging
to \(\{0,1,2,5\}\). For \(d=0\) the first two and
last two positions give a cycle of length \(6+2=8\).
For \(d=1\) the two \(Q\) positions give change four.
If \(d=2,5\) and \(v>u\), the two end pairs give
inversion change \(6-2-d\), forbidden. If \(v<u\)
take the first two sites and the last three, giving
inversion change \(7-1-d\), either four or one.
This excludes the word.

In \(PPQQP\) write
\[
                       P_0,P_3,Q_u,Q_v,P_y.
\]
The distance-four column against \(0\) together with
the distance-three column against \(3\) leaves
\(y=1,3\). The first gives changes five and three
using the last position against the first two. Thus
\(y=3\). If \(v<u\), the first three and last two
sites give inversion change \(7-3-3=1\). Therefore
\(v=u+3\). This proves the five-position description.

No two of the four words \(PPQQP,PQQPP,QQPPQ,QPPQQ\)
differ in just one letter, so a double contact is
impossible there. For a six-site word, checking its
two five-site windows leaves only \(PPQQPP\) and
\(PQQPPQ\) up to exchanging rails. In the first word
the two inner \(P\) labels agree, and the first pair
and the last pair each jump in the direction of the
middle \(Q\) pair, using the second window in reverse.
Hence the outer gap is six, a linkage change one
at path distance five. In the second word the first
and fourth positions on \(P\) carry equal indices, as
do the third and sixth positions on \(Q\), numbering
sites from one. The first three and last three sites
then yield two crossings of length four with identical
rail ends, a physical octagon. This proves the six-site
exclusion. A five-cycle is also
impossible since the five-site word gives a monochromatic
triple around the join. Shorter cycles are excluded
by the hypotheses, proving the last assertion.
