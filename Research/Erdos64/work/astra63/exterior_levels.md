# Intrinsic diameter after deleting connected regions anywhere

31 December 2026 UTC. The connected set deleted from the opening may be disjoint from both marker ends. The argument uses the [visible-cut proof](visible_cuts.md), [thinness with exterior losses](fan_thinness.md#uncharged-losses-at-exterior-sites), and [the global diameter bound](unbounded_fan_diameter.md). We do not require an induced subgraph.

## 1. Bound

Take \(G=R-e\) at a rigid opening in an ordinary physical derivation strictly below the one-defect minimum N, with e the marker of ends s,t. Use maximum opened logical circumference M and starting terminal width w, raised to at least three and one. For every fixed \(\eta>0\) put
\[
             U=1+w+M^{1/2+\eta},\qquad
             D=1+w\log^3(2+M)+M^{1/2+\eta}.
\]
Let H be a connected nonempty subgraph of G. Count z sites of H missing any R incidence. Define an exterior piece to be a component of \(G-V(H)\) with its incident edges back to H, or a single G edge missing from H with both ends there. A contact of such a piece is its endpoint in H. Let q count pieces having at least two different contacts, **excluding** pieces containing s or t in their open part. A piece given by a missing edge has no open site and is counted. Then
\[
              \operatorname{diam} H
                  =O_\eta\big(D+(q+1)(U+z)\big).                \tag{1}
\]
Every distance in H is intrinsic, using logical steps. One may use the same assertion with \(\operatorname{diam}G\) in place of D. The constants are unevaluated.

In particular, after deleting one connected set from anywhere in G, each surviving component has diameter \(O_\eta(D+z)\). For that component all deleted sites lie in one exterior piece, possibly with some of the other surviving components. There is no multiplicative dependence on the number of exposed sites here. The dependence on z itself has not been removed.

## 2. Levels and the intact side of the cut

Call a site visible when it is the first site of H on a G path starting at s or t, allowing the trivial path. Take a visible r, put \(f(x)=d_H(r,x)\), and let b be the maximum f-value of any visible site. By [visible access §1](visible_cuts.md#1-the-choice-of-entrances),
\[
                              b=O_\eta(U+z).                    \tag{2}
\]
All contacts of a piece containing s or t internally are visible. Any source in H is itself visible.

Let v maximize f and write \(m=f(v)\). For every integer level \(b\le a<m\) let \(F_a\) be the component containing v in \(H[f>a]\). These components decrease by inclusion as a increases. Their complements in H are connected. Indeed a shortest path toward r from a site outside \(F_a\) cannot enter it, since the part before hitting \(f\le a\) would have been in one component of \(H[f>a]\). Every crossing H edge has f-values a and \(a+1\).

At this level call an exterior piece active if it contacts \(F_a\), and crossing if it also contacts its complement in H. No active piece contains either marker end internally. If there is no crossing piece, **every** G path from v to r has to use an H edge crossing this level. This follows by splitting at successive visits to H. A connection outside H from one side to the other would use a crossing piece. A single shortest v,r path in G therefore pays for all levels with no crossing piece, since its crossing H edges for different a are different. Their count is at most \(\operatorname{diam}G\).

## 3. A usable crossing

Suppose there is a crossing piece. For the access argument only, subdivide each missing internal edge of H once so its exterior piece has a private open vertex. The graph G was 2-connected by 3-connectivity of R, and remains so after these subdivisions. Write W for the graph left on removing \(F_a\) and the open parts of **all** active pieces. It is connected since it consists of the connected complement in H with only nonactive pieces added. It contains s and t.

In W designate two sets of exits.

* The first set consists of sites with an H edge into \(F_a\).
* The second set consists of sites adjacent to an open vertex of an active piece.

Both sets are nonempty. Every W site adjacent to the removed set belongs to their union. There are vertex-disjoint approaches from s,t in W, one to each set. In fact attach a separate sink for each set, allowing an exit site to belong to both. Deleting either sink still permits a connection to the other by connectivity. On deleting a W site, a surviving source can reach \(F_a\) or an active piece in the original subdivided graph by 2-connectivity. Its first departure from W then gives a path to a sink. This proves the assertion by Menger, including the option of a trivial approach. The chosen exits x,y are different. Undo all subdivisions. Edges traversed inside the approaches are whole original logical edges, since all exits are sites of H.

Take an H edge from x to \(l\in F_a\), so \(f(l)=a+1\). The second exit y can use an active piece B, necessarily crossing since y is outside \(F_a\). In B choose a contact h in \(F_a\) of **maximum** f-value among its contacts there, and use any passage from y to h internal to B, or the actual single missing edge. The interiors miss W and H. The price chosen for this part does not matter. Write
\[
                 m_B(a)=f(h),\qquad g=m_B(a)-a-1 .
\]
We claim \(g=O_\eta(U+z)\). This is for some usable B at each level. There need be no linkage to a prescribed B.

## 4. Measuring the interior in a genuine marker comparison

The case \(g\le2\) needs no proof. Keep H, both approaches and the chosen y,h passage in a graph J. Every vertex not in H is on the new exterior paths. Let E be the vertex set of both approaches, together with the y,h passage except for h. Thus E includes x,y and is covered by at most two paths missing \(F_a\). In \(J-E\) take a shortest l,h path X. One exists through \(F_a\) itself. The path X is in H and, together with the approaches, the edge xl and the y,h passage, gives a simple marker route in G. Restore only the genuine slots.

Read X backwards from h. It contains a site p at f-value \(m_B(a)-\lfloor g/2\rfloor\) before dropping below that level, because f changes by at most one on H edges. This site is in \(F_a\). Its distance in J to \(E\cup\{l,h\}\) is at least \(\lfloor g/2\rfloor\). A path from p either stays inside \(F_a\) using H edges until reaching l or h, or first leaves it. Any H departure reaches height a, and the only added non-H departure there can be at h. No edge of either approach touches \(F_a\).

Apply [thinness §8](fan_thinness.md#uncharged-losses-at-exterior-sites) to J and its terminal route, with X geodesic off E. All missing stars away from E and the ends are covered by the z original sites. No charge is required for the lengths or the degrees along the approaches. In any denial with \(g/(U+z)\to\infty\), the measured distance would tend to infinity with damage sublinear in that distance, width \(w=o(g)\), the same arbitrary-path and slot bounds as in [visible access](visible_cuts.md#1-the-choice-of-entrances), and a path cover of E of bounded size. This is impossible. It proves the claim.

## 5. One charge per level, with a moving maximum

For each fixed B the function \(m_B(a)\) on levels where B is active is nonincreasing, because \(F_a\) shrinks. In particular \(m_B(a)-a\) decreases by at least the difference in the two levels. This works even if the maximizing contact changes or B stops being usable for routing. Thus B can be chosen in §3 at only \(O_\eta(U+z)\) different levels. Charge the other levels as in §2. We obtain
\[
          m\le b+\operatorname{diam}G+O_\eta(q(U+z)).
\]
Together with (2), the global bound and \(\operatorname{diam}H\le 2m\), this proves (1).

If a union of k connected vertex sets is removed, every surviving component has \(q\le k\), even if the omitted sets disconnect the graph into many other components. Indeed every exterior component must contain some deleted vertex, and each of the k sets belongs to just one exterior component. In particular when \(z=O(U)\) the loss in (1) is only \(O_\eta(kU)\) in addition to the ambient diameter. The result does not assume the deleted sets were initially near any marker.

In the width regime \(w\le M^{1-\epsilon}\) with \(0<\epsilon<1/2\), for \(k\le M^{\epsilon/2}\), \(z\le M^{1-\epsilon}\), we obtain intrinsic diameter \(O_\epsilon(M^{1-\epsilon/2})\), choosing \(\eta<1/2-\epsilon\). One may also count arbitrary individually deleted edges in k, and include both endpoints in the z count when retained. The statement still needs the inner damage bound. A connected deleted set may have a very large number of **different** contacts.

[Finite checks](check_exterior_levels.py) and [receipt](check_exterior_levels.txt) test the routing, monotone maximum and lower bound on distance at a chosen intermediate height. They are independent of the asymptotic results and do not assert that the samples avoid dyadics.
