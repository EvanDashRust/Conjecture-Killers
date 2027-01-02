# Many targets force length from prescribed roots

2 January 2027 UTC. This uses [the torso volume theorem](retained_sites.md). It strengthens [the contact count](radial_contact_volume.md) in a regime of large path allowance by removing the need for any tails to the separator, as well as the logarithmic loss on the square root. The selected paths can be required to end at the indicated targets. There is no construction of a cycle through two different chosen paths.

## 1. The root test

Use X, S, s, L of [the torso statement](retained_sites.md#1-setting), including the physical order tolerance and all earlier proof inputs there. In each of any number of different components of \(X-S\) choose a root and any target set in that component. Suppose **every** simple path from the indicated root to one of its targets within the component has length through D. Trivial paths are allowed. Then the total number t of targets satisfies
\[
                  \boxed{\quad t\le
              s\exp(O(\sqrt{1+D}+\ln^6(3+\ln(2L)))) .\quad}     \tag{1}
\]
There is no bound on degrees and no assumption of disjoint approaches to S. The chosen component roots may themselves be targets.

To prove it start with all vertices of the considered components retained. Call the roots and targets protected. In the current **simple** torso, repeatedly remove any nonempty connected set of unprotected vertices having at most two distinct outside neighbors there. At two neighbors keep an edge between them, simplifying duplicates. Iterate to exhaustion. We never remove a protected site. At each stage every component of the original \(X-S\) off the retained set sees at most two retained vertices, and the current graph is exactly the torso in that graph. Indeed old omitted components seeing the new removal join it into a single connected omitted piece. Connectivity through a newly used torso edge is real via its corresponding old component. Its remaining contacts are precisely the neighbors of the removal. Other omitted components keep their previous contacts. This proves the invariant including simultaneous old and new neighbor components at a repeated pair. In particular all retained components are connected to their indicated root. Components originally left unconsidered have no contacts and can be ignored.

Every simple path from one protected site to another in this final torso has at most \(2D\) edges. Lift it in \(X-S\), approach it from the designated root up to first hit and use the longer portion. When one end of the path is already the root, just use the full path to the other end. In the other case both endpoints are targets. Approaching and turning is simple, so the bound holds even on the number of original edges and hence also on the number of projected edges.

Let U be any component of the final torso off the protected sites and let P be any simple path inside U. All neighbors of U are protected. Every nonempty subset of U has at least three outside neighbors, since this holds on every connected such set by termination. Complete the protected sites of the component to a clique, retaining the old edges. This is a simple 3-connected graph since at least three such sites exist, and after two losses every remaining part still meets the surviving clique. Apply [the three-color passage](expander_three_paths.md#2-three-exterior-labels-protect-an-entire-given-path) to U in this graph. A passage between two distinct actual contacts of U retains at least \(1/15\) of the edges of P. No added edge is in it, since its open part lies entirely in U. The preceding paragraph gives \(|E(P)|\le30D\). Components with fewer than three protected sites have no such U.

Now split any simple path at its first and last protected visits. The middle portion has length at most \(2D\). Each end portion has length at most \(30D+1\), and a path missing all protected sites has length at most \(30D\). Thus every simple path of the final torso has length through \(62D+2\). Apply the torso theorem with this cap, decreased to L if helpful, to count all retained sites. This proves (1).

## 2. The length inside the retained graph

In fact the maximum **logical** length of a simple root-to-target path in the final torso suffices in place of D. For paths between protected sites, choose the initial approach in that torso. All subsequent tests in the first part are topological up to the application of the volume estimate. Hence when
\[
             \ln(t/s)\gg\ln^6(3+\ln(2L))
\]
with sufficiently large implied coefficient, one actual root-to-target path must visit at least \(\Omega(\ln^2(t/s))\) different retained sites **in that order**. It lifts to a simple path in its own component of \(X-S\). Visits to other targets are allowed. This is stronger than finding a long path carried entirely inside a large private side of one of the suppressed edges.

For example at \(L\le n\) and \(t/s\ge n^\epsilon\), fixed \(\epsilon>0\), this conclusion holds. It is valid even when almost all sites have disappeared in the reduction. Applying the test with the gate targets of [the remaining-cost comparison](radial_contact_volume.md#3-repeated-gates-in-actual-blocks) counts those sites without an assumed system of disjoint tails. The gate applications still require that **every** appropriate path to the target satisfy the stated upper bound. A bound on the shortest approach alone does not suffice.

[Controls](retained_sites_check.py) and [receipt](retained_sites_check.txt) check the suppression invariant and actual root and terminal route maxima. Equation (1) still allows subpower path lengths in the order of the original host.

### Starting from an already reduced graph

One can start with **any** torso G in [the retained-site theorem](retained_sites.md#1-setting), using the same X, S and L. Keep any components of G with their targets. Bound by D every simple path from its chosen root to a target in that component, now measured in **G edges**. Equation (1) is unchanged. Indeed deleting all representatives of components not under consideration leaves zero real contacts into the retained components from any omitted part of this type. Within each considered component successive suppression in G is still genuine suppression in \(X-S\), by exactly the two-contact invariant of §1. All root-to-target paths of the new torso still lift to simple paths of G, which is the only length test used before applying the retained-site theorem. In particular the physical cap L can greatly exceed D. This is the form for tests on a logical skeleton whose removed slots still have contacts with S.
