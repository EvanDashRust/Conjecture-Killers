# Signed growth when all original exterior labels lie on one other rail

This extends the one-label argument of [off returned arms](off_returned_arms.md) to a total-price set of **two** disjoint through paths, allowing either matching. The new input is [paired two label count](paired_two_label_count.md). All earlier hypotheses and written dependencies of the signed descent (slot_signed.md and exterior_potential.md), the bounded-gcd windows (window_gcd.md) and the bounded clean exact part (adaptive_slots.md and interval_first_leaf.md) are used. There is **no cap on small two-lead slots at a label** here.

## Statement

Use a logical section F with terminals s,t in the fixed true-slot model J₀,δ₀ and the growing one-defect comparison regime. It has u marked or damaged logical sites. At every other site the logical star of the simple 3-connected host is retained in F or by actual exit slots to a set Y of m sites. All members of Y are on a fixed second rail J. The physical expansion of F, the physical J path and all the exit slots are in the same simple dyadic-free system. F misses J completely, and each exit slot meets them only at its two designated ends. Retain all slot choices used in the argument. In particular this is satisfied by a disjoint logical rail with one fixed physical lift and complete private exit slots. The real labels are not folded in the tested through paths.

Let K include the total physical lengths of all disjoint path pairs in this system from the two left ends s,J_left to the two right ends t,J_right, in **either** matching. It suffices to include the actual pairs constructed here. They use straight J with any one s,t traversal in F, as well as the changes in the two-label proof along rectangles on a returned traversal and J. Thus a larger outside condition on the paths must preserve these changes. A common translation of K is harmless.

Let M≥10 dominate u+m, the greatest physical s,t length in F, and two plus the largest number of logical steps on any simple path in F. Set L=log₂(2M),

       r=2+ceil(2/δ₀),       Q=|rK−rK|−1.

With n the logical terminal distance (or another lower bound on all actual s,t prices in F), the conclusion is

                   n = O((1+u+m+Q)L^202).                     (1)

The constant may depend on the fixed slot data. In particular at polynomial M in B and 1+u+m=o(n/log^202(2B)) this forces a signed set of size Ω(n/log^202(2B)). We do not infer a signed estimate for F alone. The argument does not create the second rail or prove that arbitrary labels can be placed on it. No order-uniform computational bound for a finite one-defect minimum is asserted.

## Two different kinds of payment

Let E be the actual s,t spectrum in F. Since E plus the fixed J length belongs to K, padding signed sums at a fixed element gives

                    |3E−E|−1 ≤ Q.

Run the descent on F **alone**, with logical cuts retaining whole slots, prices measured physically, and the direct-slot stops of [slot signed](slot_signed.md). Use its potential j≤2(|3E−E|−1). Do not mark a bivalent just because a direct slot has two leads or has small maximum. The number of ordinary paid events, sum of separator sizes and number of new labels are O(j). The subsequent tests on marked sets may be read assuming Q<n, since otherwise (1) already holds.

Call the original labels on J old and the separator labels new. A new label is an actual logical vertex inside the original F. It is in a discarded open rail, never restored at reassembly. Its incidences to retained sites are real slots in F. Keep old and new labels distinct in the signed tests.

On a fixed final returned s,t path A of physical length R there are two available counts.

* A family of private arms from distinct A sites to new labels, internally disjoint from A and from one another and missing all new endpoints internally, costs O((1+Q)L) by (1) of [off returned arms](off_returned_arms.md). Arbitrary arm lengths are allowed. All signed witnesses for this count can use J straight.
* A family of private three-contact records with distinct A sources and both old labels on J, as in [paired two label count](paired_two_label_count.md), costs O((m+Q)log(2+m)) by that lemma. The K there is the increment set of the actual disjoint pairs about A,J. It is contained in a translate of the K used here and therefore has no larger signed count. At a given rectangle depth all actual choices are combined only for rectangles disjoint on both rails and in the same order.

Each bullet can be used a bounded number of times on different simultaneous families. The families in different uses need not be mutually disjoint.

## Deciding what a bivalent supplies

Consider a clean constant connection or the exact terminal core of the reassembly. Use strict internal bivalents, after transferring to the joint any mark hidden in a hanging component and discarding that component. A through edge of a clean exact part is bare, since a nonbare slot allows a unit change. Any stopped physical path used in the reassembly was marked in its entirety.

At each such unmarked bivalent:

1. If it has a direct logical slot to an old label, use **one** such slot as its decoration. No signed test is required there. Two direct slots based at the same rail vertex are not being treated as a private trident.
2. Otherwise if a direct slot or a hanging component reaches a new label, choose a simple private path to one of these labels via that slot or component. Stop at its first label. This gives the first count.
3. Otherwise choose a hanging component. Its full host stars imply at least two different exterior labels besides its one joint, by 3-connectivity. All its exits are old. Test its own fold to a fresh apex, including its incident slots. In a clean connection this is a subgraph of an already successful fold. At final reassembly failure will be paid separately. On success, the folded apex has exactly two physical incidences and the joint at most two by the one-defect comparison after pruning a possible leaf at the joint. There are exactly two actual logical exits, one to each of two different J sites. The entrance has one or two logical incidences.

In case 3 there is a record for the second count. For one logical entrance, keep the open component W with the three inward sockets, and keep the entrance slot as an approach. It may have one or two physical incidences at the joint. A singleton W is the common-socket case and is distinct from the joint. A two-site W cannot have only three outgoing logical edges and minimum degree three. In a larger component the three sockets are distinct, as otherwise removing a repeated socket and at most one exterior site would disconnect the rest. Each component after deletion of an internal vertex must have at least two of the original three exterior incidences, proving 2-connectivity.

For two logical entrances include the joint x and its two slots in W and use u=x as the entry socket. Removing x leaves a connected graph. The two different inward exit bases v,w are distinct from x. A common base would separate the remaining open sites behind x and that base; a singleton cannot receive two logical edges from x. After deleting an open site, any component not containing x needs both label exits. At least one other open site still meets x. That remaining portion at x would be separated from the host by deleting x and the originally deleted site. Thus W is 2-connected in this case too.

In both cases a simple logical path in W can go from u through v to w, or from u through w to v, by the two-fan property. Its physical lift uses whole slots. For the J-only change of the paired count take just the suffix from the first exit socket to the other, with the two true exit links. The suffix misses u, in particular even if u=x is a site of A. The common-socket case uses just the two exits at a site off A. Therefore this is a disjoint two-flow with A kept straight. The prefix shared between the two source-arm choices can be arbitrarily long. It includes any link from the chosen A site to the designated joint. Its actual cost cancels in the paired identities. An exit slot that was introduced only by rearranging a synthetic comparison is never used in this test.

## Choosing and paying for free links

Use the clean-run lookahead of [exterior potential](exterior_potential.md), with the large-price opening exception in [slot signed](slot_signed.md). When a free choice has been reached in a clean run:

* Prefer to end the run when possible.
* Otherwise inspect both alternatives up to their next free choice. Each left connection is a concatenation of constant series siblings. If either has a strict internal bivalent of case 2 or 3, choose such an alternative. Record one such bivalent with its witness.
* If neither does, prefer a unit left connection, then one having a bounded exceptional two-lead slot if neither is unit.

Every choice made in the second bullet survives as a constant factor of one final traversal, independently of later decisions. In series the siblings are concatenated. In the other steps future work stays in the retained descendant. The selected links thus have disjoint interiors, and may share only their prescribed ends. Choose a path through the indicated bivalent in each link, permitted by the terminal-core definition. These choices are simultaneous and do not alter any returned length. The corresponding arms and tridents meet the final traversal only at the indicated bases, since each hanging part met its exact core only at its own joint. Neither an earlier omitted rail nor another retained sibling contains those interiors. In particular an old label slot at a current internal site was not fabricated by a later separator.

Apply the two counts on this one traversal and J. Thus O((1+m+Q)L) choices in the second bullet suffice, before bounding the number of free choices. Split the kept portions additionally at these choices; each extra boundary costs at most the earlier logarithmic bin budget. Uncharged compared left connections have only the direct decorations from case 1. At each such connection fold these to the **existing common apex of that clean node**. By the direct-slot argument in [off returned arms](off_returned_arms.md) (interval_first_leaf.md followed by adaptive_slots.md), their lengths are uniformly bounded. There is no assumption that J as a whole can be collapsed or that all the selected links in different chains can be folded together.

Apply [window gcd](window_gcd.md) on the remaining portions. Only the left movement bound is needed to group the finite g and Δ. The right movements need only be positive. For g=1 use the guarded common-fold rungs of [exterior potential](exterior_potential.md). For 1<g and 2-part at most four, the priority rule gives the bounded exceptional slot when there are consecutive nonunit left choices. The hypothetical outgoing links have only direct old decorations because otherwise the priority rule would have selected a charge. For larger 2-part the forty-link shifted injection applies. There are no uncontrolled hanging decorations on a required bivalent, and every bounded left link of length at least eight has its true direct slot costs bounded by the local circuit argument.

For the last application one needs the two closing arms in the same folded graph. In the g=1 comparison one may fix the comparison pole obtained from one common folded node with three or more kept interiors, as in [the ladder comparison](exterior_potential.md#closing-in-the-common-fold). To bound a restored arm price, close its path with a second kept arm and the intervening left rail in that very fold. This bounds the price by O(L₀ M) via the circuit test, even for an individual unbounded final slot. Use the first contributing clean node of the particular D,E chain, with the same guards as in [exterior potential](exterior_potential.md). The selected direct incidences in later links go to old labels that were **already exterior to that node**. Their endpoint slots and the selected interior portions are present there. The no-new-mark argument of [window gcd](window_gcd.md) applies also to that node's later guarded rung interiors. Hence the folded closing is made only inside this successful fold, after the signed payments used the original physical labels. Omitted windows still keep their straight rail portions.

The window count and summation in those notes give

               f = O((1+m+Q)L²) + O(R/L^11),

where f counts all free choices and R is the final returned physical length. The initial exceptional-site bill at reassembly is O(1+u+QL^200+f). The rest of this note proves the required final length bound without assuming a successful global fold.

## The reassembly and branches not on the chosen traversal

Let T be the exact reassembled terminal core, and fix one returned path A of length R. A component C of T off A has exactly two different contacts on A. A tree in C joining three different contacts would give a strictly positive middle leg although all three tree distances must agree with the corresponding rail distances. Also the contact intervals do not strictly interlace, since two interlacing alternatives of exactly their gap lengths permit a reversal increasing length by twice the positive overlap. These conclusions include components not seen by the particular chosen route. There are no nontrivial chords.

At each unmarked internal bivalent of T make the preceding classification. Pay for individual case-3 fold failures by the opening projection onto Y. An opening traverses at most M+O(1) logical steps. At most O(m) private openings exceed L₀ times their respective logical lengths, where L₀ is the mean cost bound, since otherwise a circuit on actual labels would contradict that bound. For the remaining openings the equal-power projection gives O(mL) total. Mark those bases. From now on no uncontrolled three-contact geometry is assumed.

Mark the terminals, the exceptional sites on A and the two contacts of every C containing an exceptional site. This costs at most twice the exceptional count in T. For a remaining C containing an internal bivalent of case 2 or 3, pay for **both** contacts as follows. Take one representative of that type at each distinct earlier contact among those C. Append to the approach the portion from that contact through C to the selected bivalent. It has no other A visit. It is disjoint from the rest of the trident except at its prescribed entry, and the J-only suffix still avoids A. Different representatives use different components. Apply the two counts, one for each type. Repeat at the later contacts and apply the two counts separately on A itself. Thus all these sources cost O((1+m+Q)L). Multiplicity at one contact is not charged as a number of hidden components.

### The direct-slot pieces still require actual fold tests

Every C not paid in the preceding step has only direct old decorations at strict internal bivalents. Use C with its two contacts and the incident core edges, omitting the A interval itself. This is an exact terminal core of the corresponding span, by substitution and the definition of T. Choose a fixed c≥4 bounding all such exact parts in a successful fold with direct decorations, as in the clean-link argument.

We charge the endpoints of every remaining C of span greater than c by two applications of opening projection. Denote the number of already marked rail sites by b. First take a maximal family of vertex-disjoint long C including their poles and avoiding all b marks. Folding the chosen decorations to one apex must fail in each by the bound c, giving O(mL) further marks by the opening projection. Now every remaining long C meets a marked pole.

For each still unmarked opposite pole take one such incident long C. Fold its marked pole together with Y, retaining the other pole, the component and its chosen direct decorations. An exact part of span greater than c has at least three strict internal bivalents. A path has them directly. A nonpath has an innermost parallel part with at least two equal path alternatives of length at least three, by simplicity and square exclusion. These supply four internal bivalents. Thus the new apex has at least three incidences. Only the other pole could have degree below three. Prune it if a leaf. This gives a forbidden one-defect graph unless there is an opening (including a duplicate of price two). The nonempty remainder after pruning has full internal stars except possibly the neighbor of the leaf. The physical paths open between different actual labels or the added marked pole since a return to one original site is excluded.

Use as projection set Y together with the entire current marked rail set. Opening interiors avoid it. The interiors of different chosen C are disjoint, and the possible use of the unmarked opposite pole is safe since they were chosen distinct. A pole incident to C is a logical site: any added nonlogical interior site on a stopped path has degree two there, with no off-path contact. In particular the logical large-price forest bound applies. This costs O((b+mL)L) marks in all, including the initial b. Consequently every C with an endpoint strictly inside a gap between charged positions now has span at most c and is of the direct-decoration type.

### Bounded intervals in a long gap

Within the open gaps between charged positions pack vertex-disjoint rail intervals of 3c+3 edges, allowing one unused edge between successive intervals. The count of omitted rail sites is O_c(1 plus the number of charged positions) by taking successive intervals. For an interval [a,b] move a to the furthest end inside it of a component that starts strictly before a, if any. Move b inward symmetrically. This costs at most c on each side. No component with a contact strictly inside the residual interval extends outside it, by the noninterlacing property and maximality of the two cuts. For example an arc crossing the new left cut either started before the old cut and was already covered, or it would interlace the witness that moved the cut.

Keep the trimmed interval and every C incident to its strict interior. Every through edge is bare, every internal bivalent has an actual direct decoration to Y, and this is again an exact terminal core. Every part of it is used by a traversal which substitutes in A. Its span is bigger than c. Thus its **own** label fold fails. Distinct selected intervals have disjoint controlled portions including poles, by the trimming property and the original disjointness of the intervals. Opening projection charges O(mL) of them. It follows that

       R = O( (1+u+QL^200+f+(1+m+Q)L)L + mL ).

Using the bound on f and absorbing the term O(R/L^10) proves (1), since n≤R. No simultaneous physical realization of a signed sum was used. In particular the local folds of the final core are used to charge failed comparisons and are never assumed jointly successful.

## Limit of the statement

This proof requires every genuine unavailable label to be a site of the fixed disjoint J, with the described private slots, and the ability to use both through matchings. It permits arbitrarily many such labels, paying for their number m. It gives no low-cost bound for uncontrolled exterior labels that are neither available off-rail hubs of F nor sites of J. It also makes no assertion that a particular extraction produces a sufficiently small m.

Run python -B check_paired_section.py for check_paired_section.txt. This tests the one- and two-entry classifications on all labelled components through five sites under the three-neighbor condition, and 450 simultaneous routing and J-only price identities. It includes the common-socket case and orientations from both contacts of a hidden branch. The signed inequalities, the no-new-mark guard, the two separate counting arguments, and the adaptive clean bound are written dependencies. The program does not certify their asymptotic hypotheses.
