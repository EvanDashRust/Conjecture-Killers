# Pass 964 — Leviathan: private arms supply true ordinary donors and admit local interval substitutions

The separated private arms of Pass963 are actual two-contact regions, not just paths to a hub. When there are several such arms at one old contact, all their ordinary sites are full and both inward terminal degrees are at most two. The arms themselves therefore supply genuine copyable ordinary poles (under a small minimum-price guard). We can apply the cheap-pole replacement test to each actual arm **without** changing the exterior bank or assuming it is a member of the original series class.

## 1. Extract a true ordinary donor from a private arm

Let U be a full-star ordinary component with precisely two real external contacts x,v as in Pass963, of strict order below the true numerical minimum. Assume it does not contain the original defect and each contact has one or two incidences into U. The attachment vertices x and v are not retained as full ordinary sites in the test. Let d_U,P_U be its true proper minimum and maximum. Assume d_U>=3; this is automatic for a large private-leaf arm with h_x-H0/2>2.

In the actual graph consisting of U with its two contact incidences, prune each contact having degree one. Promote its actual ordinary neighbor as the new port instead. Let t be the number pruned (0,1,2). The two promoted neighbors, if both used, are distinct, since a common ordinary neighbor of two leaf contacts would give a proper path of length two. They are also distinct from any retained old contact, since there are no contact-contact edges in the test. The promoted port degree is at least two because all U sites had their full original degree at least three. Any other port retained already had degree two. If either promoted port has degree >=3, this pruned actual graph has all sites of degree at least three except at most one bivalent. Its order is strictly below N and it is dyadic-free, contradiction. Thus both new ports really are bivalent, and all other ordinary sites retain full degree. The graph is connected after pruning true leaves. In the multiple-arm case Pass963 excludes the original defect from each such U.

This is a genuine finite ordinary pole P with distinct actual ports, size

    s=|U|+2-t,

and raw through menu exactly the old proper menu of U translated by -t, because the pruned pendant edge at each removed terminal was compulsory. Its charged price menu, with the unit joining-edge convention of the original ring campaign, is

    X=1+L(P) = {q+1-t : q is an actual proper price of U}.

No synthetic menu is being declared a copyable pole. This construction alone does not import any specific uniform signed-margin claim for arbitrary private arms; their actual prices may be highly fragmented. Since the original H is 2-connected, every ordinary U site is on a proper path between its true contacts (otherwise a piece that attaches at one actual joint would contradict 2-connectivity with the real exterior bypass). Thus it has the usual through completion. A private arm with the original defect inside, with d_U=2, or with a contact of larger inward degree, is outside this donor extraction guard.

## 2. Exact local substitution for an ordinary two-contact branch

Choose any actual finite simple dyadic-free ordinary pole P of size s and two distinct bivalent ports, all other vertices full. It may be one of the above arms pruned in the stated way, or an actual ordinary bank piece as in Pass817. Let a_*=min X,b_*=max X denote its real charged extrema. Inside a full actual branch V with only two contacts z,w in the original H, remove its entire ordinary body. Insert r>=1 fresh disjoint physical copies of P in a chain with real joins and one real joining edge at each of z,w. The new z,w menu is exactly

    1 + r X                 (r-fold actual sumset).

In particular its minimum is 1+r*a_* and its maximum is 1+r*b_*. All new ordinary vertices have degree >=3, and each of z,w gains one distinct actual incidence. Require both contacts to retain degree >=2 in H-V (the private arms of Pass963 satisfy this, with x already full when several arms occur). Other original degrees are unchanged. The one-defect allowance is preserved, including when the original defect was removed. Strict reduction holds whenever r*s<|V|. Every cycle wholly inside the chain belongs to a copied pole and is dyadic-free. A simple cycle crossing this chain traverses its complete actual z,w passage (each joining edge is compulsory). Its remaining route in H avoids V. Therefore **if the entire copied menu lies inside the actual original proper menu of V**, every new crossing cycle lifts to an old simple cycle of precisely the same length. This yields a strictly smaller admissible dyadic-free graph, contradicting the original minimum.

This local surgery needs no new exterior bank, no artificial degree repair at a shared hub and no assumption that V lies in the original global series class. Unlike the bank-cluster test of Pass817 it requires containment in the actual proper menu (not just in an interval obtained by adding the exterior bank): internal receiver cycles can also visit V. One real full integer interval [L,U] contained in that proper menu suffices. Choose

    r = max(1,ceil((L-1)/a_*)).

Then the comparison is ruled out, so the two inequalities

    r*b_*+1 <= U,     r*s < |V|

cannot both hold in the true minimum. Whenever the order guard holds, every such actual interval must obey

    U < 1+b_* max(1,ceil((L-1)/a_*)).

This is an actual local replacement-resistance test for a private arm's internal through spectrum, independent of the original ordinary bank and of the prices in the other arms sharing x. For genuinely large-priced arms with |V|/L unbounded, a fixed donor whose charged ratio lies below U/L cannot be resisted in this way. We do not infer that every large arbitrary arm has this order-to-price property without its own structural proof, or that a fragmented menu contains [L,U].

More generally use any finite chain of independently real ordinary donors, not necessarily identical, with total physical order less than |V| and actual shifted sumset contained in V's menu. The same proof applies. For several disjoint private arms with distinct core joints, make compatible such substitutions at the common old x: replacing each arm by one new incidence leaves x with at least its two old hull neighbors and at least one actual attached arm, and each private v_i keeps its two old core neighbors plus one new incidence. For actual simultaneous substitutions every crossing cycle lifts by independent original choices in the disjoint deleted arms. Even a cycle visiting two substituted arms at x causes no interaction beyond the actual common endpoint. Thus no need to assume independently attainable paths inside one shared ordinary owner coexist.

## 3. The physical donor frontier is itself internal to the high owner

For the long private leaf family of Pass963 with H0/h_x small and bounded or unbounded Hx, every full private arm under the degree guard and d_i>=3 supplies a genuine copyable donor. Its price extrema after charging are precisely d_i+1-t_i and P_i+1-t_i, where t_i is a real topology-dependent integer in {0,1,2}; its size is |U_i|+2-t_i. The family cannot therefore evade all cheap replacements by claiming that the only possible donors were the original bounded bank pieces. Every actual broad **complete** interval in every arm has to resist the above local substitution by **each** such donor, including its siblings. This supplies a new local necessary normalized-price/cost frontier. It is especially relevant in the large private-leaf branch, where a common old vertex has many distinct true full-star arms of large minimum and their actual price/cost profiles might differ radically.

There is no conclusion that the donor with the least charged ratio also has inexpensive normalized order, no assertion that arbitrarily narrow donors exist, and no replacement when actual sumset containment has not been proved. The same warning applies if a large range of exterior adjustment costs only makes a bank interval wide, while the private arm itself has a fragmented menu. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass964.js) independently test actual degree-one-port pruning price translations, literal multi-copy chain passages, external simple cycles and the integer interval-containment arithmetic. [Receipt](check_pass964.txt). The artificial donor fixtures only certify these transformations, not their full-star admissibility or the existence of the true minimum.
