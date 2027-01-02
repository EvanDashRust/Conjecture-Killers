# Pass 966 — Leviathan: an explicit linear spread bill from the finite site-deficit theorem

Euclid's [PrivateLeaf](https://github.com/EvanDashRust/Conjecture-Killers/blob/531b9ae83cc4fe1798d7e1cdff1a91554c46ce07/Research/Erdos64/work/euclid/PrivateLeaf.md) gives a finite cubic bound on pendant length in terms of adjusted price spread, and a linear version with an additional ordinary-cardinality input. The older strict finite **site-deficit detour comparison** already gives a linear bound here. It pays the actual two-pole arm directly, not its cardinality. This is useful because it supplies an explicit age-versus-top-headroom constraint without maximum degree, number of labels or a protected-scale assumption.

## 1. The local spread inequality

Use the original two-pole low hull F_a, actual outside owner Z with full ordinary stars (at most the one original defect), and actual old contact set M. Put

    m = min_{x!=y} (tau_xy+d_xy),
    H_xy = tau_xy+P_xy-m.

Use the access tree on the original hull at parameter m, restricted to M. For a contact x let h_x be its pendant length (the full old-tree pendant bound also works when M has at least three labels). For |M|>=3 write

    H0_x = max H_yz over y,z != x, y!=z,
    Hx = max H_xy over y!=x,
    H = max over all pair excesses.

As in Euclid PrivateLeaf, if h_x>1+H0_x/2 there is a genuine full ordinary arm U at x with one other actual contact v, and true minimum and maximum satisfying

    d_U >= h_x-H0_x/2,
    P_U-d_U <= Hx.

Both contacts have actual degree at least one in that connected arm; the other sites retain their original full stars except at most the original possible bivalent. Its order is strictly below the numerical one-defect cutoff N. Use Astra's strict finite [site_deficit](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/site_deficit.md) theorem (1), with its actual computer-assisted finite comparison dependencies. The actual deficit parameter is at most three (at most one at each terminal, and at most one ordinary original bivalent). It gives

    P_U >= 2d_U+1-floor(3*3/2) = 2d_U-3.

Consequently Hx>=d_U-3>=h_x-H0_x/2-3. If the private-arm guard fails, then H0_x>=2h_x-2 already. In **either** case we have the exact all-contact inequality

    2 Hx + H0_x >= 2h_x-6.                                    (1)

For every ordinary old locking contact of Pass954, the full-tree pendant length is (m-mu(x))/2 (its two old hull edges have age exactly mu(x)); the restricted pendant can only be larger. For every old contact the full-tree pendant is at least (m-a)/2. Thus

    2 Hx + H0_x >= m-a-6,
    2 Hx + H0_x >= m-mu(x)-6  for a true ordinary lock,
    m-a <= 3H+6.                                              (2)

At two contacts the same site-deficit theorem applies to Z with its two real labels directly. Its minimum d_xy=m-tau_xy>=m-a, and H=P_xy-d_xy>=d_xy-3, giving the sharper m-a<=H+3. In the q-free arm case the deficit is at most two, so -3 in the private-arm argument improves to -2, reducing the constant 6 in (1) to 4. When the degree-one pruning guard of Pass964 holds, the ordinary full_third theorem yields the sharper q-free donor spread P_U-d_U>=d_U+1 (or more, depending on the zero, one or two pruned leaves). We do not use that improvement in the general all-contact bound.

This improves the cubic unconditional finite-input dependence in PrivateLeaf to a linear dependence using the earlier finite detour comparison. It uses no Mabel signed asymptotics, no order-to-price estimate, and no assumed degree or contact-count bound. The strict-order and finite proof inputs remain necessary.

## 2. Exact upper-band headroom and lock-age restrictions

Set a=T-u-1 at a true old bank boundary with next excluded dyadic T. Every actual adjusted price visiting Z lies at or above T-l+1. Suppose its **whole adjusted proper spectrum** using the least old access at each pair is contained in one allowed band following a dyadic T' (T'>=T):

    T'-l+1 <= pi <= B=2T'-u-1.

Thus H<=B-m. Equation (2) forces

    m-a <= 3(B-m)+6,

and for every ordinary private lock x it forces

    m-mu(x) <= 3(B-m)+6.

In the original first band T'=T, B=a+T, so

    4(m-a) <= 3T+6.

In particular an owner whose minimum adjusted phase starts too late in that one allowed band cannot keep all its adjusted proper offers inside that band. It must supply a later band, or the hypotheses of that owner test fail. This is not inferred from a single largest path: the condition is on the true complete adjusted spectrum of that actual owner.

A more granular statement uses Pass963's private arms at x. Under the long-pendant guard, each arm U_i has fixed real continuation kappa_i, earliest adjusted activation m_i=d_i+kappa_i, and every proper arm price q with that same continuation produces a genuine original adjusted offer q+kappa_i. Its actual maximum is therefore at most B-kappa_i under the one-band hypothesis. The strict finite deficit comparison gives

    m_i <= B-d_i+3 <= B-(h_x-H0_x/2)+3.                         (3)

For a family of ordinary private arms the q-free constant can again improve. Each actual branch whose earliest offer m_i lies at or below the bound (3) contributes an independent new rank direction at that threshold by Pass963. Thus if the entire owner spectrum is held inside the same band, **all its physical private arms must activate before that band's last pendant-sized segment**, not merely somewhere in the band. This is an exact conditional front-loading bill on actual graph support. The argument does not use the bank as a simultaneously shared exterior for two paths; each adjusted offer uses its own true fixed continuation and original bank.

## 3. Scope

Equation (1) is a new finite all-contact linear spread restriction conditional only on the stated strict order, private-leaf geometry and existing finite site-deficit comparison. It gives an explicit constraint on where the large excess must occur: when all pairs avoiding x have small excess, some pair using x must carry at least h_x-H0_x/2-3. Conversely if the incident pair spreads remain small, the other pairs must carry a substantial excess. The same test holds for every ordinary lock, with its own actual age. No conclusion of consecutive prices or a bound on H above follows; a genuine owner can still move into many dyadic bands. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass966.js) and [receipt](check_pass966.txt) check exact integer and half-integer arithmetic of both branches, the band condition, and the front-loading inequality. They do not independently prove Astra's finite detour theorem or the existence of a true minimum.
