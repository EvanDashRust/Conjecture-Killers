# Pass 954 — Leviathan: minimality forces a private locking foot with a late-age price bill

The original two-pole hull of Pass953 retains all actual contacts and removes the same-color conflict. We can now use true vertex minimality again, not merely the signed estimates on a smaller test: deleting an entire outside owner from H forces a specific contact with exactly two remaining neighbors. Such a contact cannot have a cheap return even at large degree, because a sufficiently cheap return would require a *third* old-hull neighbor. This charges the whole owner to a distinct actual late-age site.

## 1. True minimum implies a private locking contact

Use Pass953 in the genuine true vertex-minimal one-defect H of order N. C is an actual two-contact receiver: only its true poles s,t have incidences outside C, and the outside provides an actual s,t path. Form F_a from all actual s,t paths of price <=a in C, with some low path present. Let Z be any nonempty connected ordinary component of C-F_a. Delete its entire ordinary vertex set from **H**, keeping all other actual sites and edges. Only the actual contacts M in F_a can lose neighbors. Every ordinary hull site has two neighbors on a defining low witness, and each pole has at least one such interior neighbor and at least one on the real exterior path. These are all preserved. The original possible defect therefore cannot become degree less than two in this deletion.

If no other site becomes bivalent, the remaining H is a smaller admissible graph, contrary to the actual numerical minimum. Thus there is a genuine contact c, originally not the unique defect, with exactly two remaining neighbors in H-Z. If the original defect is inside Z (or the original minimum is defect-free), at least **two** such contacts are needed, since a single bivalent is still admissible. Each lock has all its incidences outside those two preserved neighbors into this one Z. For an ordinary c, these two preserved neighbors are precisely its two actual F_a neighbors; both lie on its shortest defining s,t witness. In particular the lock is private to one owner: it cannot be incident to another outside component. Different owners have disjoint sets of locking contacts; at most two owners can use poles as their selected locks. These deductions use the true original H, not a more general damaged test or a new assumed minimum.

## 2. An unconditional local price bound at each ordinary lock

Use m, the least old actual s,t price visiting an ordinary site outside F_a, and D0=m-a>0 as in Pass953. Let c be an ordinary site with exactly two F_a neighbors (as a lock must have), and r=mu(c)<=a the price of its shortest actual defining witness P_c. Let R be *any* genuine proper excursion of length q from c to a distinct contact d through one outside component. Then

    2q >= 2m-a-r,
    q >= D0+ceil((a-r)/2).                         (1)

This is independent of ambient degree or owner maximum. It strengthens the ordinary two-fresh-incidence result of Euclid [ContactAges §§2–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf1002ae10e6fec357ed1764adfa59f7e35b1de3/Research/Erdos64/work/euclid/ContactAges.md) in this exact outside-minimum setting.

If d is a pole or has age <=r, append opposite-pole approaches of total cost <=r, giving q>=m-r, which implies (1). The same holds if d lies on P_c, by its two outer tails. Otherwise take a defining low witness P_d of length p<=a through d. If it misses c, the two shortest defining witnesses are exclusive at both starts, and the integral half-flow construction gives disjoint opposite-pole tails of total cost <=floor((r+p)/2). Appending R yields a real outside-visiting path, hence 2q>=2m-r-p>=2m-r-a.

The remaining case is d of age >r and P_d contains c. Let t_cd be the length of the c,d section of P_d. Its outer tails give a proper outside-visiting lift of price p-t_cd+q>=m, whence

    t_cd <= q-D0.

Every defining low path through the ordinary c uses its two actual F_a neighbors; both occur on P_c and so have age <=r. In particular the first step of P_d from c toward d goes to another early site. Take v the last site of age <=r on this section, strictly after c and before d (because d is late); the open suffix from v to d avoids the age-r hull. Concatenate R from c to d and this P_d suffix reversed from d to v. Its open part misses the age-r hull and includes an ordinary site outside F_a. Its length is at most q+t_cd-1. Opposite-pole disjoint low approaches from c,v, both of age <=r, cost <=r and lie entirely inside the age-r hull. They close this into a simple old outside-visiting s,t path. Therefore

    m <= r+q+t_cd-1 <= r+2q-D0-1,
    2q >= 2m-a-r+1.

This is even one stronger than (1) in the shared-witness branch. All paths were actual; the lower bound on t_cd used the actual outside minimum, not any claim about paths wholly in the low hull. No combinatorial hypothesis about independent alternative choices is needed.

## 3. Moderate-owner incidence charge must occur in the newest low sites

For an ordinary locking contact c of Z, let q_c be its least actual proper return price to any other contact of that owner (finite if >=2 contacts). Then (1) gives

    mu(c) >= a-2(q_c-D0).

Thus whenever q_c<=D0+K for integer K>=0, the locking contact lies on an actual defining path of price in [a-2K,a]. In particular such owners, excluding the at most two which can choose pole locks, inject into the physical set of ordinary low-hull sites with age in that narrow terminal interval. The same assertion holds for any family of owners whose **maximum** proper price is <=D0+K, since every lock then has such a return. For a bigger ratio R, the condition P_Z<=R D0 implies lock age at least a-2(R-1)D0. An early ordinary locking contact forces every proper path from it inside its owner to cost at least D0 plus half its age deficit, so either the actual owner has a late lock or has a large genuine proper maximum. No charge is paid merely for repeated names or all incidences at one high-degree hub; complete deletion in H forces a distinct locking site.

At a dyadic threshold a=T-u-1, D0>=W+2 by Pass953. This is a simultaneous all-owner restriction on the placement of the newest returns relative to the *original* bank, even when the bank width is comparable to the receiver minimum. It does not bound the size of the late hull (which can contain arbitrarily many low-witness sites), and it does not require that the original global high price first occur outside the hull.

## 4. Scope and controls

The private lock and the age inequality are finite physical deductions; they need no Mabel signed power estimate and do not use Euclid's new hereditary density. This is an additional constraint to combine with the exact exterior skeleton charge and the density theorem, not an absolute bound on receiver order or number of locks. In particular the true class-length, BC-WEAK, BC-STRONG and Erdős #64 remain open. [Controls](check_pass954.js) enumerate local degree-two-in-hull sites and their actual proper returns in small graphs, including shared-witness and exclusive-witness cases; [receipt](check_pass954.txt). The artificial graphs verify the local inequality, not the existence or degree repair of a true minimum.
