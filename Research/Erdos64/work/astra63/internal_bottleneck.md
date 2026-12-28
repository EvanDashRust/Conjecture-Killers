# A single internal bottleneck cannot carry large vacated degree

This treats the remaining case of [the mixed tree reduction](mixed_vacated_tree.md) when a component after deletion of the center has at least two labels on each track. It uses exact finite comparisons and does not need shortestness.

## Statement

Use the local hypotheses of [the mixed tree reduction](mixed_vacated_tree.md), allowing its [extension without shortestness](no_shortest_tracks.md), with W a clean connected component off two tracks P,Q and \(v\in W\). Suppose the logical host has a 3-connected completion, and all incidences of W are real, into W or the two tracks in the allowed region. In particular deleting any two logical vertices cannot isolate a remaining part of W from the rest of the host.

Let U be a component of \(W-v\) having at least two distinct labels on each of P and Q. Suppose the module fails to give the signed success used in the mixed tree reduction. Then either \(\deg(v)\le162\) or
\[
                            |N(v)\cap U|\le 5 .
\]
Under the shortestness hypotheses of the original mixed tree bound, 160 replaces 162.

If the degree alternative fails there is a vertex \(x\in U\) meeting every P-to-Q path with interior in U, by that reduction. Each component of \(U-x\) reaches at most one rail. It reaches at least one by 3-connectivity after deleting x and v. Fix the color P and let S be the union of all P-colored components of \(U-x\) touching v. We prove that v has at most two neighbors in S. The analogous result on Q, plus the single site x, proves the assertion.

Every logical path with ends at distinct P sites and interior in W gives a legal replacement, Q being unchanged. Thus every slot on it is bare, since otherwise the true independent through interval yields a unit change. Two such paths between the same two sites giving a difference one or two in logical lengths are impossible. Logical squares are impossible even outside tested paths under the weak interval hypotheses. There is also no logical triangle wholly in W. A triangle has three disjoint tails to the outside cycle by 3-connectivity of the completion, trimmed to first contacts. Up to these contacts the tails are real and contained in W, apart from their last sites on the two rails. Two ends lie on the same rail. Using the two arcs of the triangle gives a step. This argument deals with a nonbare edge on either path by varying it.

## A block through the vacated center

Suppose v has at least three neighbors in S. Every component of S touches both x and v. First suppose that S has at least two distinct P labels.

Make a graph J consisting of S, adjoining v with its edges to S only. Write k for the number of edges from S to x. Include x with just its incidences to S if \(k\ge2\). Omit x if \(k=1\). As labels of J use only the direct P incidences of S. A site may have more than one label. Count those incidences for degrees when indicated. All J sites have degree at least three counting labels, except possibly one site of degree two. The possible exception is x if \(k=2\), or the single S neighbor of x if \(k=1\). The adjoined v has degree at least three even with the restriction just imposed.

Both J and \(J-v\) are connected. The latter follows from the gate contacts when x is included, and from the fact that only one component of S is possible if \(k=1\). Therefore take a nonbridge block X of J containing v, since there is a cycle through v. Project all labels onto X by the unique attachment of each component of \(J-X\), keeping labels of X at their own sites. Any such component D attaches to a unique site y of X. It has a label. Otherwise deleting x and y isolates D or \(D-x\), since v is absent from D and any edges from D to v would have to go to its unique attachment. If \(D=\{x\}\) then x would have degree at most one in J, impossible.

### There are two distinct labelled sites on X

Suppose one site y carries every label. Outside incidences of X can then be based only at y, at v, and possibly at a third site, namely x if x is included and on X, or the unique S neighbor of x if x is omitted and that neighbor lies on X. Indeed components off X in J all carry labels and therefore attach only at y. Every site of X other than these at most three sites has degree at least three within X.

Take three disjoint paths from X to the outside cycle by 3-connectivity of the completion, trimmed to their last sites of X and first contacts with the cycle. As before their interiors are real and in W. Their three starts on X are distinct, so they must exhaust the listed possible sites. Two ends lie on the same track. For their two starts, [the fixed pair with two extra bivalents](fixed_two_spare_step.md) applies to X. It is simple, 2-connected and square-free with at most one other bivalent. Its two paths extend along the selected disjoint tails, giving the forbidden step. This proves the assertion without bounding how many direct incidences meet y.

### At most one blank and at most one indirect singleton

A site bivalent in X without any projected label must be the single possible degree exception of J. Indeed every attached component has a label. Thus there is at most one blank in all of X.

Suppose an attached component D at y has only a single label p and y has only the single projected label p. A site other than y carries a different label. Use D with terminals y and p, keeping all y-to-D edges of J and all the selected incidences to p in D, omitting any terminal-to-terminal edge. Every vertex of D has degree at least three except for at most one bivalent. Every block lies on the y-to-p block chain. Otherwise there would be a nonempty connected set away from the chain attached through a single site c with neither terminal present. In the host its only possible further exit is through x, since v is not in D and all the incidences from S to y and p in this part are retained. Deleting c and x would isolate the set or its part outside x. The set cannot be just x, which if included has at least two distinct neighbors in the retained graph.

If any block on the chain is nonbridge, the [fixed pair with two extra bivalents](fixed_two_spare_step.md) gives a step between its chain ends. Indeed the block is simple, 2-connected and square-free, and has at most one bivalent other than those ends. All steps extend to y-to-p paths with the rest of the chain fixed. Extend from y through X to the different label at another site, using its own approach. This activates the step on P and is impossible. The remaining chain consists entirely of bridges, so D is just one bivalent. Consequently at a site with a singleton label there is a direct or length-two approach, and at most one site in X can need length two. That case consumes the lone degree exception and precludes any blank.

### Applying the rim test

The nonbridge-block proof of [two-mark contacts](two_mark_contacts.md#a-rim-with-repeated-labels) now applies. For clarity, its specific inputs here are as follows.

* X is a simple 2-connected graph free of triangles and squares. There are two distinct labelled sites and two distinct labels in total. Different sites have approaches disjoint up to the rail when their labels are distinct, and those approaches meet X only at their starts.
* Blanks have the required separation since there is at most one. A singleton label has the length-one or length-two approach just proved. When an indirect approach is needed there is no blank at all, in particular none at the sole interior position of an arc of length two. This supplies the special short-arc condition of the rim test without requiring the same literal opposite contact as in that proof.
* Direct approaches at two sites to the same label cannot occur at separation one or two on a rim. Two gives a square. At one, take an approach from a different label to one end of the adjacent pair, avoiding the other end. This is possible by 2-connectivity of X, including the case where the different label is already projected to one of the two ends. Use the direct last edge to the common label, or first go to the other end, giving a unit change.
* Every comparison of two paths between distinct labels is legitimate here, regardless of whether v is used. Thus short and long arcs are compared as logical paths with bare slots, or a nonbare slot already yields success.

These are the hypotheses used by the repeated-label rim test, its parallel-strand check, and the innermost 3-connected piece argument in that proof. No shortestness or three-neighbor reduction beyond the inputs above is needed there. The contradiction excludes X.

## Finishing with a single label in S

Suppose v still has at least three neighbors in S. We have just ruled out two different P labels of S. There is at least one label by the construction. Write p for the unique one. Since U has at least two P labels, there is a path from x to a different P site outside S avoiding v. Indeed all components of \(U-x\) touch x and the different label occurs at x or in a component not selected for S.

Take the graph on S with v, x and p, keeping all internal S edges and all incidences from S to these three sites, and no edges just among the latter. It is connected. The interior vertices relative to the terminal pair x,p all have degree at least three, including v. There is no part off the x-to-p block chain attached only at c. Such a part has no further exit in the host except through v. Deleting c and v would isolate it or its remainder outside v, and it cannot consist of v alone by the assumed three neighbors. Thus every block is on the chain. There is a nonbridge block because a chain of bridges would give v degree at most two. Apply the same fixed-pair step inside a nonbridge block, extending by fixed chain pieces and the unselected x-to-rail path to the other P site. This contradicts failure once more.

We have proved at most two v-neighbors on each side. No use of a gate as an internal routing site was made when it lay on a rail. The internal bottleneck x here lies in U. Components of \(W-v\) having a single label on a rail require a separate argument.
