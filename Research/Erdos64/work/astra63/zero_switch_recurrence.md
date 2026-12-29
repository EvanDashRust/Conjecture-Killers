# Infinite occurrence and projection spacing in the zero-subgroup case

29 December 2026 UTC. Work on the one-ended unimodular tree component of [uniform_canopy.md](uniform_canopy.md), with actual label equivalence recorded as a mark. Use the words, supports and subgroup \(G\) of [unary_residue_group.md](unary_residue_group.md). Assume infinitely many direct names remain and \(G=0\).

Use an equivariant choice of the bare set \(D\). Delete the leaf names and those having a nonbare spoke. By the uniform bound and diagonal argument, after deleting at most a further bounded number of names the occurrences lie in one component of the bare edges. This component is unique since it contains all occurrences of all but finitely many names among an infinite set. Keep all those whose occurrences are wholly in that component. Thus \(D\) is defined without auxiliary choices or a distinguished root. Starting with any two cofinite choices has the same subgroup, since finite blockers can include their symmetric difference.

## Canonical finite sets of names

For a positive integer \(M\), take the hypergraph on \(D\) whose edges are the supports of switches involving at most three different names and having nonzero absolute value at most \(2M\). For each nonzero integer in the range there is a finite blocker, by \(G=0\). Hence this hypergraph has finite matching number \(k\), and a transversal of size at most \(3k\) by a maximal matching.

The union of **all inclusion-minimal transversals of size at most \(3k\)** is finite. Indeed fix an edge and branch over its at most three names. After choosing a name discard all hit edges and repeat on an arbitrary remaining edge, for at most \(3k\) levels. Every inclusion-minimal transversal within the bound is reached. This argument proves finiteness while the union itself is canonical. These countable hypergraph operations are measurable. For example, existence of a transversal within a given finite size is a countable union of tests on tuples, and all finite supports and switches are countably witnessed in the marked component.

Let \(F_M\) be the cumulative union of the finite sets through \(M\). At most two names are outside all \(F_M\). Indeed any three distinct names admit an insertion switch, whose value is a strictly positive finite integer. Those remaining at most two names form another canonical finite set. Consequently \(D\) is exhausted by countably many equivariant finite sets.

**Every name of \(D\) occurs infinitely often almost surely.** On an infinite unimodular component there cannot be a nonempty equivariant finite vertex set. Sending a unit of mass from every vertex uniformly to that set proves this by mass transport, taking the transport to be zero on components without such a set. In each of the countably many finite sets of names retain only names of finite positive multiplicity, and mark all their occurrences. These give forbidden finite vertex sets if any such name occurs. The argument uses unimodularity on the full marked components. It also applies on an invariant subclass by setting the transport to zero elsewhere.

## Switches from two independent incidences

Fix three different names \(u,v,w\) outside \(F_M\), with occurrences of \(u,w\) at \(a,b\). Let \(x,x'\) be two bases of \(v\), and let \(\pi\) denote nearest-point projection onto the tree path \([a,b]\). Switching the two independent incidences of the middle name in \(u,v,w\) gives the absolute difference
\[
 |d(a,x)+d(x',b)-d(a,x')-d(x,b)|=2d(\pi x,\pi x').
\]
The four unit spokes on each side cancel. Both choices are legitimate words since consecutive links use independent replicas. Thus
\[
  \pi x=\pi x'\quad\text{or}\quad d(\pi x,\pi x')>M.
\]
Also \(1+d(x,[a,b])>M\) by ordinary insertion. These tests hold simultaneously for every occurrence.

In particular let a ray start at a base of \(u\) and run to the unique end. For each different remaining \(v\), the projection set of all its occurrences is infinite. Every ray fiber is finite by one-endedness and local finiteness. Given any two projected levels take an occurrence of a third name \(w\) projecting strictly beyond them. The displayed spacing rule then holds for that pair of levels. In the other direction, an occurrence of \(v\) cannot lie within distance \(M-1\) of **any** ray from a different remaining name. This applies also to a second ray starting far along a side branch.

For a fixed \(r\), one can enlarge the finite blocker so that no packet of at most \(r\) disjoint switches of at most three names apiece has nonzero absolute sum at most \(2M\). The same transversal argument uses rank \(3r\). Choose \(r\) different remaining lower anchor names, their rays having a common infinite tail. For each of at most \(r\) further different names select any two projections on this common tail. The signed sum of their projection gaps is either zero or has absolute value greater than \(M\). Use a different lower anchor for each switch and a fresh upper anchor with an occurrence projecting sufficiently far. This gives disjoint supports, as required.

The spacing obstruction alone permits repeated equal gaps at many names and nested large step sizes. This does not exclude the case of infinitely many names, each of infinite multiplicity.
