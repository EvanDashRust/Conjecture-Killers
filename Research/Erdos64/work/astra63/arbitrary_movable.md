# A movable bivalent from an arbitrary prescribed site

30 December 2026 UTC. Written extension of [the movable-step lemma](movable_step.md).

**Claim.** In any finite simple 2-connected X, choose an arbitrary site s. If there is a bivalent other than s, then there is a bivalent w different from s for which two simple s,w paths differ by one or two.

When s itself is bivalent this is exactly the cited lemma. Otherwise s has degree at least three. Suppress all bivalents, keeping the real strands and their lengths. Designate one edge incident with s as the initial virtual edge. Its strand remains available as an external approach. There is no loop, by 2-connectivity.

If two nonvirtual edges are parallel, order their endpoints x,y so that \(s\ne y\). Use an s,x approach avoiding y, trivial at \(s=x\). Neither parallel strand has s in its interior, and the approach may stop on first reaching x. On the longer strand of length A, the other having length D, choose the bivalent at position \(\lfloor(A+D-1)/2\rfloor\) from x. It is internal since \(A\ge2\) by simplicity and \(1\le D\le A\). Going directly from x or first traversing the other strand gives the claim.

In the remaining case forget a possible nonvirtual parallel to the virtual edge. Extract the final simple 3-connected graph R with a virtual edge uv precisely as in [the reduction](movable_step.md#the-piece-containing-the-switch). At every two-site cut retain a component missing both old poles and its incidences to the cut sites as the new poles. All nonpoles retain their stars, so the order stays at least four. Write H for the expanded nonvirtual edges of the final R. The only possible exterior incidences of H are at u,v, and there is a u,v path outside its open interior. Initially use the designated strand. On each reduction use a discarded component reaching both new poles, replacing the old virtual edge by its former exterior path if needed. Thus s either is outside H or is one of u,v. If outside H the [original peripheral proof](movable_step.md#peripheral-cycles-force-uniform-strand-lengths) works unchanged. In its final unit-length case the required bivalent \(w\ne s\) exists by hypothesis.

## The source remains a pole

Let \(s=u\). It is unnecessary to approach a vertex of a cycle already containing s. Take **only** peripheral cycles of R avoiding s. Each such cycle C is induced with connected nonempty complement. Every original site z of C can be reached from s up to its first contact z, since z has an incident edge to that complement. Expand any use of the virtual edge by the exterior path. The expanded approach avoids the physical cycle except at z.

Suppose there is no desired pair of paths from s. On the expanded cycle of length n use
\[
           h=(n-1)/2\quad(n\text{ odd}),\qquad
           h=n/2-1\quad(n\text{ even}).
\]
From any bivalent position both sites at cyclic distance h must be bivalent, since an original site at that distance would give the switch after its private approach. Thus the bivalent positions are invariant under translation by h. For odd n or n divisible by four the gcd is one, so there are none. Otherwise the gcd is two, and if any are present they fill exactly one parity class since there is an original vertex. Thus the edges of C all have length one, or all length two in which case the number of its original vertices is odd.

By [cycle decomposition avoiding s](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided), every cycle of \(R-s\) is a symmetric difference of such peripheral cycles. In each resulting cycle the edges of each individual length have even degree at every site. Hence that cycle is monochromatic by length. Since \(R-s\) is 2-connected all its edges have the same length, one or two.

If there is any peripheral C avoiding s with a site x admitting an off-cycle nonvirtual strand having a bivalent, we can finish immediately. Choose z at the indicated distance h from x on the expanded cycle. It is an original site even in the length-two case since then h is even. Take the private approach to z, either arc to x and the first step of that strand to its bivalent w. The approach cannot have used w because it avoided x. These are two simple s,w paths at the asserted difference.

Suppose the common length is one. Every other end of a nonvirtual strand incident with s lies on some peripheral cycle avoiding s, by the same cycle decomposition. Thus the preceding paragraph disposes of any such strand longer than one. Now H has no bivalent of X, so a given bivalent w lies outside it. Choose a peripheral C through v avoiding s and use the private approach to the indicated z at distance h from v. This approach cannot use the virtual edge because v lies on C and \(z\ne v\). Hence the two s,v paths obtained by the arcs are inside H. In \(X-s\) join w to v, stopping at the first hit of H, necessarily v. Appending this path in reverse gives the required two s,w paths.

Suppose the common length is two. Take any peripheral C avoiding s. Unless the earlier switch applies, all incidences leaving C go to s, since any other such strand has length two. There is no further vertex of \(R-s\) by connectivity, and no chord of C by inducedness. Every rim vertex has its spoke to s since R has minimum degree three. These spokes are single physical edges except for the one virtual edge at v. In cyclic order take three successive rim vertices \(v,x,y\), and let w be the midpoint of the strand between v and x. The s,x spoke followed by x,w has length two. The s,y spoke, the y,x strand and the step x,w give length four. These are simple and avoid the virtual edge. This completes the proof.

The claim gives freedom at one end of one passage. Sharing its interior with a second passage is not licensed.
