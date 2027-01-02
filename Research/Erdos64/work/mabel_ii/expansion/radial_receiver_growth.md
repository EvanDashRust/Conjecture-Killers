# Repeated activation in a component with very high prices

2 January 2027 UTC. This adds a lower bound on the **number of distinct actual joints** required in the high-price owner branch of [the angular alternative](radial_prefix_service.md#6-applying-the-order-of-the-actual-contacts). The activated transversals found at different steps need not be jointly usable. The hanging components they discover have separate interiors.

## 1. Result

Use the hypotheses of [the short approach exclusion](radial_active_augmentation.md#1-statement), including the [angular four-price test](radial_angular_square.md#2-a-gap-for-four-prices-over-nearly-the-full-turn-scale). Also require [activation across a genuine cut of exterior labels](shared_anchor_cut.md#5-connected-choices-on-the-label-set) at one unit, with the same bound on private network order in the approach test. Take \(A=D^\gamma\) at any fixed \(0<\gamma<1\), and a clean P start x not counted by f in that test. Thus **every** activated x-to-y approach through A has its open adjustable network outside the entire return core C.

Let W be an actual component off P and y adjacent to x, with \(k_W\) different P contacts, and some simple proper passage of price at least \(3A\) between two different P contacts. Its maximum can be arbitrarily large. Write j for the number of different sites q of \(C\cap W\) with a component V hanging off C there in \(X-y\), containing the open adjustment of some such x-to-y approach through A. Then
\[
                    \boxed{\displaystyle
                        (j+1)(1+j+k_W)\gtrsim_\gamma A.}       \tag{1}
\]
In particular for \(k_W=O(\sqrt A)\) there must be \(\Omega(\sqrt A)\) such sites **at this one owner starting from x**. The corresponding components are disjoint. After dropping at most a bounded number of original losses and excessive orders, they are true full two-contact pieces between q and y with the price guards of [the return-core argument](radial_active_return.md#4-where-the-other-activations-are-located). There is no lower bound here on the maximum of an individual piece relative to A.

When \(n\le D^{1+q_*-\epsilon}\), at the [shared cost exponent](expander_shared_metric.md#1-statement) \(q_*>2\), every fixed \(0<\gamma<\min(1,\epsilon/q_*)\) qualifies at all but \(o(D)\) sites on the angular interval I by the approach bound. At those sites (1) applies at once to **every** incident W meeting the price test, with no loss for the degree of x.

## 2. Discovering the next joint

Suppose the ratio in (1) tends to zero along a sequence. Put \(v=A/(4(j+1))\), so \(1+j+k_W=o(v)\) and v is at least a fixed positive power of n. Use no vertices of P apart from x when measuring distances in the graph induced by \(W\cup\{x\}\).

Maintain a set Z of b different joints counted by j, all at this distance at most bv from x, starting with the empty set. In each step \(b\le j\). Some component K of \(W-Z\) meeting C has a proper price above \(4v\) between different exterior labels. Indeed split the given passage of price at least \(3A\) at every visit to Z. There are at most \(b+1\) pieces including possible one-edge pieces. Their interiors are on C by the original passage, so otherwise their total would be at most \(4v(b+1)\le A\). Here K is taken with its **entire** induced open part, including any components hanging from its retained joints.

All exterior labels lie among P, y and Z and are connected outside K. In fact P together with y is connected by the original end edges. Each selected joint has a path to y through its own hanging component, of length at most s by the incidence test. This whole component misses K. After removing its joint it cannot be in a component meeting C, since in \(X-y\) it had no other contact. Thus the true boundary matching of K costs at most \(k_W+1+b=o(v)\).

Choose a source label a of K. If x is a label, take \(a=x\) with trivial prefix. Otherwise \(b\ge1\), and K has a label in Z since W is connected. Choose among its Z labels one of smallest distance from x in \(W\cup\{x\}\). A shortest prefix to it costs at most bv and misses K. Indeed first entry would have to be through another such Z label at a smaller distance. It also misses every other exterior label of K.

Apply [the true label graph theorem](shared_anchor_cut.md#5-connected-choices-on-the-label-set) at target v. The maximum guard, polynomial scale and matching guard have just been checked. It gives an actual activated passage from a to a different label t through K with both unit prices at most v. Its open adjustable part is inside K. The cut is between a and all other labels. Prepend the chosen prefix to this passage.

* If \(t\in P\), we have \(t\ne x\) by the source rule. Both new paths are simple and meet P only at x and t. They cost at most \((b+1)v\le A/4\) and avoid y. Geodesicity off y and the clean four-price condition at x preclude this unit change.
* If \(t\in Z\), append the s-short route from t to y inside its hanging part. Its open sites miss K and P and they miss the prefix from x. Indeed that prefix avoids t and in \(X-y\) cannot enter this part without t. We have an activated approach through \(A/4+s\le A\). But the whole passage through K is on C. It cannot enter a hanging component and leave it in \(X-y\) because both ends are in C and the component has only one joint. The adjustable open part meets C, a contradiction.
* Therefore \(t=y\). This is an activated approach of price at most \((b+1)v\). Its open adjustment is in one hanging component V outside C. Since V meets K, and K meets C, the joint of V must also be **inside** K. The path from x passes this joint on the way to its adjustment and the prefix to the joint lies in \(W\cup\{x\}\). It has cost at most \((b+1)v\). We have found a new site counted by j but outside Z.

Adding it to Z verifies the invariant for one more step. This cannot continue through b equal to j. The numerical assumptions on the activation test hold uniformly along the denying sequence, since choosing one failing step at each order would itself give an admissible contrary sequence. This proves (1).

## 3. Scale and checks

For \(M_W\ge3A\) and a bound \(k_W\le H\), (1) gives \(j+1\gtrsim_\gamma\min(\sqrt A,A/(1+H))\). For example, at polynomially many distinct owners with subpower contact counts one can sum the square-root orders in actual disjoint hanging components before any estimates inside them. Repeated witnesses at different starts of a **single** owner have no disjointness conclusion here.

[Finite checks](radial_receiver_growth_check.py) with [receipt](radial_receiver_growth_check.txt) verify the nearest-source rule, connected exteriors, the split at selected joints and both terminal restoration cases on synthetic networks. They do not certify the separate activation theorem.

There is one direct way to add counts at different starts of the same owner. If those starts have P separation greater than \(2A\), a joint discovered at two of them would give a walk between them in \(X-y\) of cost at most \(2A\), contrary to geodesicity. Thus the corresponding sets of joints and the selected hanging components are disjoint. The same applies at several approach thresholds bounded by A.
