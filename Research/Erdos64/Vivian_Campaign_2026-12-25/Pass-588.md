# Pass 588 — Low-cardinality deletions on one actual hierarchy branch

30 December 2026 UTC. This combines Mabel's new [two-deletion cardinality theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/a62eac7c35109fc506eb0f9bc4b114df3e752dc3/Research/Erdos64/work/astra63/two_deletion_count.md), notably its proof before charging a power fan to a second deletion, and her [nested narrow-deletion theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/58327e0bd541f9b58597b63ae043cdb528c09290/Research/Erdos64/work/astra63/nested_deleted_receivers.md). The result localizes a small ordinary **cardinality**, even when its actual length range is wide. It also gives a separate simultaneous ancestral-menu refinement for narrow-spread observations. The asymptotic counting inputs are written dependencies, not end-to-end formal verification.

## 1. Scope and statement

Let \(X\) be a finite simple 2-connected dyadic-free graph of order at most the genuine one-defect minimum \(N\); write \(d\) for its number of deficient (degree below three) sites. Use the actual ordinary body forest and physical inclusions in the nested-deletion theorem. In particular an ordinary raw body has no exterior contacts except its two ports; descendants lie within one actual expanded slot of each ancestor; incomparable bodies have disjoint open interiors and edges, sharing at most ports. Each edge of an ordinary slot is on a path between its anchors. Use proper rigid occurrences \(P\) with the incoming marker realized by the **whole actual exterior network**. That exterior has all its edges on real port-to-port paths by 2-connectivity, as shown in the nested theorem §2. A genuinely 3-connected whole graph with no artificial marker is also admissible. The exceptional root with a nonexistent marker network is not used in the cardinality theorem below.

For an interior skeleton receiver \(y\) of \(P\) (neither marker pole), prescribe two distinct surviving skeleton sites. Let \(p_P\) be the maximum physical length of paths between them in \(X-y\), and \(k_P\) their number of distinct lengths, using **all** such paths. For a sufficiently small absolute \(\epsilon>0\), call it count-poor if
\[
                   k_P+d+1\le \epsilon p_P.                 \tag{1}
\]
Then:

* The rigid occurrences having count-poor observations lie on a single inclusion chain. At any one such occurrence at most one receiver admits (1).
* At an earlier occurrence \(P\), every later count-poor occurrence \(Q\) lies in a real slot incident to the earlier receiver \(y\).
* For some absolute \(c>0\), all earlier/later choices of count-poor observations satisfy
\[
                         k_Q\ge c p_P.                       \tag{2}
\]
  Thus \(p_Q\ge(c/\epsilon)p_P\); choose \(\epsilon<c/2\).
* At each count-poor occurrence its receiver has at least \(c p_P\) **different actual incident slots** (after decreasing \(c\)). Also \(p_P=O(\operatorname{circ}(X))\). The sum of one selected scale per occurrence along the chain is \(O(\operatorname{circ}(X))\), and there are at most logarithmically many such occurrences in the actual circumference.

This is not a statement about arbitrary endpoints inside a slot, partial menus that omit exterior returns, or marker-port receivers. It is a new localization for full ordinary menus at nonport receivers, with no relative-spread condition.

## 2. Extract the power fan before using a second deletion

Fix one \(P,y\) and its observation, using the actual exterior as one expanded edge of its simple 3-connected completed skeleton. The proof of the two-deletion theorem supplies the following intermediate inequality:
\[
                  p_P\le C_0(k_P+d+1+f_P),                  \tag{3}
\]
where \(f_P\) is the largest size of the following three actual banks (zero for an empty bank). Each is a set of simple power-length spokes from \(y\) to a rail in \(X-y\), private except for \(y\) and possibly repeated feet; a spoke avoids the rail until its foot.

1. Direct edges to \(y\) at sites of the original longest rail.
2. The one selected power path from each assigned, nondeficient component having a power path to \(y\), in the original longest-rail proof, with distinct assigned representatives on that rail. A representative is not necessarily the chosen spoke foot.
3. The retained replacement stations with power routes to \(y\) in the disjoint-interval randomized replacement proof. These feet are distinct, and the resulting rail has the same surviving skeleton ends.

To obtain (3), follow the counting proof §§3–4 but do not invoke the bound from the second deletion. Chord charges, deficient supports, wide power hulls and replacement stations ending on the new rail still cost \(O(k_P+d+1)\) by the cited ordinary counting arguments. The assigned components with a power to \(y\) cost their number, and the kept replacement stations ending at \(y\) cost their number. Equation (3) of that proof bounds the number of original assigned sites by four times the component count plus \(O(k_P)\); the disjoint-interval selection and replacement expectation bound the total narrow count by a constant times the retained stations. The direct \(y\) incidences cost their number. These are precisely the three banks above. The repeated-foot logarithmic term in the original two-deletion theorem occurs only when deleting the *second* vertex; it is not needed to keep the whole original bank. All these banks retain the actual powers, not projected lengths.

Thus (1), for sufficiently small \(\epsilon\), forces a bank of size at least \(\rho p_P\), for an absolute \(\rho>0\). Its rail is an actual simple path between surviving skeleton sites. Every foot is a skeleton site: if it lay in the interior of a network traversed by the rail, its spoke could not leave that network without touching another rail vertex; the deleted hub is not an anchor of a traversed network. This is the path-localization observation of Mabel §1 and applies to the actual replacement rail too.

## 3. The single-slot clearance lemma

The large bank can be kept in \(P\) itself. A spoke that leaves \(P\) has to use a port of \(P\) internally: the hub is not a port and the feet are skeleton sites in \(P\). At most two spokes do so. The rail can cross the exterior network at most once, as it is simple and has only the two exterior contacts. Its parts in \(P\) therefore comprise at most two subpaths. Retain all surviving spokes on the more populous part, trim to the extreme feet, and obtain a local bank of size at least \((f_P-2)/2\).

For this local bank we can clear any one actual expanded slot of \(P\), losing at most a constant fraction of the bank, including when the slot contains a port shared with a deeper body. There are two cases.

**A slot not incident with \(y\).** Any spoke using its interior or edges must reach one of the two anchors internally (the foot could be the other anchor). Therefore at most two such spokes exist. The rail either misses the slot or traverses it completely, since the rail ends are skeleton sites. Removing that passage leaves at most two rail pieces including the anchors. Keep the more populous piece and trim. At least \((f-2)/2\) of a current local bank of size \(f\) survives outside the slot's own edges and open interior.

**A slot \(e=yv\) incident with \(y\).** The rail avoids the whole open slot since it avoids \(y\), has surviving skeleton ends and can enter the truncated network only through \(v\). We claim at most **one** selected spoke uses that slot, not merely an estimate on its price.

If \(v\) is not a rail site, any such spoke must pass through \(v\) internally, and privacy gives at most one. If \(v\) lies on the rail, any spoke using the slot must terminate at \(v\). For the direct and distinct-station banks this gives at most one. For the original component bank every such nontrivial spoke lies in an original component contained in the open slot: deleting \(y\) and the rail removes both contacts. The sole possible assigned rail representative for that component is \(v\); representatives were distinct across used components. This proves the same at-most-one assertion even with repeated feet. In particular the local bank uses at most one path per real incident slot. Each begins in a real incident slot, so the degree conclusion follows. This is why simply applying the two-port deletion argument when the hub is itself a descendant port would be insufficient.

Clearing a slot by this lemma leaves a real rail and real private spokes outside that slot, allowing anchors to be retained. No assumption that the many paths are distinct in their *lengths* is needed for the topological clearance. Their power lengths will be used by the visibility theorem.

## 4. Visibility in an actual surviving common block

Use the fan lemma of the two-deletion theorem §2: in the actual 2-connected block containing a prescribed pair, a private power fan with \(f\) spokes implies at least \((f-2)/2\) distinct lengths for that pair, irrespective of where the rail and hub occur. It allows repeated feet.

The relevant block exists, not merely an abstract completed graph. For an observation at \(Q,z\), the expanded \(R_Q-z\) with the actual external return is 2-connected at its surviving skeleton sites. Every surviving full network whose edges are on real anchor-to-anchor paths lies in the same block: take a simple alternate skeleton path between its anchors, lift outside that network, and append the real through path containing the indicated edge. In particular all edges of the actual exterior of \(Q\) lie in this block, since \(z\) is not a port and every exterior edge is on a port-to-port path. Full nonincident slots of an earlier observation likewise lie in its actual common block. This argument avoids using an artificial marker to price a path.

Now consider two different count-poor occurrences, after taking their local banks.

* **Incomparable.** The \(P\) bank lies in the actual exterior of \(Q\), and vice versa. Neither interior receiver is a port shared by the two bodies. Thus \(k_Q\ge c p_P\) and \(k_P\ge c p_Q\), impossible for small enough \(\epsilon\).
* **Nested.** Suppose \(P\) is earlier and \(Q\) lies below one slot \(e\) of \(P\). Apply the clearance lemma to the \(P\) bank. It leaves a linear-size subbank in the exterior of \(Q\), even if the earlier receiver is one of \(Q\)'s ports. Therefore \(k_Q\ge c p_P\).
* **Reverse transfer.** If that containing slot \(e\) is not incident to \(y\), the whole local \(Q\) bank belongs to the real surviving full slot \(e\) in \(X-y\), hence is in the common block of the observation at \(P\). Thus \(k_P\ge c p_Q\), again impossible. This proves the claimed incidence condition.

The harmless losses of two spokes in localization, two after clearing, and two in visibility can be absorbed by decreasing \(\epsilon\) in (1), since \(k_P+d+1\ge2\). Uniqueness of the receiver within one rigid occurrence follows directly from Mabel's two-deletion inequality. The constants here are unevaluated, with dependence only on the cited ordinary absolute constants.

For the circumference assertion, consider the local fan with at least two spokes. From its first rail foot, all routes along the rail in the forward direction followed by a spoke to \(y\) have distinct lengths. Equality at different feet would create the dyadic of twice the larger power; equality at the same foot also yields a dyadic (or a duplicate unit edge), by the original visibility proof. Fix one spoke at the first foot. Every other route forms a simple cycle with this fixed spoke, so its length is at most \(\operatorname{circ}(X)\); the fixed spoke is also shorter than this circumference. Hence the order of the bank is at most \(\operatorname{circ}(X)\). The geometric growth in (2) now gives the sum and number-of-occurrences bounds.

As an additional consequence at the genuine minimum, for a growing count-poor sequence with \(k_Q+d=o(p_Q)\), the actual **whole** exterior of \(Q\) has maximum port-to-port path length \(o(p_Q)\). Use the exterior menu visibility and the linear ordinary terminal count exactly as in the nested theorem §2: the exterior has at most \(d+2\) deficient sites. Its longest cycle is at most twice its terminal maximum. Any cycle meeting both sides has exactly one exterior passage. Thus all physical cycles of length at least \(\lambda p_Q\) for fixed positive \(\lambda\) must spend all but \(o(p_Q)\) edges inside \(Q\). The stronger small relative *spread* premise is unnecessary here. This does not bound the count of small cycles in its exterior.

## 5. For the narrow-spread subchain: simultaneous ancestor choices

There is also a geometric refinement of the original narrow-spread chain, developed in the parallel review of the nested theorem. Keep the narrow-supply hypotheses of that theorem (they are not consequences of cardinality poverty alone).

At an earlier narrow rigid node \(P\), let \(e=yv\) be the slot containing a later node and select a different high-price sibling \(f=yw\). In the 2-connected skeletal deletion \(R-y\) there is a simple \(v,w\) path through the marker: two disjoint approaches to the marker endpoints, allowing trivial links, suffice. Add \(e,f\), remove \(e\) from the circuit, and replace the marker by the actual exterior path previously built. We obtain a simple real exterior path between the ends of \(e\), using the full menu of \(f\) independently of the previously constructed exterior menu. Add the two actual serial flanks to the next raw child's ports. At intermediate ordinary nodes between narrow observations, take a circuit through their incoming marker and the containing slot, using the same actual exterior substitution and flanks. In a marker-free highest root use a \(v,w\) route in \(R-y-\text{marker}\), which is connected, rather than pretending that the marker has a price.

Proceed through the chain. Different choices of the outer exterior path, the chosen sibling passage, and the fixed serial flanks have disjoint supports except their intended anchors. At the deepest observation the whole actual outer return is independently visible by the nested theorem §2. Thus one translate of the **sum** of the full chosen sibling menus, not just the separate translates, lies in its ordinary menu. If the selected menus are \(A_i\), then
\[
                 k_Q\ge 1+\sum_i (|A_i|-1),\qquad
                 h_Q\ge \sum_i \operatorname{diam}(A_i).
\]
One can alternatively use the union of all possible fixed-offset transitions for each level before taking the independent sum, since every chosen transition admits the same marker replacement. This does not guarantee an interval of comparable width. One consecutive pair from every chosen sibling gives a real interval of width at least the number of chosen levels; additional overlap/interpolation would be necessary to force a dyadic.

Also close the exterior chain with one real port passage of the deepest occurrence containing a designated slot, prior to deleting its receiver. A single actual simple physical cycle then has independent chosen menu slots from all levels. For any independent actual interval choices on these slots, Pass 586's signed interval inequality charges their summed excess to the residual minimum bill minus three. The residual bill is not bounded by this topological construction. The novelty here is independence of actual ancestor passages, not simply re-summing geometric scale estimates.

## 6. Controls and frontier

[Independent topological controls](CheckNestedFans588.js) sampled 100 actual nested rigid/slot expansions sharing real ports, with 4,836 rails, 14,508 banks of the three types, 23,315 paths, 43,524 incident-slot tests, and 191,754 surviving-block checks. They check the clearance/locality and actual block membership rules, including shared ports and repeated feet. They do not simulate a large dyadic-free minimum (many control graphs contain dyadic cycles), or prove the ordinary asymptotic counts. The parallel review separately reported 7,704 nested wiring choices testing simultaneous physical route composition; that report is not an independent replay here.

The new chain theorem removes the possibility of many independently exceptional nonport receivers with sparse ordinary menus, even when the menus have very large ranges. It still leaves one exceptional branch, possibly one dominating occurrence, marker-port exceptions, and the need for usable consecutive or modular physical intervals. No unconditional finite ceiling or unrestricted resolution is claimed.
