# A linear charge in actual activated joints at a single angular owner

2 January 2027 UTC. The nearest-source argument in [angular labels](radial_angular_labels.md) can be bypassed by paying only for the chosen start. Start **one** edge growth with all retained sections of a true passage. The short approaches to the initial passage give the same price guard on every new contact. A large maximum can be used even if its witness cannot itself be put in the four-price window.

## 1. Statement

Use a single punctured geodesic P of length \(D\ge n^{a_0}\) in \(X-y\) and the [angular four-price setting](radial_angular_square.md#2-a-gap-for-four-prices-over-nearly-the-full-turn-scale), \(B=D^{1-o(1)}\). As before X is simple 2-connected dyadic-free, has order \(n\le2N\) under the strict comparison, and at most one original low site. Use short rank \(\tau_s=0\) at subpower s, [the bounded private test](finite_private.md#1-local-lemma) at one unit and [the cut price mesh](shared_power_cut.md#4-the-graph-on-actual-labels). Choose \(g_0\) sufficiently large for the fixed test in the angular argument.

Let \(A=D^\gamma\), fixed \(0<\gamma<1\). Call an angular start **good** if it is clean and not counted by [the activated return bound](radial_active_return.md#1-result) through A, using the fixed private size below. Thus every approach from that site to y that is otherwise off P and carries the private unit option at cost at most A has the open adjustment outside the entire P return core C in \(X-y\).

Take a single good x. Take a W component off P and y seeing x, with an ordinary P-to-P proper price above A. There is no upper limit on the maximum, contact count or incidence multiplicities. Then at least \(cA\) **different** joints \(q\in C\cap W\) have genuine hanging components V there, each containing the open part of a bounded unit adjustment on an approach through A from x. Here \(c>0\) is fixed.

In particular, when W has all its ordinary stars full and \(|W|+2<N\), these are actual full two-contact pieces at y, private in their open parts. They have the angular upper bound on interval widths through \(D/100\) by [the true approach to a hanging joint](radial_active_return.md#4-where-the-other-activations-are-located). A linear count of joints does not give a large maximum at each of them.

## 2. A reference path of controlled price

Take as open region \(K=W\cap C\), keeping all its true exterior labels. This is a nonempty connected induced region. Indeed W sees at least two P sites, and an ordinary W foot at any P contact is on a simple passage to another P site. Any simple path in W between C sites stays in C since a component off C in \(X-y\) has just one joint. In particular x is a label. All exterior labels are connected outside K. Those on P use P and its end edges to y. Each remaining label other than y is in a hanging component that reaches y off K by 2-connectivity of X and its one joint.

For the cut between x and the other labels the maximum exceeds \(A/2\). The original high ordinary witness stays inside K at its open sites, and we may approach it from x and take the longer continuation. The [cut mesh](shared_power_cut.md#4-the-graph-on-actual-labels) at \(A/10\) supplies a proper path from x to one of the other labels at a price between \(A/12\) and \(A/10\). This use of the mesh has **no crossing matching guard**. Importantly it is used before restoring the hanging pieces.

If the arrival is on P or is y, keep this path as the seed. Otherwise omit its last edge. Its penultimate site is a joint q of a hanging part. Use this q as one extra terminal at the end of the seed. In all cases the retained seed has length at least \(A/20\), with open sites entirely in \(C\cap W\). No long last decoration can supply the price of this seed.

## 3. A wave on all the seed portions

Assume toward contradiction that the set Z of all joints counted in the statement has size \(o(A)\). This suffices by taking a sequence denying a uniform positive coefficient. Add the possible extra terminal from §2 to Z. Use the true sites of P, y and Z as labels. Split the seed at its successive label hits, keeping each portion with nonempty open part. There are at most \(|Z|+1\) portions, carrying in total \(\Omega(A)\) ordinary sites. Their open sites lie in components of \(W-Z\) meeting C. No component meeting C in this graph can meet the hanging part of any site in Z. Even if several hanging parts belong to a single joint, they are all excluded.

Start with the union of these portions. At every ordinary vertex missing an X incidence choose an s-short generator having a mixed turn, possible by 2-connectivity and \(\tau_s=0\). Add just the portion between consecutive label hits containing the turn, or the full cycle if it meets at most one label, simultaneously by rounds. As in [the ordinary edge wave](radial_apex_fresh.md#3-grow-the-open-part-ending-each-passage-at-its-own-labels), the following hold after b rounds.

* Each ordinary site can be reached within \(bs\) from an ordinary seed site inside its component of \(W-Z\). In particular every component used meets C. Every ordinary site can be reached from x off y at cost at most \(A/10+bs\), using only W after x, by the original seed prefix. This last path may use Z.
* Every tested edge lies on a proper passage between **different** labels with all open sites in one of those components, of cost at most \(A/10+bs\). For a whole new cycle use an old witness of its shared edge and replace between consecutive hits to retain the desired edge. If a new label is thereby used internally split at it and keep the correct side.
* The tested graph after dropping the labels has at most \(|Z|+1\) components, since every added ordinary part is connected to an earlier ordinary site without an intervening label.

Use \(O(\ln(2n))\) rounds, so \(bs=o(A)\). Every reached P label lies within \(A/4\) of x along P, using the first invariant and geodesicity in \(X-y\). We check the label cost explicitly. At each P label choose one ordinary foot on a retained edge. No ball of radius \(2l\) in the ordinary test can contain three feet for different labels, for a sufficiently large fixed l and \(g_0>10(l+1)\). Append the three incidences to a shortest-path tree in that ball. In P order the savings of the three pairwise paths on one clean B-window would give
\[
                       d_{13}-d_{12}-d_{23}=2l_2 ,
\]
where \(l_2\) is the positive middle leg, at most \(4l+2\). This violates the [four-price test](radial_four_prices.md#3-exits-from-a-whole-component-without-a-common-modulus). The P tips are all within \(A/4=o(B)\) of the same clean x. Thus, writing w for the current order, the number of different P labels is at most \(2(|Z|+1)+2w/l\), by the disjoint l-ball argument in each ordinary component.

Mark all reached labels, missing stars and original low vertices. If the [bounded private test](finite_private.md#1-local-lemma) at one unit does not apply, a fixed positive fraction of the w sites are ordinary missing stars, by choosing l sufficiently large, since \(|Z|+1=o(A)\) and \(w\gtrsim A\). Each such star adds a new edge charged at most twice. The hereditary linear edge bound at order at most \(2N\) gives geometric growth. Thus within the allowed rounds a bounded private network exists with unmarked open sites. Use any witness at an edge of this open part. Its endpoints are labels, hence outside that part, so the witness traverses the entire network. Its two proper options still have price at most \(A/5\) including the fixed added cost. Write L for the resulting passage with its adjustable part.

## 4. First contact and the actual closing label

We show that L forces a forbidden ordinary unit or an activated approach from x whose open adjustment lies in a component of \(W-Z\) meeting C.

If x is an end of L, use L directly. Otherwise take an approach from x to an ordinary site of L of cost at most \(A/5\) by the first invariant and stop on its first hit of L. Use a tested ordinary site on the original witness, first reaching the adjustable part at its actual contact if necessary. The approach may initially be specified to the original route before changing the network. No first entry to the open part is possible without a contact, and both contacts are on every option. Thus one of the two continuations to a label keeps the entire private change, and both choices are simple with the prefix fixed. The prefix uses only W after x and does not see y.

The resulting path has fixed initial station x, with no other P visit before its terminal label. Its cost is at most \(2A/5\).
* A different P label would contradict the clean four-price test, by geodesicity off y and a unit change on a single B-window.
* At a terminal z in Z, append its s-short approach to y in a hanging part. This exists by the short incidence test, including for the extra terminal. The previous path misses that part, since its only entrance off y is z and the path reaches z for the first time at its end. We now have an activated x-to-y approach through A.
* At terminal y the activated approach is already present.

By goodness of x this activation is in a hanging component V off C. Its open sites are in a component of \(W-Z\) meeting C. Therefore the joint of V is inside that same component. The activated approach just exhibited counts this joint in Z, a contradiction. This proves the result. The first-hit step is why only x had to avoid the counted starts. Ordinary exits at other P sites were tested using their proximity in the original metric of the deletion, without requiring them to have that stronger property.

## 5. Either the large volume or linearly many true hanging parts

At the fixed exponent \(q_*>2\) of [the common metric estimate](expander_shared_metric.md#1-statement), assume
\[
                           n\le D^{1+q_*-\epsilon}
\]
with \(\epsilon>0\) fixed. Choose a fixed \(\gamma<\min(1/2,\epsilon/q_*)\) positive. Then all but \(o(D)\) positions of I are good by [the augmentation bound](radial_active_augmentation.md#1-statement). For each owner W let \(b_W\) be the maximum number of good contacts separated along P by more than \(2A\), taking \(b_W=0\) if its ordinary maximum does not exceed A. The count above gives at least
\[
                             c A\sum_W b_W                      \tag{3}
\]
distinct joints and private hanging components. Within one W a joint repeated at two selected starts would join them off y by a walk of length at most \(2A\). Between W the sites are disjoint. A bounded number of parts can be dropped to ensure full stars and the strict order test.

Apply [the near-square-root angular alternative](radial_angular_square.md#1-statement). Its large-owner threshold exceeds A. If a linear number of sites see those owners, (3) is linear in D by covering their good P contacts with the \(2A\)-neighborhoods of maximal separated lists. Otherwise that theorem already gives a linear number of full terminal decorations with maximum at least a fixed multiple of D. Their bases are in C, since each lies in a block's bare through core on some traversal between P positions. Their full open parts are off C and attached just at that base in \(X-y\), so are actual hanging components as well.

Thus under these inputs, either the larger order test holds or **there are \(\Omega(D)\) genuine hanging components at different joints**, each ending at y. They have full open stars and strict order, and lack an interval of subpower threshold width through \(D/100\) as in the two respective arguments. In particular \(\deg_X(y)\gtrsim D\). The conclusion is linear rather than a lower bound losing a short-wave factor. In the high-owner case the individual maxima may still be small.

[Finite controls](radial_angular_labels_check.py) and [receipt](radial_angular_labels_check.txt) cover core seeds with exterior tails, sorted joint-distance bounds and fan continuations with both price choices. The [tripod tests](radial_four_check.py) check the individual short-label identities.
