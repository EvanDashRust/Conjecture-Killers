# Near-quadratic logical length with a sublinear number of damaged stars

31 December 2026 UTC. Addendum to [near-quadratic distance](distance_nearly_quadratic.md). A sublinear number of damaged sites can exceed the number of surviving isolated ears. We keep the affected regions, charging the damage inside each one, and use the merger there for power comparisons only. Actual three-contact comparisons will still have no interior damage.

## 1. Statement

The [distance theorem §1](distance_nearly_quadratic.md#1-theorem) holds with \(z=o(d)\) sites missing any incidence of the original 3-connected completion in place of a bounded number. Explicitly, under its genuine-slot hypotheses strictly below the one-defect order, for logical terminal distance d, longest physical consecutive terminal width w, largest individual slot maximum B and longest logical path L in the tested graph,
\[
       d\to\infty,\qquad z=o(d),\qquad w=O(d),\qquad
       \log(2+B)=d^{o(1)}
            \quad\Longrightarrow\quad L\ge d^{2-o(1)} .
\]
This includes arbitrary distributions of the z damaged sites. It does not allow damaged interiors of a retained slot. As in that theorem, along any such sequence of sparse-damage subgraphs with the complete terminal menus translatable into the starting menu of an ordinary derivation, one obtains \(d=O_\eta(w_{\rm root}+M^{1/2+\eta})\) for every fixed \(\eta>0\).

## 2. Keep the sides with sparse losses

Suppose otherwise and take the same fixed positive exponent gap \(\epsilon\) as in the distance proof. In [the extremal reservation argument](escape_shells.md#2-selecting-a-test-that-cannot-pay-for-another-independent-menu) allow the initial test with \(z=o(d)\) and any further test used by that argument with at most three damaged sites. The initial distance is retained up to a positive fixed fraction at any selected step. Thus the same maximality is available. The bound on w limits the number of reserved genuine menus independently of z.


The spatial deletion and the disjoint-escape input are unchanged. The latter already permits \(o(d)\) damage by [shortest-route escapes §5](shortest_route_escapes.md#5-logical-version-without-the-signed-test). In the test for too few disjoint excursions in [the shell argument §4](escape_shells.md#4-isolating-long-ears), there were still \(\Omega(d)\) disjoint escapes after the sublinear cut. Thus at that stage one may still discard whole hanging components with an original damaged site, since those components are disjoint and one needs only a fixed fraction of the list. The actual one-joint argument there uses intact interiors and applies as before.

At the resulting \(d^{1-o(1)}\) disjoint long ears, **do not discard** isolated components with damage. The [subcubic forest argument](far_ear_isolation.md#1-a-subcubic-forest-of-ears), the [three-fan selection and two-contact cuts](far_ear_isolation.md#2-a-fixed-height-witness-and-two-entrances) are entirely in the current graph. They impose no full-star test. In particular the lower bound of two outside neighbors for open subsets of the through core comes from the actual passages through those sites, regardless of the old missing incidences. Keep the open sides D with a far vertex v, the two ordinary contacts a,b and all **present** incidences to S. No further exterior incidence of the current graph is possible. D might now lack any S neighbor.

Let n be the surviving list size. Its open sides are disjoint. Keep at least half with at most \(1+2z/n=d^{o(1)}\) original damaged sites in each D. The one-D merger of all S ends with a,b retained is still checked exactly as before: any failure gives a power path between two different actual S labels, potentially through one or both ordinary contacts. The supports are private off S. At a fixed power the simple dyadic-free projection has at most \(2|S|\) edges, and by the stated assumptions the number of powers through LB is subpower. This loses \(o(n)\) records independently of the number of original missing incidences. An unused or single S label needs no identification.


Omit the merged-degree test at this point. In particular it would be incorrect to infer, after the successful merger, that a,b have degree at most two in a graph with additional damage. The next steps do not need that conclusion. The two accesses along the old ear are used only up to their first contact with D. Clipping their nonbare costs by the disjoint ear classes in [distance §2](distance_nearly_quadratic.md#2-isolated-two-entrance-regions) uses no star assumption.

## 3. Find a reserve in the actual through core

The slot obtained at a large-price test must be reachable on an actual proper passage from a. A slot in a hanging side with a damaged interior is not automatically reachable this way. The following through-core restriction fixes that issue.

In the **logical** D with its restored contacts use just the union J of proper paths from a to any of the other contacts, including b. Here the S ends are **not merged** for physical use. All their incidences are retained in J since the open D is connected. Indeed an incidence from another end can follow a path from a to its inner contact with no earlier contact, and a first edge at a can be continued to b. Every edge on the original a,b portion of the designated ear belongs to J.

For the structure of J only, identify the ends other than a to a single sink, keeping parallel incidences. This is the ordinary through core to the sink. The omitted parts attach at one joint. To verify, the core completed with its terminal edge is 2-connected since every site is on a simple through path. A path between different core sites missing the core internally, or an additional edge between them, therefore lies on some through path by disjoint approaches. These approaches do not need the terminal edge. A passage opens at its last incidence, with no other sink visit. No incidence at a or at the sink was omitted, so every lost neighbor of the core is in a single-joint side of the actual graph as well.


Each such side contains an originally damaged site. Otherwise restore the whole side with its joint, pruning a possible leaf joint. The physical graph would be a smaller one-defect example. Thus the real core J has at most \(O(1+|S|+z_D)=o(d)\) marked sites, counting the contacts, the \(z_D=d^{o(1)}\) original damaged sites in D and the joints of discarded sides. Every other site has its whole original logical star. This verifies the hypotheses of [marked slot loss](marked_slot_loss.md) at a fixed upper bound for slot maxima. Since J still contains the indicated a,b transit of length \(\Omega(d)\) in logical steps, some slot has maximum tending uniformly to infinity. By definition of J this one is on a proper passage from a. The fixed consecutive run from that slot supplies the reserve.

Returning to the **whole** D, the signed-window exclusion in [distance §3](distance_nearly_quadratic.md#3-unrestricted-prices-and-a-prescribed-deep-visit) now holds for the unconditional a,b menu K avoiding all S labels. The reserve proof used the trimmed core only for finding an activation. It did not change K, the upper bound on an arbitrary path, or the subsequent conditional maximizing choice Q through v.

## 4. Where the additional marks enter the local test

At \(H=\lfloor d^{1-\epsilon/200}\rfloor\), the only additional losses of stars are \(z_D=o(H)\). To apply [interior activation](interior_activation_windows.md), make these changes before testing the off-Q components.

* Do not designate a damaged position on Q as a start. All such positions together cost \(o(H)\) in **each** bin. They may still be contacts of the selected pieces. The nonbare price test uses no degree hypothesis on Q. There is no exclusion of substitutions crossing a marked position.
* Omit every off-Q component containing a damaged site from the designation of a resource. At most \(z_D\) such components occur. In any one source bin their **different Q contacts** in that bin cost at most \(4z_D+o(H)=o(H)\) by [the tree count](tree_normalization.md#an-ordinary-terminal-count). Assign each such contact to one component if needed. Use all its relevant incidences in this numerical count before disregarding it.


The tree bound in this use is local to the bin, with only its contact incidences tested, using true physical turns. Any between-bin-end path in that subsystem extends with the old v visit intact. Thus the measured bin section is longest and its count is \(o(H)\) by the signed-window hypothesis. The discarded components do not require full stars to pay this charge.

Every remaining U has all its interior stars on restoration of the Q and S incidences. A missing incidence into an old marked contact would itself have made its open endpoint a damaged site. Between different open U there is no edge to restore; actual open slots continue to be private. Thus neither the one-joint fold nor the ordinary component comparison uses an old internal mark.

### The prefix restriction with old marked contacts

In particular [the cap test](terminal_cap_prefix.md) is still valid. Its entrance is a source on Q. The low contacts are the other Q sites with small proper maxima. The high contacts are the actual S ends of U together with at most one large Q site. All are **exterior** contacts in the prefix argument. They are not allowed as intermediate vertices of the resulting proper prices. Before the cap test the required merger is checked on the specified subgraph with only its designated incidences, including those to the large Q site when present. The witness bound used the absence of old dyadics, not the degrees of the designated labels.

In the suffix count there are at most two endpoint losses plus the short initial strip of losses described in [the cap proof §3](terminal_cap_prefix.md#3-restore-the-high-end-before-measuring). No old marked site of Q is an interior site of the compared graph, even if the long route ends at such a site. Removing all low contact slots with high multiplicity is safe only because any suffix position reaching one of them away from the retained terminal would already give a longer-than-allowed proper low transit. The successful high merger makes a **single** endpoint; this costs at most one low site in the physical comparison. There is no step charging the number of edges originally omitted at any marked vertex.


A further powered comparison on a replacement of Q uses the true one-D merger and the original full incidences of the **kept** resources. Its reference path can visit old damaged sites without using any missing edge. Every narrower attachment test takes its own intact open support. The first alternative at the resulting stations, a one-joint side, now has no internal damage. Its two labels and its joint can be counted as damaged on a new terminal test, so the bound of three at the next level remains exactly as required. When S is empty there can be no such side, or any proper label offers, which already contradicts the local pressure test.

## 5. Finish

[The height regularity and accumulation](distance_nearly_quadratic.md#4-regular-heights-with-respect-to-the-time-spent-on-q) make no further uses of an intact star. Every one-joint comparison for [the cross-window step](cross_window_exits.md) has just been checked at actual bounded damage; the access only needs to be a real path in its private region. For the other case use the corrected reserve from §3 here in [the simultaneous interpolation](many_height_scales.md). This proves the extension. As in the bounded-damage theorem, d is a logical distance and w a physical interval width. No charge to the degree of an exterior cut vertex is implicit.
