# Pass 969 — Leviathan: every near-rigid core leaf spends a different private-arm joint

Pass 968 separated the complete-star owner at the real label x into a return core and private arms. We now apply Euclid's private-leaf geometry **again inside the retained core**, despite its damaged ordinary stars. Astra's finite site-deficit inequality then pays for every genuine private branch of every other label. The accounting is additive across these branches; it does not require the core to satisfy the original one-defect degree condition or any guarded uniform detour estimate.

## 1. Notation and true damage

Use the complete-star branch of Pass 967, at D=m-a>6 and 0<theta<=(D-6)/3. The actual other-label set is L=M-{x}. Denote B=max H_yz over pairs in L, so B<theta. Here H_yz=tau_yz+P_yz-m uses the original actual access tree with parameter m, not a new set of independently chosen transfers. Let K be the retained true return core of Pass 968, with k original private arms U_i rooted at x and their ordinary core joints v_i. K has all ordinary original incidences except ones into those U_i, and the proper pair menus on L are unchanged. Every ordinary site in K lies on a true through-core path and hence has degree at least two in K. The only possible low ordinary sites are the k joints and the original possible bivalent q, so the total ordinary truncated-degree deficit is at most k+1. When multiple arms occur, the actual v_i are distinct and all U_i are q-free by Pass 963. We shall not count lost incidences at a joint more than once.

If |L|=2, use Astra's finite [site_deficit §1(1)](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/site_deficit.md) directly on K and its two real terminals. Each terminal contributes at most one unit to deficit relative to degree two; the ordinary total is at most k+1. Its proper minimum d>=D, its maximum minus d is at most B. Thus

    3 k >= 2D - 2B - 7.                                     (1)

This is an effective linear core-joint lower bound even when the exterior guard of Pass 968 §2 has not been checked. In particular a sole arm is impossible at growing D in this branch.

## 2. Another private-leaf decomposition, now for every other label

Suppose |L|>=3. For each y in L put

    B0_y = max H_zw over distinct z,w in L-{y},
    Bmin_y = min H_yz over z in L-{y}.

Keep the old common tree, restricted to L, with y's pendant length h_y>=D/2. We have B0_y<=B<theta, so h_y>1+B0_y/2. Euclid's [PrivateLeaf §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/531b9ae83cc4fe1798d7e1cdff1a91554c46ce07/Research/Erdos64/work/euclid/PrivateLeaf.md#2-an-actual-arm-with-no-charge-for-arity) uses only geometry and topology for this decomposition, not the degree of the ordinary sites. Apply its proof in K, where the old actual pair menus are unchanged. A proper z,w path avoiding y maps to within B0_y/2 of its tree segment, so the other-label return core K_y in K has no neighbor of y. Every ordinary component A of K-K_y containing a neighbor of y has exactly one ordinary joint w_A in K_y, and no other real contacts in the K test except y,w_A. This follows from the same two-disjoint-approach block argument in Euclid's proof. The ordinary subgraph of K is connected. In particular every such component meets the core at one ordinary joint and all actual K-neighbors of y are in the listed components.

Write d_A and P_A for the true shortest and longest proper y,w_A prices. An actual fixed continuation in K-A to any other actual z in L extends **every** A price, just as in Pass 967. Thus, independently for each pair,

    d_A >= h_y - B0_y/2,     P_A-d_A <= Bmin_y.               (2)

No two continuations to different z are assumed compatible with one another.

## 3. Effective cost in original private-arm joints

Let f_A be the ordinary degree deficit of A in K, namely the sum of (3-deg_K v)_+ over its ordinary open sites. Retain A with its actual y,w_A incidences only. Every ordinary site retains its K-star, so its deficit remains exactly f_A. Both terminals have positive degree, contributing at most two further total deficit units to Astra's charge. This connected physical test has order strictly below N and is dyadic-free as a subgraph of H. Applying the precise finite site-deficit theorem gives

    P_A >= 2d_A+1-floor(3(f_A+2)/2).

Combine with (2). In particular

    3 f_A >= 2h_y - B0_y - 2Bmin_y - 4.                     (3)

All B terms are <=B<theta<=(D-6)/3. Since 2h_y>=D, the right side of (3) is strictly greater than 2. Thus **every** listed private branch of **every** y must contain at least one genuine damaged ordinary site. Even if a boundary terminal is very high degree, its deficit cannot offset this necessary interior damage. At an actual old lock the sharper tree pendant estimate 2h_y>=m-mu(y) can be used instead of D.

## 4. No double payment between old labels

The open sets belonging to one y are pairwise disjoint by construction. Those for distinct y,z are also disjoint, with no ordinary edge between their interiors. Indeed write A's actual ordinary exterior joint w and A' s joint w'. Each set sees its own distinct real label and not the other's, and each connected ordinary component has a path from that label's neighbor to any site in that component. If their interiors intersect, neither set contains the other (each has a neighbor of its own label that cannot belong to the other set). Connectivity then forces w in A' and w' in A. If they are disjoint but touch along an edge, the same inclusions follow from their single ordinary boundary joints. In either case their union has no ordinary exterior neighbor, so would comprise the entire connected ordinary interior of K. But a third real label has a neighbor in K and cannot meet either of those components, a contradiction. This also shows a joint of a branch of one label is never an interior site of a branch of another label.

Write t_y for the number of these actual private branches at y, with t_y>=1. Their deficit costs are disjoint and the core's true total is at most k+1. Hence

    k+1 >= sum_(y in L) t_y *
             max(1, ceil((2h_y-B0_y-2Bmin_y-4)/3))
        >= |L| * max(1, ceil((D-3B-4)/3)).                 (4)

The ceiling arguments are on actual integer deficits, even though tree lengths can be half-integers. In a fixed stricter gap regime B<=(1/3-epsilon)D, for fixed epsilon>0, the right side is at least |L|(epsilon D-4/3). This is stronger than just a tradeoff k versus D, especially for a growing number of old labels. At B close to D/3 the exact lower bound of one per branch survives; it is not a claim of linear cost uniformly at that boundary.

## 5. Genuine disjoint long private access to the original hub

In the multiple-arm case, except possibly one branch charged only to the original q, each component A from §2 contains at least one real distinct v_i. Its original full U_i has private contacts x,v_i. Choose a simple y-to-v_i path inside A with its own true y incidence, not using the joint w_A, and concatenate one actual powered x,v_i passage of Pass 968. The resulting x-to-y path is real. For different chosen branches their interiors are disjoint, except at the actual x and, for repeat branches at one y, their common actual endpoint y. In particular for all but at most one y there is one such independent long route ending at that true y, with a powered private subpath of price >=D/3. These are not claimed to be power-priced x-to-y routes, because of the actual y-to-v_i continuation. The exact physical incompatibility from this family is the next target.

## 6. Scope and controls

This result uses the exact Euclid access tree, actual core decomposition, Pass 963 degree accounting and Astra's **finite computer-assisted** below-N inequality. It does not require the asymptotic guarded Mabel label_detour to prove (1) or (4), and has no additional order-dependent constants. It imposes a new joint bill and actual distributed long-access obligation on the surviving complete-star branch, not an absolute series-class cap. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass969.js) and [receipt](check_pass969.txt) exhaustively enumerate connected artificial ordinary graphs on four sites with three actual labels, verify private-component separation and independent access layout, and check the integer deficit rounding. No synthetic fixture purports to satisfy the true minimum.
