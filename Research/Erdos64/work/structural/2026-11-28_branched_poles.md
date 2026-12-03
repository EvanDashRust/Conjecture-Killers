# Branching a graph over selected vertices cannot first produce a two-pole

Throughout, a pole has minimum degree two, and its deficiencies count the vertices of degree exactly two. A dyadic length is one of 4,8,16,... . All graphs are finite and simple.

Let G be connected, dyadic-free, and have k≥3 deficiencies. Partition V(G) into two nonempty sets B,S. In F keep B fixed, give each vertex of S m≥2 copies, retain each B-edge once, attach a B-neighbor to all m copies, and use any perfect matching between the two fibers over an edge in S. Suppose F is dyadic-free and has k′≤2 deficiencies. Then there is a connected dyadic-free pole with at most two deficiencies on strictly fewer **than |G|** vertices.

Put P={p∈S : p has a neighbor in B}. Every p∈P has exactly one such neighbor: two would span a square with two copies of p. If p≠q lie in P and there is a simple length-d path in S between them, d+2 cannot be dyadic. For equal fixed neighbors this would give a (d+2)-cycle in G. For different neighbors append them to the path and traverse two of its distinct lifts in opposite directions. Their endpoints agree and their interiors are disjoint, giving a simple cycle of length 2(d+2) in F.

Attach a new vertex x to every member of P in G[S], obtaining T. Its cycles avoiding x occur in G, and any simple cycle using x corresponds to one of the paths above. Thus T is dyadic-free. It is connected, since every component of G[S] has a neighbor in B. Every s∈S has the same degree in T as in G. Write t for the number of original deficiencies in S and β for the number of original deficient vertices of B that touch S. Then k′=k+(m−1)t−β, and k′≥mt. In particular t≤1 and at least two original deficient vertices belong to B, so |T|=|S|+1<|G|.

If |P|≥3 then T has exactly t≤1 deficiencies. If |P|=2 it has t+1≤2. If |P|=1 then β≤1, so k≥3 and k′≤2 force k=3, β=1, t=0. Remove x from T: its neighbor has original degree at least three, every other vertex keeps its original degree, and G[S] is connected and has at most one deficiency. This exhausts the possibilities.

The bound t≤1 and at least two fixed deficient vertices also hold for m=2 and k′=3. Then the same argument for |P|≥2 yields a smaller one- or two-pole, explaining the sharp distinction between the three-deficiency examples and the conjecture. For m≥2 with k′≤3, every component of G[S] is cyclic: an isolated vertex would have original degree ≤1 and the two leaves of any nontrivial tree would both be original deficiencies. Also the open neighborhoods in S of members of P are pairwise disjoint, since d=2 is forbidden.

For m=2 a dyadic-free physical cover automatically implies that G is dyadic-free. A quotient cycle within S lifts to a cycle of the same or twice its length. A quotient cycle meeting B lifts at its fixed vertices, where the independent choices of path lifts can be joined. For m>2 dyadic-freeness of the base has been assumed.

The companion `2026-11-28_branched_covers.py` enumerates actual physical graph lifts, with arbitrary binary voltages modulo vertex switching. Among all six known dyadic-free three-poles of order at most 18, every one of the 15,967 choices of split set that could leave ≤3 deficiencies fails: 15,824 already force a square at one split vertex, and the remaining 143 force doubled boundary paths. No assumption on edge signs was needed.
