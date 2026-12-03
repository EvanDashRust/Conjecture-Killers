# Two circuits joined by a path in a voltage cover

Let A and B be disjoint simple base circuits with chosen origins a,b, joined by a simple path P meeting them only at its endpoints. Write c_A,c_B,d for their edge lengths and L=c_A+c_B+2d. Trivialize the coordinates along P. Measure the two circuit voltages in these coordinates, and suppose they are commuting nonidentity elements t,u. Their subgroup is abelian, so in a regular cover it acts freely on each of its orbits. Use additive coordinates in such an orbit.

If u=t or u=−t, traverse A from coordinate 0 to t, follow P at t, traverse B in the orientation taking t to 0, and return along P at 0. The two P copies, including their endpoints, are disjoint because t≠0. The circuit interiors have disjoint base vertices. The resulting simple cycle has length L.

Otherwise, forward traversal of A_g or B_g starts at sheet g and ends at g+t or g+u respectively. The ordered walk is

    A₀, Pₜ, Bₜ, reverse Pₜ₊ᵤ, reverse Aᵤ, Pᵤ, reverse B₀, reverse P₀.

At each joining-path vertex, the four sheet coordinates, before its local coordinate offset, are 0,t,u,t+u. Their pairwise distinctness uses precisely t≠0, u≠0, u≠t and u≠−t. This includes both a,b with each vertex visit counted once cyclically. At each interior vertex of A its two visits differ by u, and at each interior vertex of B they differ by t. These sets of base vertices are disjoint from each other and from P. Thus there are no further repeated vertices and the length is 2L. The argument allows a joining path of one edge, and elements of order two.

The standalone Lean file VoltageBarbell.lean works against the pinned Mathlib checkout. The public lemmas cycle_of_equal_voltages and cycle_of_opposite_voltages give length L. The lemma cycle_of_distinct_voltages gives length 2L. The theorem commutator_in_voltage_cover takes the standard voltage adjacency equation, an injective base placement for all vertices of the barbell, and the three positive paths on one sheet with their endpoint transports. It translates just those three paths to arbitrary sheets and returns an actual Mathlib SimpleGraph.Walk with IsCycle. Its parameters a,b,p count interior vertices on the three paths, so the edge lengths are a+1,b+1,p+1 respectively, and p=0 is allowed.

Verified against Lean 4.33.1 and Mathlib commit 0df444a360eaa60ab8c11dca51a86af692955474. The axiom reports for commutator_cycle and commutator_in_voltage_cover each contain only propext, Classical.choice, Quot.sound.
