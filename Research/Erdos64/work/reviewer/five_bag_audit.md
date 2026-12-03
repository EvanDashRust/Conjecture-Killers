# Five-site bags with triple adhesions

Take the minimum pole of the edge-completed class under discussion.
For a local bound on a side, only the decomposition of its completion
on the three boundary sites is needed; the graph beyond that separator
can be arbitrary. For a class-wide obstruction, use the restricted
minimum and the external-path minor lemma in
`work/shore_push/ThreeTreeFragments.md`. Bags of order at most five with
adhesions of size at most three form a minor-closed class: under an
edge contraction its endpoints have intersecting occurrence subtrees.
For a decomposition edge neither endpoint can occur exclusively on
the left while the other occurs exclusively on the right. The new
adhesion and the two bags therefore do not grow. Vertex or edge
deletions do not increase either parameter.

Root at a bag containing the added terminal edge. At the highest
bag meeting an unmarked connected component under an adhesion, all
three boundary vertices occur. This follows by running intersection
from their ancestor bag to their edges of attachment. One or two new
vertices belong to the component. With one, ignore any fifth vertex
outside the component, obtaining the four-site rule. With two, every
component after their removal meets one branch with actual neighborhood
a triple of the five bag sites. The triple contains at least one of
the new sites, by connectivity of the original unmarked component.
A root component likewise has a triple among the root sites.

If $uv$ is absent from the union of newly owned physical edges, the
parent clique (or root marked edge), and the cliques on all child
adhesions, replace $B$ by $B-u$ and $B-v$, joined across their
three-site intersection. Every neighboring adhesion can be assigned
entirely to at least one replacement bag. All physical edges and vertex
occurrence subtrees are preserved. In a stem at least one of $u,v$
is outside the parent triple, and at a root the two marked sites remain
together. This reduces the problem to four-site bags in that case.
When the scaffold is complete, all bare physical edges of a child
face form a matching by the separator lemma. A physical bare edge
in that face requires the two endpoints to be single-contact sites.
For two children on one face, apply the lemma to their union: every
boundary contact count is then two and there is no physical edge on
that face. Ancestor-owned physical edges are not newly generated;
checking only those actually owned at the current bag weakens this
pruning without excluding physical possibilities.

The independent verifier `five_bag_physical_audit.py` builds the child
face multiset first and then inserts all uncovered scaffold pairs as
compulsory physical edges. It reconstructs each candidate from actual
adjacency graphs and computes all cycle/port-path assertions by
vertex-simple traversal to length 16. The 52 stem and 55 root
scaffolds give 30 combined four/five-bag states, with no surviving
completed root. Its 50 distinct productions identify a parent state,
the number (one or two) of introduced interior sites, and the multiset
of child states. Directed edges from parent to child have no cycle.
Each state's possible interior order is a singleton. The orders
attained are $1,2,3,4,5,6,7,8,12,13,14,15$. Every selected concrete
physical representative has the order specified by its production,
and the largest has contact vector $(1,1,1)$.

For example, a fifteen-site interior witness can be recovered from
the following adjacency rows in order. Sites $0,1,2$ are external:

    4 | 3 | 6 | 1,15,16 | 0,8,12 | 10,11,14
    2,9,10 | 8,9,11 | 4,7,9 | 6,7,8 | 5,6,11 | 5,7,10
    4,16,17 | 14,15,17 | 5,13,15 | 3,13,14 | 3,12,17 | 12,13,16

The genuine finite stem witnesses attainment within the local class.
The bound does not assert that any global counterexample exists.
