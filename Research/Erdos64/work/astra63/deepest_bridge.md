# A deepest failed bridge is excluded with just one bounded difference

Use [the embedded assumptions of the gate theorem](failure_tree.md) with the stated finite and asymptotic inputs. Allow the private approach from a to the original joint x to have arbitrary cost. Suppose it offers two prices at positive distance at most a fixed F. They may be very far from the cheapest approach. Use the original joint's block tree, direct label edges D and successful children W, testing descendants with their incoming joint restored as there.

**Theorem.** There are \(o(m)\) original records admitting a failed bridge with every child successful. In particular a deepest failed block, on any remaining positive family of failures, must be a nonbridge. In this theorem the price hypothesis is also sufficient on the two terminal arms of a selected opening separately, as in [the fixed-difference restriction](fixed_gate_restriction.md). No bound in terms of the largest price of the whole component is needed.

More generally in the conclusion of that restriction, the direct label y cannot have **a private physical access of cost one or two to the spare of the indicated largest child**, on a positive family. The access must avoid the child's module apart from the spare, use only this record, meet C just at y, and have interior off A. This includes the case in which the direct edge and that child have the same base, and also adjacent bases if there is no child lead. We prove this stronger assertion for a family satisfying those conclusions.

For a bridge there is just one nonentrance site. All the successful children and all direct edges considered at this block are based there. Thus the stronger assertion implies the theorem. The proof of the restriction uses a deepest choice only to assure success of every child. It therefore applies to any one block per record with that property and a failed fold.

## The data retained across scales

Argue on a positive family from [the restriction](fixed_gate_restriction.md), assuming the indicated short access. We recall the properties used. The power openings were oriented with tail y, private at each opening price. A reference, when needed at off-packing y, is already set aside. From a to \(w=w(y)\) there is a main spectrum of maximum \(p'\), with a fixed difference f after thinning. Distinct y's give distinct w's. Set
\[
           P=2^{\lfloor\log_2 p'\rfloor},\qquad L=\log_2(2P).
\]
These P tend uniformly to infinity. The main rungs satisfy (1) of [the extra-run calculation](neutral_extra.md), since the shortfall bound there can be taken with any fixed logarithmic exponent. Their two tips can reach the successful module, with access costs \(O(P)\). Its two actual label sites on A are separate from **all** the y's, a's and w's. Write Q for its largest child arm maximum. Then
\[
       Q>P^2 L^j\quad\text{for every fixed j eventually},\qquad
       \log_2(2Q)=O(L^3).                                       \tag{1}
\]
Each label has price greater than P from either tip. Any occurrence of a given y at this scale has one of \(O(L^3)\) possible opening powers, by the bound \(c^2+2Q\) in that restriction. Thus there are \(O(L^3)\) occurrences per y at P. We will not charge one full copy of C per P.

For reference we record a stronger count on the **child labels**, without a density assumption at P. At this scale all the different child labels together number
\[
                              O(m L^3/P).                       \tag{2}
\]
Indeed split into \(O(L^3)\) classes with distinct y. In each class the main tips are private and the supports have the required privacy including references. Orient consistently by splitting into two classes. The bin pairs at \(P/128\) have degree \(O(1)\) by the same-path span bound \(3P\). Split the bin graph into constantly many matchings. On each matching use the six-terminal forest on both choices of child label, charging two extreme ranks per ladder separately as in [the preparation of lists](neutral_extra.md#preparing-the-lists-and-the-two-expensive-ends). This proves (2), including lists of bounded size.

## A different occurrence at a cheaper scale

Fix P. Call a record here exposed if there is any other record of this family at the **same y** with \(Q_{\rm other}\le P\). We claim that all exposed records, summed over P, number \(o(m)\).

At fixed P take one of the \(O(L^3)\) classes of exposed records with different y. Give each the cheaper child of one such other record. From w we can reach that child's spare at cost \(O(P)\). Indeed if w is y, use the other record's short access. Otherwise traverse the reference from w to y first. Its price is at most \(p'\) by construction. The reference record was removed from the family before choosing the other occurrence, so the two parts meet only at y. Off-packing y may be internal to this extra path. With y distinct in the class the chosen other records and the references are private. None of the chosen other records is a main record here by (1).

Continue from the spare to an actual child label d, using any one of its label sockets. The trimmed child is 2-connected with at most three bivalents, and its order tends uniformly to infinity by the growing minimum of Q in the family. Thus [fixed runs](consecutive.md) supply f consecutive prices on the specified passage. Each costs at most \(Q_{\rm other}\) plus the access. In particular no prescribed position of the run inside the child is needed. This is the extra w,d resource, meeting all the privacy requirements of [the extra-run calculation](neutral_extra.md), including the independence between *different* records in this class. It costs \(O(P)\) in total per path.

The count per class is less than \(m/L^7\) eventually, so the total over P is bounded by a constant times the vanishing tail of \(\sum_P m/L^4\) over dyadic P. Discard all exposed records.

## Three occurrences with no cheap one

Group the remaining records into disjoint triples at each y, leaving at most \(2|C|=o(m)\) ungrouped. For a triple let R be its largest P, \(l=\log_2(2R)\). All three Q are greater than R. Indeed this follows from (1) for a maximum-scale record, and from nonexposure of that record for its two partners. Their own scales therefore satisfy
\[
               c_1 l^{1/3}\le \log_2(2P)\le l                  \tag{3}
\]
for an absolute \(c_1>0\) after fixing the bounds for the family. By (2) the number of possible child labels across **all** these scales is
\[
                   O\big(m l^4\,2^{-c_1 l^{1/3}}\big).         \tag{4}
\]
This is the point of removing exposed records first. There is no lower bound on the original price at an earlier appearance of y given just by its being an earlier appearance.

For each triple make the [three-spoke comparison](unbounded_group_strands.md#three-elementary-rules) at the actual short access costs. Namely use two new centers and the three disjoint folded poles. On a branch with access cost e put one edge from the first center to the spare, and length \(e-1\) from the other pole to the second center, identifying there at zero. This is simple. The centers have degree at least three and all other sites have degree at least three. The unbounded-order convention gives a dyadic. A single pole is dyadic-free, so the cycle uses precisely two branches between the centers.

Unfold those two spare-to-label passages and use the corresponding **actual** short accesses via their common y. This yields an opening of precisely the comparison power between the resulting child labels. Equal labels would already give a physical simple cycle, since y differs from all the child labels and the two supports are separate off C. The price logarithm is \(O(l^3)\) by (1). This step uses y internally. It does not use a reference, any part of the long initial approach, or any rail segment.

There are \(O(l^3)\) triples per y at R, charging a maximum-scale occurrence. Split them into that many lists with distinct y. On one list the openings are disjoint off the child labels. No y is used as a child label anywhere. At each common power their projection is simple and dyadic-free by the parallel-pair and lifting tests. It has at most twice as many edges as vertices by the order comparison. Thus the total number of triples at R is
\[
                        O\big(m l^{10}\,2^{-c_1 l^{1/3}}\big).
\]
The sum over the diverging dyadic tail is \(o(m)\). This contradicts the positive family and proves the theorem.

## Scope

We needed three branches of access **at most two** in the final comparison. Splitting a larger cost over the two connectors can create an extra bivalent on each branch. We also needed the sparse count (2) on every relevant scale and a bounded price difference on the main arms. A single-price approach, or a final failed nonbridge placing the direct site far from the spare, is not covered. The argument does not assert that successful folds of large size are themselves impossible.

[Finite checks](check_neutral_extra.py) · [receipt](check_neutral_extra.txt). No formal verification of the graph argument or of the underlying order comparisons is claimed.
