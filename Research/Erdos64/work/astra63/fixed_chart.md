# Choosing four ports before choosing the traversal

Let \(K\) be finite, connected and simple, with disjoint sets
\(L,R\) of at least two vertices each. Require the following.

1. Every component after deleting one vertex meets both surviving
   sets.
2. The only possible sets of size at most two meeting every path
   between the sides are whole sides. Such a deletion may include
   members of either side.

**Selection lemma.** There are two-element subsets of the sides
whose only separators of size at most two are the two entire
selected subsets. In particular [two complementary charts](chart_ports.md)
can use the **same four ports**, even for arbitrarily large sides.
Other ports can be internal to the paths. This strengthens the
[earlier selection](overlap_inner.md#selecting-both-sides).

If \(K\) has a cutvertex, take two leaf blocks. Away from its
articulation each contains a site on each side. Select one of each
there. The two local routes avoiding their articulations are
disjoint, so a separator needs one site in each leaf interior.
These sites must be local endpoints by 2-connectivity of each
leaf block. Deleting opposite types leaves the other two joined
through the block chain, even for coincident articulations.

Now \(K\) is 2-connected. If \(|L|,|R|\ge3\), first select
two left ports \(a,b\) as in the earlier selection. For detail,
maximal nonempty sets outside \(R\) with just two external
neighbors are disjoint and nonadjacent. For nonempty intersection
use submodularity of the external neighbor count (closed neighborhood
size minus size), and the lower bound two for union and intersection.
For disjoint adjacent sets the union loses at least two of the four
boundary incidences, again contradicting maximality. Choose from
two different such maximal sets meeting \(L\), if possible. If
just one meets \(L\), take one there and one outside it and its
boundary, available by condition 2. If none meet \(L\), take
any two. A two-site separator against all of \(R\) other than
\(\{a,b\}\) would put one choice in a maximal set of this
kind and the other in it or its boundary, impossible. Indeed take
the union of the surviving choices' components, then enlarge.
If one side already has size two, call that side \(\{a,b\}\).
Thus we have reduced to this pair against \(R\). If \(|R|=2\)
we are done.

If two components of \(K-\{a,b\}\) meet \(R\), select one
target in each. A deletion of one left port and one more site
leaves the untouched component connected to the other left port.
Two deletions missing the left ports must remove both targets,
because each has access to the left pair after any one deletion
within its own component, by 2-connectivity and stopping at
the first left port.

Otherwise all targets lie in one component \(U\). Form
\(J=K[U\cup\{a,b\}]-ab\). Each surviving left port can use
any path up to the other in the original graph, so extra components
are irrelevant when testing whether any surviving left port reaches
a target. More precisely only the part after the last left port
of such a path is needed, and lies in \(J\). Adding \(ab\)
makes \(J\) 2-connected by the one-deletion test in \(K\).
Thus \(J\) is a chain of blocks from \(a\) to \(b\), each
edge lying on a path between them via a cycle with \(ab\).

If there are several blocks, each end block contains a target
off its junction. Otherwise deleting that junction and the
opposite left port would separate all targets from both. Choose
one such target in each. The leaf-block argument now applies
in \(J\), using \(a,b\) as the two selected left sites.

In the remaining case \(J\) is 2-connected. Consider the maximal
nonempty **proper** subsets of \(U\) with two external neighbors
in \(J\). The same uncrossing proof works unless the union
of two of them, say \(P,Q\), is \(U\). Each then has a
neighbor in \(U\) outside itself since \(U\) is connected.
Each must therefore see exactly one left port and they see
opposite ones since \(a,b\) both meet \(U\). Say \(P\)
sees \(a\). All neighbors of \(a\) are in \(P\), since
\(Q\) misses them and \(ab\) is absent. The unique boundary
site of \(P\) inside \(U\) separates \(a,b\) in \(J\),
a contradiction. Thus the maximal sets are disjoint and
nonadjacent. Select two targets as in the first selection.
The boundary of a proper set in \(U\) cannot be \(\{a,b\}\),
so it cannot cover all targets together with the set itself.
A bad separator for the selected targets would leave a nonempty
union of target components strictly inside \(U\) (the whole
of \(U\) has boundary \(\{a,b\}\)), contradicting the choice.
This proves the lemma.
