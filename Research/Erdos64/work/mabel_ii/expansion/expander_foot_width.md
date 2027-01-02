# Width and parity supplied by one physical contact hull

2 January 2027 UTC. No extremality of the reference route is required. This proof counts the **full menu spanning all contacts** of one open component. A route may return to the rail between the extremes. It must be one simple traversal. This gives a price test on the intermediate-scale contacts of [a common-power arm](shared_same_power.md).

## 1. A full hull

Let Q be a simple path in a finite simple dyadic-free graph. Let W be a connected component off Q all of whose sites have degree at least three. Its contacts are the sites on Q incident to W. Suppose there are at least two. Write \(x_1<\cdots<x_k\) for their Q coordinates and \(s=x_k-x_1\). Keep W, all its actual contact edges, and the Q segment from \(x_1\) through \(x_k\), but no other edges. Require this graph to have strict order below the numerical one-defect cutoff N.

Let A be the set of actual lengths of simple paths in the indicated graph from \(x_1\) to \(x_k\). Thus \(s\in A\). Write \(w=\max A-\min A\). Then, with an absolute c,
\[
           \boxed{\displaystyle w\ge c s,\qquad
                         \gcd(A-s)\in\{1,2\}.}                  \tag{1}
\]
The gcd is taken on differences from s. In particular a hull with only two real contacts is covered. Its proper menu alone need not have width comparable to its rail span.

## 2. The width estimate

If \(k=2\), [the two-contact chain](shared_mark_groups.md#2-one-component-and-its-true-two-contact-sets) gives a unit change on a proper traversal. For \(k\ge3\), take a spanning tree of W with one incident edge to each contact, making the contacts leaves. Three ordered contacts cannot have all their tree distances equal to their respective rail separations, since going via the middle leaf adds twice a positive branch length. Every path between two such leaves substitutes between its two tips. Thus \(w\ge1\) in every case.

Every path from \(x_1\) to \(x_k\) in W with **all contact sites** restored belongs to A, even if it uses intermediate labels. In this subgraph with no Q edges the [site-deficit estimate](../../astra63/site_deficit.md) applies with total deficit at most \(2k\), since only contacts can be low. Its maximum is at least twice its minimum plus \(1-3k\). The maximum is at most \(s+w\) and the minimum at least \(s-w\). Hence
\[
                                s\le3w+3k .                     \tag{2}
\]

It remains to handle \(k\ge s/4\). Use distance \(\phi\) from \(x_1\) in the kept graph including the Q segment. On every step \(j,j+1\) of this segment put
\[
                 \delta_j=1+\phi(j)-\phi(j+1).
\]
These are nonnegative integers and sum to \(s-\min A\le w\). Call a Q site bad if some positive-length interval I containing it has \(\sum_{j,j+1\in I}\delta_j>|E(I)|/2\). There are at most \(8w\) bad sites. Indeed take such intervals greedily by decreasing length with disjoint closed spans. Each retained span of length d accounts for at most \(3d+1\le4d\) sites and the sum of the lengths is at most \(2w\).

Group successive contacts into disjoint triples, discarding the last one or two leftovers. Discard triples of span above 100 and triples with a bad site **anywhere in their closed span**. There remain at least
\[
                             k/3-1-s/100-8w                    \tag{3}
\]
triples. Each remaining span has \(\delta_j=0\) at every step, by testing a single edge. In particular every tree turn between its contacts costs at least its coordinate difference. At least one of the two adjacent pairs has a strictly positive gain over that separation, by the middle-leaf argument. Retain one such turn per triple and denote its gain by g.

Select turns greedily by decreasing g, omitting every turn meeting the selected one. If two turn paths meet, a route in their union joins their two extreme tips at price at most \(200+g+g'\). The coordinate difference between those extreme tips is at most twice that bound, since the distance labels \(\phi\) drop by a total deficiency of at most half that difference on their span. For a turn of gain g and every omitted turn with \(g'\le g\), all their tips are consequently within \(400+4g\) coordinates of any one tip of the selected turn. The number omitted, including the selected one itself, is \(O(g)\) by distinctness of the tips and \(g\ge1\). The chosen turns have disjoint supports and disjoint closed spans on Q. They concatenate on one simple path, so their gains sum to at most w. Thus (3) is at most \(O(w)\). Together with \(k\ge s/4\) this gives \(s=O(w)\) using \(w\ge1\). At \(k<s/4\) the conclusion follows directly from (2).

## 3. The parity test

It remains to treat \(k\ge3\). Suppress the open stretches of Q between successive contacts, retaining their actual lengths as weights. Add a marker \(x_kx_1\), making a cycle on the contact list. It is a new edge since \(k\ge3\) and the original construction kept only path edges on the rail.

If a connected nonempty \(U\subseteq W\) has at most two exterior neighbors, it has exactly two by strict comparison. The augmented graph is 2-connected: after any ordinary deletion each component of the remaining W still sees a contact, since otherwise it was a full part behind one joint. After deleting a contact, W and the other contacts remain connected. Thus a cycle through the marker and an edge incident with U gives a genuine traversal of U between its two contacts. The unit change in the true two-contact chain proves \(\gcd(A-s)=1\).

Otherwise the augmented simple graph is 3-connected. After two contact deletions, W connects all survivors. If at most one contact is deleted, all surviving contacts are connected by the cycle on them. Any omitted component would be inside W behind at most two neighbors. This proves the claim including a single-site W.

Take any middle contact \(x_j\) and one actual edge e from it to W. It is disjoint from the marker and not in any three-edge cut with the marker. Indeed such a cut separates \(x_1,x_k\), so also needs a different contact-cycle edge. The three edges would then fail to cut a route from \(x_1\) through W to \(x_k\), since that route needs no incidence at \(x_j\). Use [the two-difference identity](../../astra63/two_differences.md) on this 3-connected graph with the stated marker. Four actual terminal routes after lifting the rail stretches have lengths \(a,b,c,d\in A\) with \(a+b-c-d=2\), since e itself has length one. This proves (1). The identity uses separate simple routes for its four values, never a path through all four choices at once.

## 4. A positional cost for many components

For any list of different such W with contact hulls on one Q, let v be the number of Q positions in the union of their **closed hull intervals**. Take disjoint intervals greedily by decreasing length. Their summed spans are at least \(v/4\) since every interval has length at least one. The corresponding independent menus have total width at least \(c v/4\) and gcd individually at most two. Their options concatenate because the components are disjoint, and any extra visit to the rail stays inside that component's own interval. In particular the whole terminal menu on the ambient path has width at least \(c v/4\).

This statement is sensitive to taking all the actual contacts in each hull. Merely assigning two arbitrary contacts in a many-contact component could miss the variation.
