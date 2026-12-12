# A necessary interior separator in the disjoint critical core

Consider the physical core \(K\) of a two-terminal graph
\(Y\), with disjoint left and right mark sets \(L,R\)
of sizes at least two. The local assumptions below suffice.

* The finite simple graph \(K\) is connected, contains no
  square or octagon, and every component after one deletion
  meets both surviving mark sets.
* Each mark has a private arm to its own terminal outside
  \(K\). A bare arm is an edge of minimum one and surplus
  zero. Every nonbare arm has integral surplus at least one.
  Denote the minima and surpluses by \(a_i,\sigma_i\)
  on the left and \(b_j,\tau_j\) on the right.
  The terminals lie outside \(K\), and \(Y\) has no square.
* For an integer \(d\ge8\), all simple paths in \(K\)
  between \(i\in L\) and \(j\in R\), including those
  through other marks, have lengths \(h\) satisfying
  \[
       z_{ij}\le h\le 2z_{ij}+3-\sigma_i-\tau_j,
       \qquad z_{ij}=d-a_i-b_j .
  \]
  For example these bounds follow from shortest terminal
  length \(d\) and longest at most \(2d+1\) when arm
  maxima are twice their minima minus one plus surplus.
  Use both short arms, then separately both long ones,
  with the same core path.

**Conclusion.** The core is 2-connected. There is a
two-site separator of its two mark sets different from
both whole sides. As usual a separator may include marks.
When every terminal path projects to a crossing, this
also gives a physical separator of the terminals.

## The four sites that cannot exist

Suppose two marks on each side can be selected so that
the only sets of size at most two meeting all crossings
between the selected pairs are the two selected pairs.
Unselected marks may occur internally. Label the selected
sites \(a,b\) and \(c,e\) so that the
[complementary charts](chart_ports.md) omit \(ac,be\).
Use shortest proper lengths \(m_{ij}\), avoiding the two
unused selected sites. These paths exist since the two
unused sites cannot be a separator. Set
\[
  p=m_{ac}+m_{be},\qquad q=m_{ae}+m_{bc},\qquad
  Z=z_{ac}+z_{be}=z_{ae}+z_{bc},\qquad
  \Sigma=\sigma_a+\sigma_b+\tau_c+\tau_e .
\]
The traversals of the three channels give actual simple
paths of lengths at least \(p+q-m_{ij}\) for \(ij=ac,be\).
Summing their upper bounds gives
\[
               p+2q\le2Z+6-\Sigma
                           \le2\min(p,q)+6-\Sigma .
\]
As \(p+2q-2\min(p,q)\ge\max(p,q)\), **both** matching
sums are at most six. If a selected mark on each side
were bare, the corresponding type would have
\(m_{ij}\ge d-2\ge6\). Its complementary entry costs
at least one, a contradiction.

Thus both selected marks on one side have nonbare arms.
Subtract one from each surplus on that side, leaving the
opposite surpluses and all minima unchanged. These are
nonnegative numerical parameters. On the four selected
sites the upper bound now reads
\[
                   h\le 2z_{ij}+2-\sigma'_i-\tau'_j .
\]
Apply the [weighted four-port calculation](weighted_chart.md)
**after its selection step**, using just the fixed quartet
and its two charts. That calculation uses no deletion
hypothesis on the selected sets beyond availability of the
charts and proper paths. It gives zero adjusted surpluses
on both sides and a physical two-edge route between the
two marks of each side. On the side where the surpluses
were unchanged the two arms are therefore bare. The route
together with their edges to the common terminal is a
square in \(Y\), impossible. The numerical adjustment
has not changed the physical graph.

## Selection and the cutvertex case

If \(K\) has a cutvertex, take two leaf blocks and select
one mark of each color off the junction in each block.
Both exist by the deletion hypothesis, so neither leaf
is a bridge. Local crossings avoiding the junctions are
disjoint. A separator of size at most two must use one
vertex in each leaf interior. Such a vertex must be a
local endpoint since the leaf block is 2-connected and
a replacement local route is allowed to use the junction.
Deleting opposite colors leaves the other two sites joined
via the junctions, even when these coincide. Thus the
forbidden quartet exists. Since the graph has at least
four sites, it follows that \(K\) is 2-connected.

If no interior separator exists, the
[fixed selection lemma](fixed_chart.md) again supplies
the forbidden quartet. A singleton separator is already
excluded by the one-deletion hypothesis. This proves
the conclusion.
