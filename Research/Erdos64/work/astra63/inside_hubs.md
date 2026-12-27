# Cycles cannot all be hidden inside the contracted stars

Use the actual-minimum structure of [the two quotients](weighted_second_quotient.md). Assume the true circuit estimate
\[
              \sum_{e\in C}p_e\le L|C|
\]
for every real logical cycle C in G, with \(L\ge1\). As in [the forest estimate](low_forest_cost.md#supplying-a-real-closure-inside-every-large-triangle-cluster), this is available for fixed true-slot constants or at fixed child bound. It is strictly stronger than a total mean bound. Fix one central anchor o in each contracted J group.

**Claim.** The number of original anchors in a group need not be bounded a priori, but every simple logical path within it has bounded order in terms of L. After deletion of o the remaining components in the group even have bounded total order individually. This applies to a large contracted hub in a nonsaturated part as well as to a triangle fan. No exterior marker is used.

## An alternating row

Apart from its F-star, the only interior edges of the group are the positive links from low doubled leaves to two different F anchors. After deleting o every remaining central F leaf and every low doubled leaf therefore has degree at most two within the group. The remaining graph is bipartite with these two parts.

Take any simple path there containing \(j\ge2\) F leaves in order. Each consecutive pair uses one intervening low doubled leaf x. The real quadrilateral from o through this pair and x and back to o has two positive slots and two F edges. By the signed cycle bound both F charges are zero. Every slot on the path between the first and last F leaves and every spoke to o thus has maximum at most \(4L\). In particular none of these spokes is bare. Each has a genuine power price \(p_i\) which is **even**. Indeed if a spoke has k ordinary pieces, its zero charge gives k paid units, so the minimum is at least two. Identify the ends to get a smaller one-defect comparison, or use price two for a common neighbor. A power is forced on a real passage. The individual spokes have private interiors and different ends off o.

Choose an even power \(16L<D\le32L\). On any consecutive run of r F leaves with only bare two-step connectors, write the two lists
\[
                   2i+p_i,\qquad 2i-p_i+D,\quad 0\le i<r .
\]
They are all different. As in [the signed position proof](long_folded_path.md#counting-the-physical-collisions), a coincidence in one list would close at twice the larger power, and a coincidence between lists would close at D. The arm prices are at most \(4L\), so the latter equality fixes the order. The two entries at one site cannot coincide. All the numbers are even in an interval with at most \(r+D/2\) even positions. Thus \(r\le D/2\). No estimate of the order of the slot interiors is required. The missing price-one option is important for this use at every second site.

## Advancing the far endpoint

Fix for each two-step connector a baseline price \(b_i\le8L\) which can be raised by one whenever at least one of the two links is nonbare. Use the [ordinary unit input](unit_passage.md) on one child for this, keeping all other choices fixed. At endpoint rank \(u\ge2\), starting at rank one, the real cycles through o have every price in
\[
                 [A_u,A_u+q_u],\qquad
      A_u=p_1+p_u+\sum_{1\le i<u} b_i ,
\]
where \(q_u\) is the number of such adjustable connectors in this prefix. No unused spoke is required. The previous run bound gives \(q_u\ge 2u/D-1\), and \(|A_{u+1}-A_u|\le12L\).

Set \(m=(D/2)(\lceil12L\rceil+1)\). If \(j\ge m\), all the displayed intervals from rank m onward overlap consecutively. We have \(A_m\le8Lm\) and \(A_j\ge2j\). Thus \(j\ge8Lm\) would yield a true dyadic cycle. Put \(R=\lceil8Lm\rceil\). Every component after removing o is a path, isolated site or cycle, with a simple spanning path. It has at most \(2R+1\) vertices by alternation. A simple path through o therefore has at most \(4R+3\) vertices in the whole group.

## What survives in the second quotient

Let \(K=4R+3\). Every simple logical cycle of G of length greater than K contains a single edge between groups. Its projection on J after omitting group-internal traversals is a nonempty closed trail on distinct single edges. In particular it contains a simple cycle of J of length at most the original length. More precisely, cutting at the single edges shows that the number of single edges in the trail is at least the original length divided by K, since every intervening section has at most K vertices. It would be incorrect to assign that lower bound to one simple cycle of J.

Whenever the [bounded-patch extraction](priced_envelopes.md) applies with the fixed true-slot hypotheses and the full comparison license, request logical circumference at least \(K+1\). Its linear collection of disjoint bounded patches gives linearly many **edge-disjoint bounded cycles of J** by choosing one long cycle within each patch and using the preceding projection. Equivalently use the one-patch version repeatedly, forbidding the previously used sites up to a sufficiently small fixed fraction. The upper size threshold then depends on the fixed K. This last deduction uses the stated extraction inputs, not just a mean on slots. It does not assert vertex disjointness after projection: different cycles can visit different original sites of one large group.

Combined with the [feedback bound](low_forest_cost.md), this excludes a source of false coverage in transferring results about G. The feedback bound pays for vertices but allows arbitrarily long cycles, whereas this projection keeps bounded length and permits shared quotient sites. Neither assertion caps all unsaturated cyclic quotients.
