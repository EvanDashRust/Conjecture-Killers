# Unbounded contact multiplicity at a single cut of an ordinary body

29 December 2026 UTC. Written argument using actual paths and the [one-defect comparison](terminal_comparison.md). Use a finite simple 2-connected dyadic-free graph of order at most N, prescribed distinct terminals s,t, both bivalent, and all other vertices of degree at least three. A longest simple terminal path P has positions \(0,\ldots,m\). Write K for the actual nonnegative savings from m, including zero, and
\[
                          q=|3K-K|-1 .
\]

Take a cut between consecutive sites of P. A crossing component C is any connected component of \(G-P\) meeting both sides by adjacency. Its labels are all positions adjacent to it. We count **distinct positions**, without any bound on the number of different components incident at one position.

**Proposition.** The number of positions on the left labeling at least one crossing component is at most \(500q\). The same holds on the right. Chords can be included separately at cost \(O(q)\) by the [common-price bound](linear_ear_signatures.md).

This proof addresses the single-cut difficulty in [bounded signed prices](bounded_signed_prices.md). It needs both the star condition and the endpoint degrees of the original body. An interval obtained by dropping crossing components need not retain these hypotheses. In particular the unrestricted logarithm-free estimate does not follow by simply iterating this proposition.

## 1. Ordered groups at the cut

A component has a positive-saving private ear of price a power of two, allowing two. Indeed all vertices off P have degree at least three. Merge all labels, keeping only the component and its incident edges. A repeated edge supplies the two-step ear. Otherwise the merger has at least two incident edges and is the only possible deficit, at strictly smaller order. A forced dyadic must open to two distinct real labels. Equality of the ear price and its span would give twice the power.

Recall three counting rules, stated also in [the two sweeps](bounded_signed_prices.md#3-a-single-cut).

* For interlacing ears on distinct components with tips \(a<b<c<d\), prices on the pairs \(a,c\) and \(b,d\), and savings \(s_1,s_2\), the reversal gives a true saving H with \(2(c-b)=s_1+s_2-H\).
* On a nested family of power ears of different components the positive savings are distinct, even when tips can coincide. Equal savings would make the two rail gaps sum to the price difference and give a cycle of twice the larger power.
* For t distinct labels of one component the tree through them with each label as a pendant leaf gives at least \(t-2\) nonzero choices of savings inside their hull. From the first label to the successive others the savings strictly increase. Their prices increase by no more than the separation between successive labels minus two, by their two pendant edges and longestness. Such menus on disjoint hulls and different components add physically.

If there are crossings then \(q\ge4\). Ignore position zero at cost one. Assign each other relevant left position x to **one** crossing component and choose the least right label y per component, fixed throughout. In increasing x order, charge any y strictly larger than an earlier minimum w by \(2(w-x)\). Indeed the components are different and we have the first rule. These values strictly decrease since w never increases. This removes at most q positions. The remaining y's are nonincreasing. Their distinct values define groups with disjoint x hulls. Denote their number by h.

We have \(h\le5q\). Take one representative per group, so both lists x and y are injective and components are distinct. Sweep in increasing x, comparing the **largest** right contact of each component to the least right contact among earlier components. A strict rise again costs one of at most q signatures. In the survivors, whole right contact intervals are in reverse order, allowing common boundary points. Reverse P and use the distinct fixed y's to order the left contact intervals likewise, losing at most another q. The two orders are compatible since each interval contains its selected label and both lists of selected labels were injective. Private powers staying on the left now add independently and likewise on the right. Remaining powers cross and have nested spans. Each of the three classes has at most q members.

In each group discard all positions of its first assigned component. There are at most \(q+2h\) such positions by the third rule, since those components are distinct and the x hulls are disjoint. If any later component in the group has another right label greater than y, charge all its positions by \(2(y-x)\), using the original first representative at that group. The charges strictly decrease across all groups and cost at most q. Since y was the **least** right label of its component, all remaining components have just one right label y. The group \(y=t\) is empty now since the terminal is bivalent. We keep the original group hulls W.

## 2. Alternating approaches at a fixed y

A bypass of y is an ear, possibly a chord, with tips \(a<y<z\). Some bypass exists since deleting the nonterminal y leaves the graph connected. Take one with largest a, writing
\[
                            d_{-1}=0,\qquad d_0=a .
\]
If \(a=0\) use only the final chamber argument below. Otherwise we have disjoint approaches from the two terminals to \(0,d_0\) in some order. Use the trivial path at s and approach \(d_0\) via z and the bypass. They avoid y and all positions of \((0,y)\) except \(d_0\).

Given \(d_{j-1}<d_j\), if possible choose an ear \(E_{j+1}\), again allowing a chord, with tips
\[
               u<d_j<d_{j+1}<y
\]
and largest possible \(d_{j+1}\). Then \(u\ge d_{j-1}\) by maximality at the previous step, trivially at the first. Extend the approach ending at \(d_{j-1}\) along P to u and across the new ear to \(d_{j+1}\). Keep the other approach. The open interior of the new ear lies in no previously used component. The original bypass component has no label below y greater than \(d_0\), and each advancing component used at step i has no such label greater than \(d_i\), by its choice. Thus the two approaches remain disjoint, avoid y, and have no positions in \((d_j,y)\) except \(d_{j+1}\). They contain no other off-P interiors.

At the final \(d_r\) there is no further advance. All sites of \((d_r,y)\), together with every off-P component incident there, have neighbors only in this set or its poles \(d_r,y\). An earlier label below \(d_r\) would supply an advance, and one above y would improve the original bypass. This statement also holds for \(d_0=0\) without any use of disjoint approaches. Retain this chamber with its poles and all edges incident with the set. When the open interval is nonempty the chamber is connected, has all internal sites full, and omits t. Thus each pole has degree at most two in it. Otherwise the other pole is the only possible deficit and can be pruned if a leaf, contrary to the one-defect comparison. Since one incidence at y comes from P, at most one remaining component assigned to y occurs inside this last chamber.

## 3. Stations between the two approaches

For \(0\le j\le r\) take the nonempty segments
\[
                       I_j=(d_{j-1},d_j].
\]
The approaches at this stage, joined by the P segment between their final positions, give a simple terminal path avoiding y. Let its saving be B. Consider assigned positions in the **open** segment after excluding the component of the last advancing ear \(E_j\) if present. No remaining assigned component here meets the approaches off P. Earlier advancing components have contacts below y only up to \(d_{j-1}\), and the bypass component cannot be assigned to y because it has a label beyond y.

Keep the first remaining component in this open segment aside. Take its first assigned site \(x'\) and any later assignment x here to a different component. On the displayed terminal path replace the portion from \(x'\) to x by their two private ears to y, reversing orientation if needed. These ears meet only at y and avoid the approaches, so the new path is simple. For ear savings \(s',s\) and new path saving H, the extra length is
\[
                B-H=2(y-x)-s'-s,\qquad
                2(y-x)=s'+s+B-H\in3K-K.                      \tag{1}
\]
The two single-ear savings refer to substitutions on the original P. All three positive terms in (1) are genuine independent choices, with no assertion that they occur on one passage. The right coordinates y are nonincreasing in the original ordering by x, so these signatures cost at most q in total.

What remains on \(I_j\) consists of at most three sets, each made of the assignments to one component. Use the component of \(E_j\), the first remaining component, and the position \(d_j\) itself if still needed, merging equal components in this segment. Also retain the at most one set from the final chamber. Call these nonempty sets buckets.

## 4. Paying for isolated buckets

Adjoin \(d_{r+1}=y\) for indexing, extend the sequence constantly by y to the right and by zero to the left. For every bucket in \(I_j\), **all** labels below y of its owner lie in
\[
                       [d_{j-2},d_{j+2}].                     \tag{2}
\]
Indeed a label below \(d_{j-2}\) and the assigned position \(x>d_{j-1}\) would have improved the step to \(d_{j-1}\). From \(x\le d_j<d_{j+1}\) a label below y but above \(d_{j+2}\) would have improved the step to \(d_{j+2}\). Out-of-range bounds are automatic. In particular any given owner occurs in at most three ordinary segments, all in the same group.

Color ordinary buckets by j modulo five and their number among at most three in their segment. A common color within a group has distinct components and disjoint windows (2). The components in separate groups are distinct also. For each bucket with t positions, its own assigned hull contributes at least \(t-2\) nonzero choices by the third rule. The hulls across groups lie in disjoint W's, and the final chambers can be taken in one extra color. If the bucket count is b, their total positions therefore cost at most \(16q+2b\).

Call an ordinary segment internal when (2) is contained in the group hull W. At most eight segments meeting W are not internal, since failure on either side can occur only within two neighboring indices of an end of W. Together with the final chamber this costs at most \(25h\) buckets. For the internal ones choose one power ear per component. Those ending at y have nested spans, since their other tips are in W, the ordered groups have disjoint W's on the left, and the y's decrease on the right. There are at most q such owners, hence at most \(3q\) buckets. Every other chosen power has both tips in (2). Within each of the fifteen colors these add independently, so cover at most \(15q\) buckets. Consequently
\[
                   b\le25h+18q\le143q.
\]
Adding the initial position, the two preliminary charges, the discarded first components, (1) and the bucket cost gives less than \(500q\), as asserted.

## Finite controls

The [wiring script](check_ordinary_cut.py) and [receipt](check_ordinary_cut.txt) test the two approaches, the final two-pole chamber, locality of all retained labels and the physical path identity (1). The exhaustive part uses all four-element families of distinct stars with two or three feet on a five-edge P. The additional seeded samples have paths up to 80 edges, with repeated feet and station chains. These deliberately omit degree, cycle exclusion and maximality tests, allowing signed savings, to exercise the wiring independently of how rare actual ordinary bodies may be. They do not verify the order or power comparisons.
