# Pass 377 addendum — triangular rank budget along nested actual bodies

A follow-up review sharpens [Pass 376, Section 5](Pass-376.md): on one nested lineage, the independent outer-return witnesses can be counted even when they are not entirely inside their chamber. This removes the high-excess requirement for adding ranks down that lineage.

Choose a genuine chain of nested ordinary bodies B_0, B_1, ..., with B_{i+1} inside one actual continuing slot f_i of B_i. At an appropriate cubic endpoint of f_i form its actual chamber K_i and true independent outside interval I_i=[a_i,b_i]=[a_i,2a_i+c_i], with c_i>=0 and width W_i>=2U_i, U_i>=max(1,k_i). The edge set of K_i is disjoint from the entire continuing slot and hence from B_{i+1}. Both the chamber and every outside realization are within B_i.

Record the near witnesses of Pass 376, Section 3, with the formal marker for exterior terminal paths. Let V_i be their binary span. The result there gives

    r_i=dim V_i >= min(R_chain,i+1, floor((U_i-k_i)/2)+1).

A basis may be selected from the actual generating witness vectors, not from arbitrary formal linear combinations. Choose a true physical representative near-cycle in B_i for each basis vector. These chosen vectors have independent restrictions to E(K_i): the formal marker bit of any even edge vector in the augmented space is the parity of its ordinary K_i incidences at one terminal. Thus erasing the marker coordinate is injective on the augmented cycle space. The actual outside path meets K_i only at its terminals and has no edge in K_i, so the restriction of the physical representative is the recorded vector with marker erased.

Now in a proposed nonzero binary relation among physical representatives from several levels, select the earliest level with a nonzero coefficient. All later representatives have support in B_{i+1} and hence vanish on E(K_i); earlier representatives have zero coefficient by choice. Restricting to E(K_i) contradicts the independence at this level. Consequently

    rank of actual outer-body near-cycles at offsets <= 2 max_i U_i
                         >= sum_i r_i.

This does not require c_i>=4U_i-5, which was only needed to force witnesses entirely inside each chamber in Pass 376. It uses triangular restriction, not pairwise disjointness of entire cycles. It does not license summing arbitrary overlapping chambers across different branches. For example each continuing level with k_i<=3 and W_i>=6 pays at least one genuine independent rank at offsets <=6, even when c_i=0 and some representatives use the continuing slot. The earlier active-slot gap eliminates the chain-rank cap in the situations specified in Pass 376, allowing the larger width-based contribution there.

There is also a canonical representative for exterior witnesses: suppose a terminal path of price p gives a real D+j cycle at some offered outside price a' in [a_i,b_i]. The entire independent interval [a_i+p,b_i+p] avoids D, so a_i+p>D and a_i+p<=D+j. Replacing the exterior by a fixed actual shortest offered path of price a_i therefore gives D+j' with 1<=j'<=j, at the same dyadic D. One fixed outside path can be used for all exterior basis witnesses at that level without changing their chamber vectors. No unoffered path is invoked.

This supplies a rank budget on weak-excess as well as strong-excess ancestor steps. It is a height obstruction conditional on bounding the physical near-cycle rank, not an unconditional height cap or an exact dyadic closure.
