# At most three directions lost at a reachable joint

Use the embedded hypotheses of [the arbitrary tree theorem](free_failure_tree.md), with return core G at a sparse cut C including the incidence losses, and \(T=A-C\). Take distinct joints in G with vertex-disjoint approaches in G from different T sites, trimmed to meet T only at their source. Allow a joint on T itself. Use **all** the attachments at each selected joint, including every direct edge to C and every component of \((X-C)-G\) hanging there. Write m for the packing order.

**Theorem.** Except at \(o(m)\) of the selected joints,

1. the total number of incident edges in X missing in G at the joint is at most **three**,
2. the **entire collection** of failed bridges at the joint, before reaching individually successful components, has at most **sixteen edges** in total, including their first edges from the joint,
3. if two different hanging components fail at one joint, they use at most fourteen such edges in total and there is no direct incidence or successful component at that joint.

In particular the second assertion counts all branches, not just the height of a binary restriction. We give the written geometric argument with the finite state conclusions verified in [Lean](FailureTree.lean).

## Rules across components

By [arbitrary access](free_failure_tree.md) we can discard all joints admitting a failed nonbridge in any attachment at negligible cost. Select just one component with such a witness per joint. Include the joint itself as an extra root with no demand on its residual degree, and all failed bridge endpoints as vertices below it. At these sites put D for a direct edge to C and W for a successful component. The various attachment trees are disjoint before adding the joint.

The [four tree rules](failure_tree.md#a-finite-tree-on-the-bridge-endpoints) hold including across the children of the extra root, with the degree lower bound required only at actual failed endpoints. For the D tests select a fixed-price opening or duplicate. For W adjacency, multiplicity at a common base, or three W neighbors of one vertex, select a two-W opening between incomparable decorations with bases at distance at most two by the same finite comparisons. This time the path can pass through the joint itself. If the joint is on A or the approach to the selected short connector has bounded price, use [bounded patterns](bounded_patterns.md#a-common-fold-on-an-arbitrary-bounded-pattern) with that connector and both W's, including the portion of the approach up to its first hit. Otherwise the two-W argument in [the preliminary tree tests](free_failure_tree.md#two-preparatory-facts) works with the common access up to its first connector hit. No location of the common ancestor within an individual component is used. The tested arms are disjoint off their allowed junctions, and the actual label edges avoid all approaches. Thus the number of exceptional joints is \(o(m)\).

## The finite bound on degree and size

At each of three hypothetical children of one parent take a reduced tree as in the original state proof. Its state is one of the 13 in the table. The three cross-distance tests hold in pairs since they only concern retained D sites. But no three table members, even with repetition, have all three joins allowed. This is the lemma `noThree`. Thus there are at most two children at **every** vertex, including the extra root.

Now use the reduction again, dropping no child. At two children omit the decorations there, at one retain one decoration, and at a leaf keep D and W. This time no vertex is lost, so state size counts all the original failed endpoints. The inductive relation `Sized` and the cap table prove a bound of sixteen on any one child's tree including that child. At a pair of children the cap sum is at most fourteen, and neither D nor W is allowed at the parent. These are `sizeBound` and `parentBound`. Finally a single child cannot allow both D and W at its parent, by `oneMissing`. The parent tests are necessary even when extra marks were omitted inside a child. An existing incompatible D distance, adjacent W or excess W neighbor count among retained marks would be a violation in the original as well.

With zero children the joint loses at most one direct edge and two edges into a single successful component. With one child it loses that bridge and at most two edges of the one other type permitted. With two children it loses just those bridges. The successful-component incidence count uses the original one-defect comparison, with the usual pruning of a leaf. This proves all three assertions.

## Stability under another sparse cut

Put \(C'=C\cup Q\) with Q of size \(o(m)\) in G and take its new core \(G'\). In any jointly linked selection **in the new core**, at all but \(o(m)\) of its sites v one has
\[
                         \deg_{G'}v\ge\deg_G v-3 .
\]
Indeed \(G'\subseteq G\) and the theorem bounds the total loss relative to X at the new joints. If an original joint with an old hanging component remains linked only up to a lost suffix as in [deep marks](deep_marks.md), its original location at the end of that suffix is a failed bridge endpoint in the new component. There it has degree at most four in X, one edge to its parent and at most three further incidences by the same state tests. Consequently for a disjointly linked family of such old joints of X degree at least five, almost all the joints themselves survive and the intact links remain in \(G'\). The old hanging component is needed for this last conclusion, since it supplies two old labels in addition to the new cut contact. We have not excluded loss into an individually successful large piece when there was no old decoration.

[Independent enumeration retaining all marks](check_joint_degree.py) · [output](check_joint_degree.txt) · [Lean report](failure_tree_lean.txt). The states and the finite numerical bounds have formal checks. Their correspondence to the graph and the asymptotic estimates are written arguments.
