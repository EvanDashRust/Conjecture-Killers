# Pass 366 — Price-independent hub projection and low-chain order bound

28 December 2026 UTC. **Written structural bound at every opened atom of a first failed singleton; no unrestricted ceiling yet.** Pass 365 counted private power connectors at finitely many bounded prices. Here we remove the price cap for an important class: any bank of arbitrarily long physical connectors whose attainable lengths include a near-doubling interval. A residue-class extremal argument gives a quasi-linear bound in the number of hub labels. Applying it to low-degree chains in the irreducible logical atoms controls their order by the number of high sites and the low-region cycle rank, with no bound on the physical expansion prices.

## 1. The interval deficit and private projection

Let A be a set of h actual anchors. Each record is a family of simple physical paths between two distinct anchors, with an available integer interval

    [l, 2l-2],   l >= 3.                                     (1)

For distinct records the entire available supports must be disjoint outside their anchor endpoints, and no anchor may occur internally. Thus a simple circuit in the projected multigraph (including a pair of parallel records with distinct interiors) lifts to a simple physical cycle with independently chosen lengths. The distinct-interiors requirement for parallel records excludes using the same physical edge twice. This is not a contraction with merely formal prices. A closed record with two equal endpoint labels, if it is itself a genuine simple closed path, is already impossible by (1): every such interval contains a power of two at least four.

Given a projected circuit of b records, add the lower endpoints to get L and retain the guaranteed independent upper endpoint 2L-2b. If the lifted circuit is dyadic-free and D is the largest power of two at most L, then

    D < L <= D+b-1.                                         (2)

Indeed L itself cannot be a power, and the upper endpoint must be <2D. This is a necessary restriction even when the full physical menus are larger. For b=2 it reads L=D+1, hence L is odd since L>=6. Two parallel records therefore cannot have the same lower-price parity. In particular there are at most two per unordered label pair.

## 2. Residue classes give a bound independent of all physical prices

Fix a power of two q>=4. Partition the records by l modulo q. Each class is a simple graph, since same-residue parallels would have the same parity. No class can contain a simple q-cycle. If it did, the sum of its lower prices would be a multiple of q. Since L>=3q, the preceding power D>=q is also divisible by q; either L=D, which is already forbidden, or L>=D+q, contrary to (2).

Apply the classical [Bondy–Simonovits even-cycle theorem](https://doi.org/10.1016/0095-8956(74)90052-5), Theorem 1, with k=q/2. It bounds the edge count of a simple graph on h vertices with no cycle of length 2k by 100 k h^(1+1/k) (the loose constant suffices here). The theorem's original article is [available here](https://renyi.hu/~miki/BondySimEven.pdf). Summing the q independent residue classes proves the finite bound

    B_q(h) = 50 q^2 h^(1+2/q).                              (3)

The argument works on arbitrary physical prices, including exponential prices, without a maximum support size. Take q to be the smallest power of two at least max(4,2 ln h). Then h^(2/q)<=e, and q<max(8,4 ln h) unless at the exact smallest scale (where the displayed weak upper bound still suffices). Thus the record bank has size O(h log^2(2h)) with an explicit constant. A fixed q can be better for small h; use the minimum of (3) over dyadic q>=4, the elementary bound h(h-1) from the parallel restriction, and the following elementary C4 estimate.

A slightly tighter elementary bound for q=4 uses just the two parity classes of the lower prices. In either parity class, any two-edge paths with the same endpoints have even lower sum, equal to 0 or 2 modulo four. If two such paths have the same residue, their distinct middle anchors give a simple projected four-cycle of lower sum divisible by four. This contradicts (2). Consequently every unordered pair of vertices has at most two common neighbors in each parity class. If a class has e edges, then

    sum_v choose(deg(v),2) <= 2 choose(h,2)
    implies e <= (h/4)(1+sqrt(8h-7)),

by Cauchy's inequality. Summing both classes gives the elementary total

    B_4'(h) = (h/2)(1+sqrt(8h-7)).                          (4)

For h<=1 the bank is empty. No claim that the unrestricted union is C4-free is made; applying the extremal theorem without residue classes would be invalid.

## 3. Four-slot contact connectors with unbounded prices

Use the actual logical skeleton and private weak slots of [Pass 364](Pass-364.md). Every truly nonbare slot supplies [l,2l+1]; a bare slot supplies exactly 1. On a route of r logical slots, of which w are nonbare, the sum interval has excess (upper minus twice lower) at least 2w-r. It satisfies (1) whenever 2w-r>=-2 and its lower price is at least three. This applies to **arbitrarily long, sufficiently nonbare paths**, not just paths of bounded logical length.

In particular consider any family of disjoint triples of low anchors x-y-z with high anchor neighbors a of x and b of z. Use the four actual logical slots a-x-y-z-b. If at least one slot is nonbare, its summed interval satisfies (1), and the route count is bounded by Sections 1–2. If all slots are bare, the price is exactly four. A loop a=b already gives a physical square, and two parallel records give an eight-cycle. The all-bare projection is a simple dyadic-free graph on the h high labels: a projected dyadic circuit lifts with multiplier four. Under the strict one-defect comparison below N, this graph is 2-degenerate and has at most 2h-3 edges for h>=2. In the same-label nonbare case the simple physical circuit is impossible by (1). Consequently the total number of such private triples is at most

    K(h) = (2h-3) + min(h(h-1), B_4'(h), inf_q B_q(h)), h>=2,
    K(0)=K(1)=0.                                            (5)

Integers allow rounding these bounds down. This improves the maximum-price-dependent grouping in Pass 365, Section 5. For h=o(m/log^2(2m)), a linear-in-m bank of these private four-slot contact triples is impossible regardless of price. For h=O(m^(1-delta)) with any fixed delta>0, the same conclusion follows from a suitable fixed q. Both statements also hold for (1) records of other logical lengths without the all-bare addition.

## 4. A low-chain order bound at every opened irreducible atom

Let G be the logical graph of any opened atom under Pass 364, marker omitted. Let H be its ordinary high anchors (degree>=4), h=|H|, and L=G-H with cycle rank r=|E(L)|-|V(L)|+c(L). Keep the two marker ends separate. Every nonmarker low anchor is cubic in G and has at most two high neighbors. Partition those low anchors into

* J: two high neighbors, degree one in L;
* S: one high neighbor, degree two in L;
* B: no high neighbors, degree three in L.

Here J,S,B also denote their cardinalities. By the shared-contact estimate in Pass 364, J<=3h-4 when h>=2, else J=0. The total degree deficit of the two marker ends in L, measured from degree two, is at most four. Summing deg_L-2 gives

    B-J-sum_marker(2-deg_L) = 2r-2c(L),
    B <= J+2r+4.                                           (6)

Define T to be the sites in S with both low neighbors also in S. The induced graph on S has maximum degree two. Greedily packing path triples centered at T selects at least |T|/5 triples: choosing a triple only conflicts with centers at distance at most two, including itself, at most five. This remains true for short cycles. The chosen triples together with their high endpoint contacts give the actual private four-slot connector bank of Section 3, since the distinct low triples have disjoint logical vertices and all expanded slots are private. Therefore |T|<=5K(h).

A site in S outside T has a low neighbor outside S. Counting edges to degree-three and degree-one low sites and to the marker ends gives

    S <= 5K(h)+3B+J+4.

Adding every vertex of G and using (6) now yields the explicit order bound

    |V(G)| <= h+5K(h)+4B+2J+6
            <= h+5K(h)+6J+8r+22.                           (7)

In particular if h=O(1) and the cycle rank of the low subgraph is uniformly bounded, the entire logical atom has uniformly bounded order. More generally in a sequence with logical circumference m growing, if h=o(m/log^2(2m)) then the low-subgraph cycle rank must be Omega(m), since |V(G)|>=m and the other terms in (7) are o(m). The residual large-atom mechanism then cannot be merely long chains of singly high-attached cubic sites in an almost-forest. It has to carry macroscopic branching/cycle rank among the low sites. No bounded support or bounded maximum degree of G is assumed. The conclusion uses the full high set; it cannot be applied to a chosen sublinear set of repeated labels as if every remaining vertex were cubic.

## 5. Mixed two-slot tree projection: double-link overlap

We also refine the active-tree projection of Pass 364, Section 5. There the active edge has at least one nonbare slot, so excess >=0, and a two-nonbare active edge has excess >=2. Bare edges have price two and excess -2. For a projected simple circuit with b bare and j two-nonbare edges, dyadic-freeness forces b>=j+2. Hence the active edges form a forest, and every bare edge joins two distinct active tree components (otherwise a circuit with only one bare edge would be forbidden).

Two bare links between the same pair of active trees give a circuit by adding the unique tree paths, either of which may be empty. Its two bare links require j=0. Write its lower price as D+1 for a preceding dyadic D, by the excess -4 version of (2). The two bare links contribute four, so the sum of the returns' lower prices in the active trees is exactly D-3, an odd number. Root each active tree and parity-label each anchor by its weighted distance from the root. The XOR of its two endpoint labels gives the color of a bare link. Any two links between the same pair of components must have opposite colors, because their return-distance sum is odd. There are at most two.

Take two such double-link circuits involving distinct component pairs, sharing precisely one active tree component. Suppose their unique return paths in the common tree share at least one edge, of total lower weight t (their intersection is a connected tree path). These circuits' symmetric difference is a single simple projected circuit: the only shared vertices and edges occur along that common path, and joining the two complementary arcs gives the circuit. For the exact lower prices d+1 and e+1 with d<=e dyadic, its lower price is

    L=d+e+2-2t.

It has four bare links and no two-nonbare edge. Its even lower price must equal P+2 for some preceding dyadic P, by the excess -8 shell L<=P+3 and even parity. Also 3<=t<=d-3, since each active two-slot edge has lower cost at least three. If e>=2d, then e/2+8<=L<2e, so P=e, and

    t=d/2.                                                  (8)

If e=d, then L<2d so P<=d, giving

    t=d-P/2 >= d/2.                                        (9)

Thus unequal-scale intersecting double-link returns share exactly half the smaller dyadic price; equal-scale intersecting returns share at least half. In particular the short-side return of a double-link circuit (weight <D/2, which must exist since the two returns sum D-3) cannot share an edge in its tree with a return from any distinct double-link pair of the same or larger scale. This is a physical cycle consequence. It does not contract the active tree paths to fake unit edges. It gives another disjointness constraint in the merger hierarchy, while permitting zero-length returns and shared endpoints.

## 6. Controls, integration and remaining gap

The [standalone control](Pass366Control.js) replays 2,535,360 shell cases, 260,100 parallel-price pairs, 14,000 equal-residue cycle arrays, 11,922 double-link overlap cases, 6,000 low-chain packing samples (940,821 candidate centers), and 99,999 logarithmic scale choices. See the [receipt](Pass366Control.json). These check arithmetic and packing identities; the actual physical lifting and the standard even-cycle theorem are used as written mathematical arguments. No new Lean verification is asserted.

Mabel's head remains [a983821](https://github.com/EvanDashRust/Conjecture-Killers/commit/a983821cd7cd3dfec6b4f3a649e6804d7aa3a07d), Eastern 55ced8d, Clarence 83e9975 at the start of this pass. Her bounded-gap finite order formula still needs a uniform logical circumference cap across every opened atom. The new order inequality targets that exact input: control h and low-region rank, or show the macroscopic low-rank alternative cannot persist when high labels are sparse. The general high-degree family (particularly many exclusive high labels), a low region with large cycle rank, and the remaining gap/zero-switch cases are not eliminated. The mass bound is on a simultaneous private bank; overlapping arbitrary spokes cannot simply be counted.

**Unrestricted vertex ceiling open.**
