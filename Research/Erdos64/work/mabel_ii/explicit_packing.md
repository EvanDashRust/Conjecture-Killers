# Explicit packing fractions from the arrangement of the marks

1 January 2027 UTC. These are finite supplements to the [general linear packing theorem](transversal.md). The first supplies a per-edge probability in a cubic neighborhood, even for a matching not perfect on the rest of the graph. The second works on any host and sometimes achieves the full fractional optimum. No prices are needed until §4.

## 1. A local triple certificate

Let G be a finite simple 3-connected graph of order at least seven, F a matching, and \(f=uv\in F\). Assume that u,v and **every neighbor of either** have degree three in G and each is incident with F. Use a uniform binary even subset of the edges of G. Decompose each subset into edge-disjoint simple cycles in any way. Then
\[
        {\mathbb P}\{f\text{ belongs to a cycle with at least three marks}\}
                              \ \ge\ 1/16 .                       \tag{1}
\]
For a cubic graph with a perfect matching of at least four edges this applies everywhere. More generally for nonnegative weights on the eligible edges there is an integral packing with at least \(1/16\) of their weight. The unit-edge-capacity fractional optimum is at least **\(1/8\)** of this weight, since each actual edge occurs with probability one half, so the averaged packing can be doubled.

Write \(X=N(u)-\{v\},Y=N(v)-\{u\}\) and \(a'\) for the matching partner of any contact \(a\in X\cup Y\). We claim at least two ordered pairs \(x\in X,\ y\in Y\) with \(x\ne y,\ x'\ne y\) have a path from \(x'\) to \(y'\) outside \(u,v,x,y\). Then
\[
                              x',x,u,v,y,y'
\]
is a subpath of a genuine simple cycle. All five displayed edges of this path (including the three marks) occur in the random even subset with probability at least \(1/32\). Indeed projection of the binary cycle space to those five coordinates is uniform on a space of size at most 32 and the all-ones pattern is witnessed. Every decomposition must put those five edges in one simple circuit by degree three at each of the four internal sites. The events at different endpoint pairs are disjoint by degree three at u,v. This proves (1) from the claim.

### Checking the contact pairs

There is at least one component off \(\{u,v\}\cup X\cup Y\). Each sees at least three distinct contacts, by 3-connectivity. The two sets of two contacts cannot coincide since that would leave just two. With one common contact a there are at most five available incidences, so just one component, touching all three. The only remaining incidence at a goes to that component, and is its matching edge. If the two other contacts are matched to each other each can start through that edge and enter the component through the other. Otherwise both have their matching partners in the component. Using a on one side or the other gives the two pairs.

Now the four contacts are distinct. There are at most two exterior components. An internal pair below means a matching edge joining two contacts.

* With one exterior component W and no internal pair, all four choices work. With one internal pair, at least one of its ends touches W. If the pair is within a side, start at its opposite end and after using that pair continue to W, with either of the two other-side contacts. If it crosses, the two contacts not in this pair give one choice via W, and the internal pair gives another choice by starting it from the end opposite a W incidence. With two internal pairs all four contacts see W, since a further contact-to-contact edge would leave at most two exterior incidences. Use different pairs at the two sides. At least two choices work.
* With two components, at most one pair is internal. Without any, at least two contacts see **both** components. A chosen x,y pair with partners in the same component works. For different components use any contact seeing both other than x,y as a bridge. This fails to supply a path for at most one pair, the two common contacts when there are just two.
* With two components and one internal pair, all six available incidences go outside. The two unpaired contacts see both components, while the ends of the pair reach one component each, different ones. If the pair lies within one side, for each opposite contact choose the orientation through the pair to reach that contact's partner component. If it crosses, write the sides \(a,b\) and \(c,d\) with \(ac\in F\). For choice \(a,d\) go through c to its component, using b as a bridge to the other component if needed, then exit through \(d'd\). For choice \(b,c\) do the reverse using d as the possible bridge. Internal connections inside a component are by simple paths, possibly trivial.

This proves the claim. In the second case the common contacts can be used as intermediate vertices precisely because neither fixed endpoint needs them as its matching partner. Parallel incidences inside the argument are only names of distinct actual contacts with one component.

The probability bound for this particular sampler is sharp. Take the graph of the cube with its four vertical rungs marked. A qualifying cycle uses all four rungs by the cut parity. On each horizontal square its used edges form one of the two perfect matchings. The two choices must differ between the squares or the result is two disjoint cycles. Thus just two of the \(2^5\) even subsets pay any one rung. Both are single Hamilton cycles. The packing optimum on this example is full, so this is not a sharpness claim for the optimal packing.

## 2. Dispersed marks between connected regions

Use any disjoint connected vertex sets in a real graph. Pick a simple graph J on these sets with each edge represented by a **different designated edge** between the indicated sets. Delete the bridges of J and write \(F'\) for the surviving representatives. Other edges of the original graph, including other designations, can be ignored. Let \(w_e\ge0\) be arbitrary rewards.

Then simple cycles with at least three designated edges admit
\[
       \text{integral coverage}\ \ge\tfrac23\sum_{e\in F'}w_e,
          \qquad
       \text{fractional coverage}\ \ge\sum_{e\in F'} w_e         \tag{2}
\]
at unit edge capacities. The second is equality if there is no other positive reward. For a bipartite J the same assertions use at least four designated edges.

For integral coverage let T be the set of odd-degree vertices of J after bridge deletion. Every T-cut has odd size, hence at least three. Thus the constant vector \(1/3\) covers every T-cut. By the [Edmonds–Johnson T-join theorem, Theorem 2.16 in the linked account](https://d-nb.info/120876487X/34#page=21), there is a T-join of weight at most one third of the total. Use this separately on components if needed. The complementary edges give an even set with the desired reward.

To lift, keep one tree inside each region. At its physical vertices the selected incidences have an even number of odd sites. Take the unique parity correction in the tree, for instance by pairing odd sites and taking the symmetric difference of their joining paths. The result in the **actual** graph is even. Decompose that result into edge-disjoint simple cycles. No cycle stays in a tree, and any one projects to a nonempty closed trail in the simple J without repeated edges. Thus individually it uses at least three representatives, or four in the bipartite case. This is not an independent lift of a list of projected cycles that may compete for tree edges.

For the fractional conclusion choose a uniform even subset of J after bridge deletion. Each representative has probability one half. The tree correction is linear in the incidence parities, so each internal edge has inclusion probability zero or one half. Average the genuine decompositions and double. Every positive-reward representative is covered to load one, with no internal edge overloaded.

## 3. Exact family and limits

When removing the marks leaves connected components between which the marks form a simple bridgeless quotient, use these components as the regions. In the cubic case with triangular components and simple cubic quotient the first factor \(2/3\) is sharp. For example replace every site of the prism on \(2r\) sites by a triangle and take the joining edges as F. This is a simple 3-connected cubic graph, by the vertex expansion argument of [the capped ladder](obstructions.md#1-a-matching-of-rungs-can-have-zero-lp-value-in-an-opened-atom). Every designated edge is a matching edge. In any edge-disjoint packing the three-edge cuts at the individual triangles allow just two marks apiece, so at most \(2|F|/3\) distinct marks can be used. The quotient prism is simple and bridgeless for \(r\ge3\), giving equality. The same argument using a bipartite cubic quotient gives sharpness at four as well.

A large family of parallel marks can have just one represented pair, and marks internal to a chosen region do not contribute to (2). In particular the general theorem is needed for an arbitrary matching. The four-rung cube and the triangle-expanded prism test different statements.

## 4. Toll versions

Suppose a nonnegative edge toll y satisfies \(\sum_{e\in C} y_e\ge\sum_{f\in C\cap F}w_f\) on every tested simple cycle. Then the total toll in the graph of §1 is at least one eighth of the weight on eligible edges, by the doubled average. In §2 it is at least the entire represented reward, and need only be summed on the trees and representatives. One can give the designations zero toll. These statements apply also to the genuine outside-toll LP with no capacities at the designated edges. A marker, if present in the supporting graph for the packing, still has to be charged at the actual terminal bound as in [layers §3](layers.md#3-the-actual-lp).
