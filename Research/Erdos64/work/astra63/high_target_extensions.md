# Distinct high targets force long excursions

30 December 2026 UTC. Written degree-free extension of [mixed rim access](mixed_rim_access.md) and [long logical excursions](occupied_logical_access.md). The finite part uses a logical ordering, even if the degree at a path endpoint is physically much larger.

## 1. Finite extension lemma

Let G be a finite simple 2-degenerate graph, all of whose vertices except a set X have degree at least three. Take \(A\subseteq V(G)\), an integer \(D\ge1\) and k **vertex-disjoint** simple paths from distinct A sites to distinct sites z of degree at least D, including trivial paths when applicable. Truncate beginnings at last visits to A so only the initial site of each path belongs to A. In particular an end in A is now reached trivially.

For each positive integer t one can obtain, each from a different one of these starting sites, pairwise vertex-disjoint paths of at least t steps missing A thereafter. Their number is at least
\[
              k-\frac{4\cdot 3^t}{D}
                              (|X|+|A|+2tk).                    \tag{1}
\]
The new paths need not have prescribed final vertices. A long original prefix can be used as is. Each originally short path which is kept is extended from its specified high endpoint.

**Proof.** Use an ordering of G with at most two later neighbors per site. For every \(W\supseteq X\) the number of components of \(G-W\) is at most \(2|W|\). Indeed the earliest vertex of each component has a neighbor earlier than it since its degree is at least three. This neighbor is in W and can pay for at most two components. This is also the basic charge of [cut orientation](cut_orientation.md).

Keep t steps of each path of length at least t, and all of each shorter path, letting B consist of all kept sites together with A and X. Thus \(|B|\le |A|+|X|+tk\). Take a maximal collection of disjoint extensions of length exactly t starting at different short-path ends z, with all other sites outside B. Let S consist of B and all extension sites, so
\[
                      |S|\le |A|+|X|+2tk .
\]

Call a short-path end unserved if it got no extension. Consider any component K of \(G-S\) neighboring an unserved z and fix one of these adjacencies \(zu\). No simple path in K from u has \(t-1\) edges or more, else it gives an extension, contradicting maximality. When \(t=1\) there is no such component. Otherwise take an ordinary depth-first spanning tree of K rooted at u. It has at most t vertex levels. All graph edges of K join comparable vertices in this tree.

In every such component delete the tree layers in order starting at the root, simultaneously over the components. At every round the as yet undeleted subtrees are distinct components in the graph off the enlarged S. Indeed they are connected by their tree edges, and no two surviving incomparable subtrees are joined by a graph edge. The number of roots to delete is at most twice the size of the current deletion set by the first paragraph. After at most t rounds the union of S with all these components therefore has order at most \(3^t|S|\).

This union contains **every original neighbor** of every unserved z. Its induced subgraph has fewer than twice its order in edges by 2-degeneracy. Summing degrees of the distinct unserved ends therefore yields at most \(4\cdot3^t|S|\), proving (1). The concatenated selected paths are simple and disjoint since the extensions meet B only at their individual starts.

## 2. Reduction to sparse receivers

Use a genuine rigid opening in the setting of [mixed rim access](mixed_rim_access.md#1-the-escape). Its logical graph is 2-degenerate by full restoration under the strict one-defect comparison. The only possible losses for the minimum-degree assumption of §1 are the two marker ends. Use the same \(A=V(C)\), \(m=|A|=\Theta(M)\).

Suppose there are \(\Omega(M)\) disjoint accesses to different sites with degrees at least \(D\to\infty\). Choose \(t\to\infty\) sufficiently slowly that \(t3^t=o(D)\), for example \(t=\lfloor\frac12\log_3 D\rfloor\) for large D. The loss in (1) is \(o(M)\). All the retained paths therefore supply the hypotheses of [long logical excursions](occupied_logical_access.md#1-statement), including when the original accesses were trivial. Note that every new path goes straight off the rim, regardless of the number of old high sites lying on it.

Consequently on every proposed growing sequence, after passing to a subsequence, there is a set Y of \(o(M)\) actual sites, with \(\Omega(M)\) distinct rim sites sending arms to Y. All receivers have uniformly diverging multiplicities. They are either all on C or all off C. More precisely one of the following holds.

1. Y is on C and the records give **adjustable private arms** of uniformly diverging price, with the exact physical support and option conditions of [the occupied-site result](occupied_logical_access.md#1-statement). They use proper C-ears.
2. All the arms have bounded entire true maximum and are actual logical paths with private supports off Y, as in the bounded-price alternative of that result. Their open interiors miss C and Y.

Indeed that earlier result gives just these alternatives or the distinct high targets just treated, which force the first. Equivalently one can begin with the ordinary linkage alternative of mixed rim access at **arbitrary access lengths**, since §1 uses only the initial t steps of any long access. The repeated-label case is then exactly the earlier long or short argument. The result never traverses two terminal arms at an occupied label while also keeping its old two rim incidences.

In particular, any proof excluding just the first alternative also gives tightness of the number of vertices of diverging degree accessible by ordinary linkage. It does not by itself exclude the second alternative or resolve the behavior of finite minima. No degree bound or upper bound on the number of sites in a logical opening has been assumed.

The [finite controls](check_high_target_extensions.py) and [receipt](check_high_target_extensions.txt) test the greedy packing, degree bill and simultaneous depth payments on labelled graphs through six vertices with two trivial starts, and 216 nontrivial-access systems. These do not certify the linked activation proofs.
