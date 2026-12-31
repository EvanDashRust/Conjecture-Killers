# A robust edge or a usable true passage at a least exposed set

31 December 2026 UTC. This is the interior supply needed for [three-port routing](three_port_buffer.md). The proof uses the [finite common-apex comparison](bounded_joint_through.md) at the actual one-defect order. All vertices and lengths in this note are physical. No hypothesis on maximum degree or on the degree mass of the removed labels is needed.

## 1. Setup

Let G be a finite simple dyadic-free graph of order at most N. Fix optional marked sites in G. For each nonempty S count in \(b(S)\) all marked vertices in S, all sites of degree below three in G there, and all sites in S with a G neighbor outside S, counting each site just once. Suppose \(H=G[V]\) has order n and
\[
           b(V)\le n f(n),\qquad
           b(S)> |S| f(|S|)\quad (\varnothing\ne S\subsetneq V).
                                                               \tag{1}
\]
Here f is fixed, positive, nonincreasing, at most \(1/4\), with \(s f(s)\to\infty\). Let t be a parameter with
\[
 (\log n)^4\le t,\qquad t^{300}\le n,\quad f(t^{120})\ge1/t,\quad
                 f(n)=o(f(t^{120})).                           \tag{2}
\]
The statement is for all sufficiently large n along such a range. One may always replace noninteger size bounds by the corresponding comparisons on integers.

For **any** nonempty set \(K\subset V\) of at most \(t^{83}\) vertices, assume \(J=H-K\) has vertex expansion at least \(1/(2t)\). Call a vertex of J robust if after deleting at most two other sites in J it still lies in the component containing more than half of J. Such a component exists after every such deletion by [expansion](expander_entrances.md#2-two-elementary-expansion-facts).

At least one of the following occurs.

* Two robust sites are joined by a true edge of J.
* There is a connected set U of at most \(4t\) sites, with exactly two outside neighbors x,y in J, **both robust**, such that the set of lengths of simple x,y paths with nonempty interior entirely in U has difference gcd one or two.

In the second alternative ignore any edge xy. The first alternative has the independent signed route of three-port routing. The second can use elementary addition on the complete menus at fixed contacts.

## 2. Separate all small sides at once

Call a connected nonempty set in J of order at most half with at most two distinct outside neighbors a small side. Each has at most \(4t\) sites by expansion. The maximal small sides are pairwise disjoint by [the neighbor-boundary argument](minimum_star_piece.md#3-counting-the-lost-sites-once). Indeed if two incomparable ones meet, each difference contains a neighbor of the intersection. Submodularity gives at most two outside neighbors of the union, which is connected and below half the order.

Moreover no edge joins two different maximal small sides. Such an edge would save at least one boundary site from each in taking their union, again giving a small side. All sites outside the maximal sides are exactly the robust sites. A nonrobust site belongs to a small component after a qualifying deletion. Conversely removal of a side's neighbors leaves that side off the giant. Every maximal side thus has one or two outside neighbors, all robust.

Denote by E the \(b(V)\) sites in (1), and take the first forbidden set T from [bounded-joint folding §2](bounded_joint_through.md#2-work-in-one-minimal-set) for the actual labels K. Thus \(|T|=O(t^{85})\). Discard for counting the interiors of all maximal sides meeting \(E\cup T\). Here and below an interior means just the side, without its one or two neighbors. There are at most \(n f(n)+O(t^{85})\) such sides. We must estimate their total volume separately.

Group these discarded sides in arbitrary order until their summed size first reaches \(t^{100}\), then cut and repeat with a possible smaller last group. The number of groups is at most \(1+n/t^{100}\). In each group take the union of the sides, all their outside J neighbors and **all of K, just once**. The resulting set has size at most \(t^{120}<n\) for large t. Every vertex of a side unexposed in V stays unexposed in this union. It retains every G neighbor, since \(H=G[V]\) and all the K incidences are retained. Thus, writing W for the union of the discarded interiors, (1) gives
\[
 |W| f(t^{120})
   \le |E|+2(|E|+|T|)+(1+n/t^{100})|K| .
\]
The E charge on the interiors is disjoint across groups. We pay the exterior anchors again at each use. Consequently \(|W|=o(n)\) by (2). No small-degree assumption on the anchors or on K was used.

On the remaining sides with a neighbor in T apply [the second fold](bounded_joint_through.md#4-a-pole-on-the-first-forbidden-set). Discard also the exceptional members there. Their total order is \(O(t^{88}\log(2t))=o(n)\). Every other such side has bounded size by that proof. This second step is necessary since a path between two high labels could otherwise pass through a joint at which the first fold had a collision.

## 3. The alternatives cannot both fail

Suppose neither holds. Enlarge a set Z, initially \(K\cup E\cup T\) inside V, by the discarded interiors. It still has order \(o(n)\). Every remaining maximal side has bounded size. For the sides whose poles are off T, this is [the one-neighbor estimate](bounded_joint_through.md#2-work-in-one-minimal-set) or [the two-neighbor alternative](bounded_joint_through.md#3-a-component-with-two-exterior-sites), since a usable menu has been denied at all robust pairs. For the others we already paid for the exceptions.

Every simple path of \(H-Z\) now has length bounded in terms of f. List its successive robust sites. Each consecutive pair must be linked by an entire passage through a remaining maximal two-neighbor side, since a bare adjacency was denied and different sides have no edges between them. Both poles miss T. Such a side cannot recur on this list of transitions, because it has only those two poles. Thus the list is a simple path in slots with private interiors, exactly the list bounded by [joint passage §3](bounded_joint_through.md#3-a-component-with-two-exterior-sites). The actual price menu in that argument was taken **before** deleting any poles, so no loss of valid choices affects the implication. The initial and final portions use at most one further bounded side each. A path visiting no robust site stays in a single bounded side. This proves the length claim, say with bound L.

For clarity, here is the physical counting step from [Vivian 593 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/10da23d0/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-593.md). All sites outside Z in H are full. Take a depth-first spanning tree in each component of \(H-Z\), rooting arbitrarily. It has depth at most L. Each subtree has exterior neighbors only in Z and its ancestor stack. It supplies a power path between different exterior neighbors through the subtree, of length at most \(L+2\). Identify the exterior labels. A duplicate supplies price two, and otherwise prune a possible single leaf label and use the one-defect comparison. A forced cycle must open between different labels. A comparison of equal order at a single exterior label, if needed, can cost one exceptional top tree. There is no case of zero exterior labels since K is nonempty and a proper isolated full component would violate N.

At fixed depth all the paths are private away from labels. Projection at each fixed power gives at most twice the total number of sites of Z and smaller depths. Thus for fixed L, summing this recurrence gives \(n=O_L(1+|Z|)\), impossible. This proves the alternatives.

This is a written result using the limiting and comparison arguments cited in the [bounded passage theorem](bounded_joint_through.md). The [finite controls](check_pocket_torso.py) and [receipt](check_pocket_torso.txt) test the maximal-side decomposition, robustness, the grouping charge and the path projection on small graphs. They do not establish an effective constant in the large-order argument.
