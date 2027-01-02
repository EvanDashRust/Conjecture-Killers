# Pass 993 — Leviathan: failed fresh-bank renewal leaves only one large ordinary block

In Passes 991–992 a close pair of extreme receivers either renews a real forbidden window, or every fixed-width interval of the smaller-maximum partner lies in a thin tail near its own maximum. This gives a stronger true physical concentration result than Pass 980's fixed fraction: under renewal failure there is exactly one unbounded ordinary block in that partner, and every other block and every joining bridge together have bounded total price. The bound depends only on the fixed bank width and its extraction constants, not on D, any terminal minimum, maximum degree or unknown N.

## 1. Keep the actual two-terminal chain and fixed threshold

Use a close pair i,j from 991, oriented P_i>=P_j, with real core connector of length c, and fixed renewal width W_0>=1. We consider the failure branch in which every width-W_0 interval of j fails to reopen a forbidden window in i. Thus every such interval has lower end strictly greater than

    Q = P_i-2d_i-c+W_0.

The extreme list and the failure inequality of 991 show, uniformly along these families,

    P_i-P_j=o(P_i),   d_i=o(P_i),   d_j=o(P_j),   c=o(P_i),
    Q=P_j-o(P_j),   P_j tends to infinity.                  (1)

The actual slot of j is a q-free ordinary two-contact body, with its ports of inward degree one or two and no other ordinary low site. Use its true block chain from one port to the other, including every real bridge and possible end lead. This chain contains all its ordinary sites: an attachment off the chain would have only one actual articulation contact, contradicting the original strict one-defect comparison by restoring that contact and pruning it if a leaf. Each nonbridge block has bivalent chain ends and every other vertex full, by the same strict comparison. If a chain contains only bridges, full internal degrees force it to be just one edge, already incompatible with (1).

Write d_t,p_t for the true extrema of its nonbridge blocks B_t and s_t=p_t-d_t. With j_0 fixed physical bridge edges,

    d_j=j_0+sum d_t,   P_j=j_0+sum p_t,
    S=P_j-d_j=sum s_t.                                     (2)

All these local menu choices combine independently, at the actual serial joints.

Choose a fixed integer K_0 so large that any such ordinary nonbridge block of order greater than K_0 has a full terminal interval of width W_0, using Mabel's [finite_private lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/183f2213e1f34dd7067d42e2abe523aa5914585d/Research/Erdos64/work/mabel_ii/expansion/finite_private.md) at k=W_0: mark just the two true block ends, take K_0>3C_{W_0}, and apply the lemma on the block as an actual subgraph of H. All other sites keep their full H stars. The returned bounded two-contact network can be installed in an actual terminal route visiting it, by the full two-fan through property of the block; the fixed independent unit choices give the required true interval. The constant is fixed before D grows; all the lemma's bounded marked-slot and strict numerical dependencies remain. Call these blocks rich. Other blocks have p_t<=K_0. We use the ordinary unit-pair theorem [full_third](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md) and the [finite local unit input](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/physical_tile_cut.md) as in Pass 980 for every ordinary nonbridge block. In particular every nonrich block supplies a consecutive pair at a price at most K_0, not necessarily near its own minimum but at a bounded physical price.

## 2. Exactly one rich block

For any rich B_t, independently use its width-W_0 interval and fix every other block at its actual minimum. The resulting full interval in j has upper end at most d_j+s_t. Its lower end is >Q by the renewal failure, hence

    d_j+s_t>Q+W_0,
    S-s_t < P_j-Q-W_0 = o(P_j).                            (3)

If two different rich blocks existed, their spreads add within S, while (3) requires each to exceed S-o(P_j). This would give S=o(P_j), contrary to S/P_j→1 by (1)–(2). Equivalently, putting L=P_j-Q-W_0, two rich blocks imply S<2L, an exact inequality. Thus there is at most one rich block once the original fixed constants and D are sufficiently large.

If there were W_0 or more nonrich blocks, choose W_0 of them, use an actual unit pair in each, and fix **every other** block at its minimum, including any rich one. The genuine independent sum contains a full interval of width W_0 whose upper end is at most d_j+W_0 K_0. At large D this is below Q by (1), contradiction. Therefore

    number of nonrich blocks <= W_0-1.                     (4)

If there were no rich block, (4) and the bridge budget would bound the entire slot maximum absolutely, impossible by (1). Hence there is exactly one rich block, denoted B_*.

## 3. Fixed total flank cost and exact transfer

There cannot be adjacent chain bridges at an internal site in this ordinary slot, since that site would have degree two and no hanging block. Consequently the number of actual unit bridges, including both possible leads, is at most the number of nonbridge blocks plus one, hence at most W_0+1. All portions outside B_* have **total maximum**

    M_0 <= (W_0-1)K_0 + W_0+1.                           (5)

This is a uniform finite constant, unlike the O(D) exterior estimate needed in Pass 980. In particular the ordinary slot consists of B_* plus bounded true flanks (possibly empty on one or both sides); no ancestor branch accumulates unbounded order here, since each remaining block has order at most K_0.

Fix all those flanks at their actual minima, of total cost f<=M_0. The child B_* has minimum d_*=d_j-f and maximum P_*=P_j-O(M_0). Thus its ratio remains extreme, its minimum grows on the same access scale, and it is a genuine strictly smaller ordinary block whenever any material was omitted. Each real width-W_0 interval [l,u] in B_* gives a true width-W_0 interval [l+f,u+f] in j. Hence

    l+f>Q,  and  P_*-l < P_*+f-Q <= P_j-Q.                 (6)

So the renewal failure and the thin top-tail restriction transfer exactly to the single ordinary block, with only the actual bounded fixed shift appended to the connector to i. In particular the original large price is not distributed over a growing chain of medium-fragmented receivers. If B_* already was the whole slot, this is just its normalization, not a new strict descent.

The next target is its actual rooted parallel/rigid decomposition. Independent terminal traversals of different large children on one real route obey an analogue of (3), but alternative branches of one rigid opening may be mutually exclusive; a general physical reset cannot be inferred from the chain proof. This theorem uses the fixed local interval and ordinary unit input with their explicit dependencies, not the disputed Pass804 uniform power exponent, and provides no ceiling on the remaining single block order or price.

BC-WEAK, BC-STRONG and Erdős #64 remain open. [Controls](check_pass993.js) and [receipt](check_pass993.txt) test the exact independent-chain arithmetic and nonvacuous unique-rich normal forms without asserting realizability or certifying the analytic inputs.
