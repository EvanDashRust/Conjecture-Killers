# Socket spacing in a shortest-first packing and sharp tests for its use

Choose physical simple cycles successively, always choosing a shortest available cycle before deleting its sites and continuing. Take two chosen cycles of orders h,k, with the h-cycle chosen first (so h≤k). Suppose m≥2 pairwise vertex-disjoint physical connector paths join them and have interiors outside all the chosen cycles. Each pair of connectors i,j, together with the shorter arc on each of the two rims, makes one physical simple cycle. It was available when the h-cycle was chosen. Thus, writing d_C and d_D for the shorter arc distances and l_i for connector lengths,

    l_i+l_j+d_C(i,j)+d_D(i,j) ≥ h.

Indeed no earlier deleted vertex occurs in that physical union. The two rims give distinct endpoints and separate path interiors. Enumerate the m ports in circular order on the k-cycle. Since d_C≤floor(h/2), the corresponding clockwise gap to the next port on the k-cycle is at least ceil(h/2)−l_i−l_(i+1). Sum cyclically to obtain

    m ceil(h/2) ≤ k+2 Σ l_i.

For l_i≤L and ceil(h/2)>2L this yields m≤k/(ceil(h/2)−2L). It bounds repeated short destinations between comparable long blocks. It does not prescribe a compatible turn at a third block.

## Full socket density without shortest-first provenance

Consider two unit n-cycles with their columns aligned, with a mutually private connector at every column joining the two rim sites there. A connector may be a path, or a pair of internally disjoint paths meeting only at the two indicated sites. The following physical cycle classification holds. A cycle wholly inside one connector is its two paths together. Any other cycle uses at most one complete connector path at each column. Across consecutive columns it uses 0, 1 or 2 of the two longitudinal edges. This number has constant parity, by the even degree sum on the two sites and any interior connector vertices in a column. In odd parity exactly one edge is used at every gap. The number of switches of rails is even, and the cycle length is n plus the total chosen price of its switches. In even parity, the doubled gaps form one nonempty proper interval by connectedness. If all gaps were doubled the two rims would be separate cycles. The end columns switch and no other column does; the exact length is 2d plus the two end prices for some d consecutive gaps. This counts either arc around the circle.

For n any multiple of six, use one path of length three at each even column and nine at each odd column. Every winding cycle is a multiple of three. Every interval cycle is 2 modulo four: at same-parity ends the two prices sum to 2 modulo four and d is even, whereas at opposite-parity ends their sum is zero modulo four and d is odd. These graphs are dyadic-free at every order, despite full socket density, an aligned order, maximum price nine, and mean price six. The internal connector vertices are bivalent. For growing n the two displayed rims do not form a shortest-first packing.

Even **two true passage lengths differing by two at every connector** need not suffice. Put m=127, let T be the seven residues 1,2,4,8,16,32,64 of powers of two, and put

    A = {0,11,33,65},
    B = (Z/127) minus (A+T−{0,2,4}).

As checked by the companion program, A+B fills the residue group. At each column i choose x_i in A, y_i in B with x_i+y_i=4i. Use the unique odd integer l_i in {513,515,...,765} congruent to 2i−x_i modulo 127. Replace the connector with two internally disjoint physical paths of lengths l_i and l_i+2. Take n any odd multiple of 127. The cycle internal to a connector has length 2l_i+2 strictly between 1024 and 2048. The winding cycles are odd. For the remaining interval cycles, price 2d+l_i+l_j+e with e in {0,2,4} is congruent to y_j−x_i+e, which avoids T. This includes wraparound, since 127 divides n. Again no dyadic exists anywhere in this physical subgraph. The endpoints have degree four and the connector interiors degree two. These controls permit neither a counterexample to Erdős #64 nor a contradiction to an argument requiring shortest-first packing or full degrees inside the connectors. The finite part of the argument is reproducible with `python dense_port_controls.py`; the preserved result is in `dense_port_controls.txt`. The cycle classification is written; no Lean verification is claimed.

## Uniform connector cost distinguishes two-rung and general cycles

For n=15^h with h≥1, join port i of the first unit n-cycle to port 4i modulo n of the second by a private path of length 15. Any two-rung physical cycle has length congruent to 30+(a+4b)(j−i) modulo n for some a,b in {−1,1}. It is divisible by three for opposite signs and five for equal signs. Nevertheless a four-rung simple cycle has length exactly 64. With c=4⁻¹ modulo n its top unit edges are 0–1 and c–(c+1); its bottom unit edges are 4–5 and 1–0; the four indicated connector paths close these into one cycle. The labels are distinct on each rim. Uniformly subdividing the rungs can therefore defeat every two-rung test even at full density, but this example certifies a larger dyadic. For n>64 the rims necessarily fail shortest-first provenance.
