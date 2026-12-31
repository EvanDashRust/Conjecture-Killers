# Boundedly many independent hub openings and a subpower bound for all other label openings

31 December 2026 UTC. Applies to the linear family in [common receiver pressure](common_receiver_pressure.md) and [its short-pair variant](short_hub_pressure.md). It concerns disjoint paths in a physical component of a deletion. It does **not** infer that a single fold of all receiving labels is dyadic-free.

## 1. Simultaneous conditions

Use the physical path P, with at most one formal marker step, its logical projection L, the actual removed site y, and the selected linear family of distinct logical components W with distinct assigned P contacts. Write \(K=o(M)\) for k in the linear-m case, or the total local price count of the short-m case. We use the following common facts.

* P has \(\Theta(M)\) sites. A set \(S\subseteq V(L)\) of size \(O(K)\) accounts for all but at most four L contacts per W. Different W have disjoint open expansions, also when their actual incidences to y and P are restored. A proper passage in a record has open interior in the record and no intermediate P or y site.
* For each W put \(b_W\) equal to the largest number of bare steps on a proper P-to-P passage in W. On the retained family \(b_W\gtrsim M/K\to\infty\), and every proper P-to-P passage has true price at most \(2b_W\) by [the incidence charge](common_receiver_pressure.md#4-the-incidence-charge) or [the bin version](short_hub_pressure.md#4-paying-for-incidences-from-the-bin-counts). All P contact sites of a logical component are logical. Paths from y to P through such a component have actual maximum \(O(M)\) after dropping \(o(M)\) components. Indeed [access to macroscopic slots](arm_access_consequences.md#1-uniformly-small-nonbare-bills) bounds their entire nonbare charge by \(o(M)\), and their logical length is \(O(M)\). Split the base at e first if it contains that step.

At a W allow all proper paths of a power length with distinct endpoints in \(\{y\}\cup V(P)\), with edges of the restored record only. Their lengths are at least two, since they have nonempty open interiors. A packing here means disjoint **open interiors**, with end labels allowed to repeat. Let \(r_y(W)\) be its maximum size using just y-to-P paths, and \(r_P(W)\) the maximum using P-to-P paths only.

There is an absolute upper bound \(O(M)\) on \(\sum_W r_y(W)\). Consequently on a linear subfamily all \(r_y(W)\) have one common constant bound. Moreover, after losing \(o(M)\) records, uniformly
\[
               r_P(W)=o\!\left(\log^2(2+b_W)\right) .          \tag{1}
\]
One can replace the square by \(1+\epsilon\) for each fixed \(\epsilon>0\). This latter estimate allows many more labels in S than a power of M strictly below one.

## 2. Proof

For the first sum use one maximum packing per W. In either real portion of P the coordinates \(x+Q\) are distinct for y-to-P arms of power Q ending at x. Indeed two equal coordinates at different x give a cycle of length twice the larger power by following the P gap. At equal x equal powers give the same conclusion by disjoint interiors. The P gaps used in this comparison are real, and both arms avoid every other P position. All the images in either portion fit in an integer interval of order \(O(M)\) by the preceding price bound. This proves the first sum. A constant cutoff for \(r_y(W)\) large enough thus leaves a linear number of components.

For the other sum use maximum packings of the second type, as a separate test. Put \(\tau=\min_W b_W\to\infty\). At one dyadic price D the projected paths form a simple dyadic-free graph. Two equal pairs close at \(2D\), and an ordinary dyadic in the projection lifts at multiplier D. The graph therefore has at most twice as many edges as vertices by the genuine order comparison. Only
\[
             O(K)+4\#\{W:2b_W\ge D\}
\]
vertices are needed, by the common contact set. For any fixed \(a>1\), give a path in W weight \(1/\log_2^a(2+b_W)\). The \(O(K)\) term in the projected edge count costs at most a constant times
\[
           K\sum_{D\ {\rm dyadic},\ D\ge2}
                     \frac1{\log_2^a(2+\max(\tau,D/2))}
                  = O_a\!\left(K\log_2^{1-a}(2+\tau)\right).
\]
For the other term use the scale bound \(1/\log_2^a(2+D/2)\) at D, but also the \(\tau\) bound for \(D\le 2\tau\). Summing all these weights per W over its allowed D gives \(O_a(\log_2^{1-a}(2+\tau))\) as well. Thus the total weight is \(o(M)\), proving (1) and the claimed generalization by a slowly decreasing cutoff.

In particular when any number of pairwise disjoint regions inside W have their own guard contacts merged, all but \(o(\log^2(2+b_W))\) can have no new dyadic or duplicate from this merger, provided the contacts merged are true exterior labels, the regions contain no such label inside and their tests retain a subgraph with no other vertex identifications. Each failed region would exhibit a proper opening to distinct actual labels. If every possible opening in the regions would have y as one endpoint, the number of failures is **bounded** on the selected linear family. This last condition applies outside the proper power hull when at most one of its old endpoints is included in the merger, just as in [the single-label narrow test](linear_terminal_unbounded.md#5-narrow-records-and-a-safe-joint-fold).
