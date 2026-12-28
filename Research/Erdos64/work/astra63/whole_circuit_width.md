# Lower powers from whole circuit widths and shortest turns

Let G be a finite simple graph with links F and ordinary unit edges \(L=G-F\), retaining all vertices. Contract light components to obtain Q, with loops and parallel edges allowed. Each link offers a positive integer interval \([\ell_e,u_e]\), with \(u_e\ge2\ell_e+1\). Require the independent dyadic avoidance test on every simple circuit using links. Use the notation of [band prices](band_prices.md), with the following **circuit** hypotheses.

For every simple circuit D of Q, including a loop or a digon, require
\[
                 j(D)\le h,\qquad w(D)\ge W>100h ,
\]
where j is the sum of shortest unit distances between the two indicated incidences in each visited light component, and w the sum of link widths. Neither the number of links in D nor the diameter of a component is bounded. There is no condition on a minimum parity join for a nonsimple projected set, and no spanning forest or maximum individual turn bound is required.

**Claim.** For some real coefficients \(p_e\), the preceding power on every shortest lift of a simple projected circuit D is \(p(D)\). On every physical simple circuit C with nonempty link set A its preceding power satisfies
\[
                             D_C\ge p(A) .
\]
Consequently the lower tests for \(r_e=p_e-\ell_e\) are strict, even with repeated visits to a light component. Equality with the preceding power on a much longer lift is not asserted. Upper tests still require the intended turn choices to remain in the band.

## Interpolation

Write \(\ell(A)\) for the sum of the link lowers on A and similarly for p. A shortest lift of any simple D is a simple physical circuit, with unit cost \(j(D)\). The [integer endpoint tests](band_prices.md#rounding-all-the-binary-words) give
\[
       0<D_{\rm low}(D)-\ell(D)< j(D),\qquad D_{\rm low}(D)\ge w(D)+2.
\]
If Q has no circuit there is nothing to prove. Otherwise apply [circuit interpolation](turn_cost_interpolation.md) with the incidence pseudometrics from the light components and P the least power of two at least \(W+2\). Thus \(p(D)=D_{\rm low}(D)\) simultaneously for all simple D. The proof below also works given this assignment directly.

For any nonempty even projected link set A, decomposed into t edge-disjoint simple circuits of Q,
\[
               p(A)>tW,\qquad 0<p(A)-\ell(A)<t h .
                                                               \tag{1}
\]
In particular the total lower link cost of every nonempty even projected set exceeds \(W-h\).

## A least failure has short shortcut arcs

Suppose \(D_C<p(A)\), and choose such a physical simple circuit C with fewest links. Put \(D_0=D_C,\ l=\ell(A)\), and let y count its unit edges. By (1) and the upper endpoint test
\[
   t(W-h)<l<D_0<p(A)<l+th,\qquad y<2(D_0-l)<2th .              \tag{2}
\]
If \(t=1\) its unit turns cost at least those on the shortest lift, so the preceding power cannot be smaller. Thus \(t\ge2\).

A visit to a light component X is one maximal unit section between successive links, allowing a single site. For each X occurring at least twice, form an auxiliary graph on its visits. Join two when a path in X of length at most h connects them with interior disjoint from C. This graph is connected. Indeed take any cyclically consecutive visits to X. The two bordering links of the intervening excursion are either one loop or distinct incidences on a common simple circuit of Q. Connect the other ends in \(Q-X\) along the intervening projected walk and simplify, allowing a trivial connection. The corresponding two physical incidences in X thus have distance at most h. Split a shortest connecting path at all its hits on C. This connects the two visits in the auxiliary graph, even if the chosen path passes through several other visits of X.

For each auxiliary adjacency choose such a connector. The two split circuits have nonempty proper link sets partitioning A. By minimality their preceding powers sum to at least \(p(A)>D_0\). One of these powers is therefore at least \(D_0\). The corresponding arc on C has lower link mass greater than \(D_0-y-h\), since adding its own unit edges and the connector must take it strictly past that power. Thus the *other* arc has lower link mass
\[
                               < y+h < (2t+1)h .                 \tag{3}
\]
Choose this short arc with its connector. Its projected link set is even and nonempty, so its lower link mass is greater than \(W-h\).

## Covering the repeated visits

View the projected cyclic walk of C as a circle of length l, assigning length \(\ell_e\) to each used link and contracting each unit visit to one position for this calculation. Let R be the union of the closed short arcs just chosen. All occurrence positions of a repeated projected vertex lie in a **single** component of R by connectivity of its auxiliary graph. Therefore
\[
                            |R|\ge(t-1)(W-h).                   \tag{4}
\]
Indeed, if the whole circle is not covered, collapse each connected covered arc to a point. A projected vertex cannot now occur in two different positions, since all its repetitions were covered in one connected component. Equivalently the projected support after contracting the covered edges is a single simple cycle on the remaining edges, possibly a loop or digon. Each even subset of A projects to an even subset of that cycle, hence uses all remaining edges or none. Thus at least \(t-1\) of our disjoint simple circuits lie entirely in R, proving (4).

Choose a disjoint family of short arcs by repeatedly taking a longest remaining one and discarding all that meet it, including at endpoints. The selected total length is at least \(|R|/3\). All arcs discarded at one step fit in the chosen arc extended at each end by its own length. By (2)–(3) each chosen arc has length less than \(l/20\). An arc of length \(l/3\) started uniformly on the circle thus contains each chosen arc with probability greater than \(1/4\). Some sector of this length contains whole selected arcs of total link mass at least
\[
                         (t-1)(W-h)/12 .
\]
If these arcs number k, the sum of their masses minus \(kh\) is at least \((t-1)(W-2h)/12>2th>y\), by \(t\ge2,\ W>100h\).

## Keeping the complementary path intact

Take the physical subpath of C from the first selected endpoint to the last, in the order inside that sector. Its complementary subpath has lower link mass at least \(2l/3\). Shortcut all k selected arcs inside the first subpath. **The connectors need not be mutually disjoint.** They are each internally disjoint from C, so the new walk avoids the interior of the complementary subpath. Erase loops from the walk to leave a simple path and close it by the complementary subpath. The latter remains intact. This produces a simple circuit with fewer links, link set \(A'\ne\varnothing\), and total lower price strictly below \(l+y-y=l<D_0\). Its preceding power is at most \(D_0/2\). On the other hand
\[
              p(A')>\ell(A')\ge 2l/3>D_0/2
\]
by (1)–(2). This contradicts minimality and proves the claim.

Only the original simple physical circuits were tested. The auxiliary connectors need not be edge-disjoint from one another, and the disconnected erasures have no price requirement. The short-arc cover uses the positive lower link prices. The individual coefficients p can have either sign.

## Limits of a ratio tested in isolation

It would not suffice to require \(w(C)/j(C)\) arbitrarily large separately on each projected circuit. Let Q here denote a power of two at least 64, and put \(P=Q^3\). On a unit path of length \(8Q\) put one link across the whole path and another across an internal segment of length four, with respective lowers
\[
                         a=P-8Q+1,\qquad b=Q-3
\]
and upper endpoints twice lower plus one. The projection has just two loops. Each width divided by its own shortest unit return is at least \(Q/8\). The individual preceding powers are P and Q. The circuit using both links has lower price \(P+Q-6\) and upper price \(2P-6Q-6\). It lies strictly between P and \(2P\). These three circuits exhaust the graph. The assigned sum is necessarily \(P+Q\), exceeding even the total lower price on the combined circuit. Thus the lower test can fail. The example has extra bivalents and uses abstract interval data.

## Related arguments and tests

The [alternative proof by a minimal nonpower](minimum_nonpower.md) assumes a bound also between contacts belonging to different projected blocks. It shows that on a suitable spanning forest, every circuit with links has an assigned sum which is a power, even before testing the actual price. The [review](minimum_nonpower_audit.md) checks that proof and gives a separate modification of the short-arc bound above.

Run [the finite control](check_whole_circuits.py) with assertions enabled and compare its [receipt](check_whole_circuits.txt). It tests compatible residue assignments on small multigraphs with loops and parallel edges by rational elimination. Of 11,792 inputs, 68 were compatible and 46 used a half-unit after normalization in the returned solution. It also checks contraction of the covered turns and the greedy arc estimate on 7,000 projected walks, including 82,150 even-subset tests, and the nested countercontrols. These finite checks do not certify the general interpolation, arc argument or graph conjecture.
