# Rejoining the two same-color paths at their compulsory scale

In an opposite-pair fusion test a possible wrong witness consists of two
vertex-disjoint real crossing paths, one between the X mate ends and one
between the Y mate ends. Write p,q for their physical lengths. Put b=0
or 2 for the used cap cost, and assume p+q+b=D is dyadic. Restoring
the actual mates closes two disjoint odd rims. They have p+q+2 vertices
in all. A link below is an exterior path between the two rails with
interior disjoint from both. The links used simultaneously must have
disjoint vertices and distinct feet.

Number the rails from one mate end, starting at zero. For two links with
lengths l,l' and feet (i,x),(j,y), put T=|i−j|+|x−y|. The ordinary
arcs and these links give a simple crossing cycle of length T+l+l'.
The complementary arcs give a simple two-mate cycle of length
D+2−b−T+l+l'. In particular T=l+l'+2−b is an exact test for
the original D, independent of the order of the feet. With unit
links and b=0, all T=2,4,6 give a physical dyadic (4,D,8 respectively).
Sockets in a single monotone run on these rails therefore advance by
at least eight in combined coordinate at every step in a hard shore.

The equal-rail case p=q a power of two allows a fully specified
arithmetic barrier. The ordinary rim matching modeled here can saturate
all sites; that makes a cubic graph of its own. In an actual proper
least-counterexample shore such an isolated component is impossible.
The test isolates whether **using just two links** follows from an
arbitrarily dense supply of genuine third incidences.

At p=q=1024 take f(i)=(379(i+1)−1) mod 1026 for 0≤i≤1024.
The omitted residue 1025 is fixed by the same formula, so f restricts
to a parity-preserving permutation. In an increasing pair the quantity
T is divisible by 19, as 379 is −1 modulo 19. In a decreasing pair
it is divisible by 27, since 379 is 1 modulo 27. Neither divisor can
divide 2p+4−2^k: 2p+4 is twice 1026. Neither divides 2^k−2 for
2≤k≤11, since the order of two is 18 for each divisor. Even lengths
above 2048 cannot be dyadic in this graph on 2050 vertices. Thus the
whole permutation defeats every two-link test at every scale.
The smaller exact CSP in anchored_rail_contacts.py rules out such a
full permutation for p=4,8,16,32.

**Physical four-link correction on this donor.** Use labels i+1 in
the cyclic group mod 1026, omitting zero. A top unit step adds 1
and a bottom unit step, pulled back through f, adds the inverse
of 379, which is 379 itself. The four distinct sites of the rectangle
z,z+1,z+1+379,z+379 alternate top and bottom unit steps, so give
an actual simple C8 using their four distinct matching links. Choose
z so these four residues avoid zero (at most four forbidden choices).
The bottom omitted label is zero also. Neither rim mate is used.
This applies to any affine unit slope other than ±1, with the same
omitted-zero convention. For a partial matching it suffices that the
four rectangle sites exist with the corresponding unit adjacencies.

**How many third incidences must change at the anchored power.**
In the subgraph consisting of the two rims and any matching of direct
links, let C be a simple cycle of length D using k links. Take the
symmetric difference with the union F of the two rims. Every degree
in the difference is zero or two because the union graph is subcubic.
The number of edges in the difference is

    |F|−|C|+2|C outside F| = 2−b+2k.

There must be a component in the difference (F is disconnected).
If the subgraph has girth g, necessarily 2k+2−b≥g. This counts the
spokes needed to recover the *same prescribed power*. It places no
such bound on powers at other scales. With b=2 this is the ordinary
alternating-cycle exchange between two spanning two-factors. With b=0
the target cycle omits exactly two vertices from the two rims.
