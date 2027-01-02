# Pass 963 — Leviathan: a private long leaf with high actual degree splits into disjoint full-star two-pole receivers

Euclid's [PrivateLeaf](https://github.com/EvanDashRust/Conjecture-Killers/blob/531b9ae83cc4fe1798d7e1cdff1a91554c46ce07/Research/Erdos64/work/euclid/PrivateLeaf.md) finds one genuine two-contact arm when the return paths not using a given old label have relatively small adjusted excess. We now apply true vertex minimality to **all** such arms of that leaf. A high-degree leaf cannot place arbitrarily many incidences in one private arm. Instead it forces numerous physical two-pole receivers with distinct private core joints, exact original age accounting and independent rank charges. When the rest of the tree is small, their bounded-ratio branch is impossible by joining two real arms.

## 1. Actual decomposition at one long pendant

Use a genuine original two-pole receiver, low hull F_a and a connected high owner Z with its full ordinary stars and actual contact list M, |M|>=3. This is a physical subgraph of strict order <N. Let x in M be an actual old-hull ordinary contact. Write tau for true joint access and m for the first old price visiting **this** owner; by Euclid PathVariation §7 separate owners do not alter this minimum. Use the genuine access tree with parameter m, restricted to M, and let h_x be the pendant length at x. For a proper pair price maximum P_yz write adjusted excess H_yz=tau_yz+P_yz-m. Define

    H0=max H_yz over distinct y,z!=x,
    Hx=max H_xy over y!=x,
    L0=diam_tree(M-{x}).

Assume h_x>1+H0/2, precisely the private-leaf guard. Remove x and form the return core K of the other labels, with all their actual connecting paths and their sites. This is the actual core of Euclid PrivateLeaf. Every core path between other labels splits at true label visits; each proper piece maps within H0/2 of its true pair tree segment. Consequently no K site lies within h_x-H0/2 of x in physical graph distance and no ordinary neighbor of x is in K.

Each actual component of Z-K has exactly one adjacent site in K: otherwise two distinct K contacts, with disjoint approaches within the complete through-core to different other labels, would allow another actual connecting passage through the component. This is Euclid's genuine single-joint core fact. Consider **every** such component U_i containing a neighbor of x. Each has one joint v_i in K and precisely the two possible outside contacts x,v_i in the original owner test. The joint is ordinary (Z is connected on its ordinary sites, so U_i must connect to K by an ordinary site, and |M|>=3 ensures K has ordinary sites). The U_i are distinct disjoint ordinary sets. Each retains all actual original ordinary stars. Its real proper x,v_i minimum d_i is at least h_x-H0/2 by the core-distance bound. We have not discarded other incidence edges at x or any owner contact to create these arms.

## 2. True minimality limits how much one arm can absorb

Suppose at least two of the U_i occur. We take this as an explicit guard until the count below. Since x has two actual old-hull neighbors and at least one incident edge into another U_j, deleting U_i from the true H leaves x degree at least three. Its only other possible damaged contact is v_i. The joint v_i, being on an actual connecting path between different other labels, has two genuine retained neighbors in K. If v_i kept degree three, H-U_i would be a smaller admissible graph, impossible. Thus it must have exactly two remaining neighbors. Moreover U_i cannot contain the original unique defect: otherwise only one new bivalent ordinary site v_i would be created while the old defect was deleted, again a smaller admissible graph. Therefore:

* Every U_i in this multiple-arm case is entirely full ordinary degree (no original defect inside).
* Each v_i has precisely two retained K neighbors and all its other original neighbors in this same U_i; it cannot be the joint of another U_j. In particular the actual core joints v_i are all distinct. They are not just distinct quotient names.

There is a further elementary degree constraint. In any such full U_i with its two actual contact sites x,v_i retained, neither contact can have three or more incidences into U_i. If one did, retaining just U_i and the contacts gives a smaller admissible graph when the other contact has degree at least two. If the other contact has degree one, prune that actual leaf; its ordinary neighbor may become bivalent, but the first contact still has degree at least three, all other U_i stars remain, and there is at most one defect. Contradiction in all cases. The graphs used here have strict order in the original H; both contact edges are genuine. This argument also applies to a sole U when it does not contain the genuine defect.

Because all x neighbors into Z lie in these branches, at least ceil(deg_Z(x)/2) branches occur whenever multiple arms occur. In particular, if x is a high-degree private lock of F_a and deg_Z(x)>2, a sole arm not containing the original defect is impossible. If the sole arm contains the defect we leave that specific escape intact; we do not silently use the two-degree bound with two defects. For multiple arms at such a private lock the exterior degree is deg_H(x)-2, so the original actual high degree forces that many distinct private full-star 2-pole attachments in the core. This is a structural obstruction, not a count of repeated incidences at a common site.

## 3. Exact price and age decomposition at each private arm

For a branch U_i, put

    kappa_i = min over y in M-{x} and actual v_i-to-y paths in K
                (their physical cost + tau_xy),

where the K path stops at its first true label and has no other label internally. This is finite by connectedness, and fix a real attaining continuation and the two actual joint old access flanks for that y. Those routes give one independently valid original external bank for U_i at its poles x,v_i,

    [l+kappa_i,u+kappa_i].

Every actual simple proper x,v_i price q in U_i gives original old s,t price q+kappa_i. The core continuation and the two old flanks miss U_i internally, so all choices coexist with that **same actual exterior**. Its width is W; signed excess is the old E-kappa_i. No claim of preserved positivity is made.

Conversely a genuine proper passage in Z visiting U_i must use x as one real terminal, since it cannot enter and leave at the sole ordinary joint v_i without repetition. Its continuation from v_i to its other terminal lies wholly in K, as any further excursion into a component with sole core joint would have to revisit that joint or the forbidden old label x. Hence for a site u of U_i, the exact least old s,t age is

    mu(u) = kappa_i + min proper x,v_i price in U_i through u.

Use the single-owner property for a minimum witness through u from Euclid PathVariation; its two old flanks can be jointly minimized. If no proper x,v_i path visits u, the right side is infinity and no such finite old age is possible. The same assertion for an actual internal edge follows by subdivision, using the corresponding edge minimum. This proves a physical age split into genuine smaller two-pole tests with their real banks, not merely a lower bound on arm minimum. In particular the earliest old activation of branch i is m_i=kappa_i+d_i.

At any threshold b, the number of these arms with m_i<=b is at most beta_b-beta_a of Pass957. Choose an actual minimum old path using each such branch with its attaining continuation. Project its difference from the old shortest path onto edges of the collection of private branches (including respective incidences). It uses that branch and no other, so these nonzero vectors are independent. The old rank space projects to zero. This is a separate rank charge to each actual core joint branch, even when all are rooted at one x or several have the same activation price.

Also for the fixed continuation attaining kappa_i and label y, the maximum P_i of its real x,v_i menu satisfies

    P_i-d_i <= H_xy <= Hx.

Indeed d_i+kappa_i>=m, whereas P_i+kappa_i<=m+H_xy. This compares actual inside prices using one consistent physical pair and one actual exterior; no assumption of a uniform bound on all terminal maxima is added.

## 4. Join two arms and eliminate a clustered bounded-spread branch

For different arms U_i,U_j, their actual distinct joints v_i,v_j can be connected wholly in K by a path of length at most 2(L0+H0). To see this, each joint is on an old other-label path in K. Choose its nearer label via a tail of cost at most (L0+H0)/2: a defining path can be taken proper between two labels, by cutting at label visits. For the two chosen labels use one actual proper connecting path of price <=L0+H0 (or a trivial path if they coincide). All these sites are in K, and erasing loops yields the asserted connector. It need not avoid other old labels; it is used only to connect joint to joint without visiting x or the private interiors.

Since x is the common true contact, the two arm choices with this one fixed joint connector give simple old cycles. Suppose the ratio P_i/d_i is uniformly bounded, as follows for example if Hx/(h_x-H0/2) is bounded. Use Mabel's guarded signed arbitrary-terminal estimate [label_detour §1(2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3e3785ea5648c89587ef71be9ea1540d9a3d34/Research/Erdos64/work/mabel_ii/expansion/label_detour.md), in each actual strict full ordinary arm plus its two terminals. The low count is at most two. For fixed eta small compared with the ratio, its genuine interval excess is >=gamma*d_i/2-O(1), with the same named finite-test dependencies. The sum of the two independent intervals and the fixed connector then has excess at least

    gamma*(h_x-H0/2) - 2(L0+H0) - O(1).

If positive, it contains a dyadic, impossible. In particular a growing family with multiple private arms and h_x->infinity cannot have simultaneously L0+H0=o(h_x) and Hx=O(h_x). A high private-lock degree (more than two outside incidences, absent the sole-defect exception) supplies the multiple-arm premise by §2. This excludes a clustered other-contact tree with small spreads at all pairs, even though the selected actual high vertex is far from the original ball. Without the bounded private-arm ratio or the short physical connector estimate on the relevant scale, this is not a universal hub contradiction.

## 5. Verification scope

[Controls](check_pass963.js), [receipt](check_pass963.txt) enumerate genuine private branches, literal core connectors, all simple proper branch-plus-core paths, exact fixed-shift site ages and independent branch activation coordinates on artificial owner graphs. The examples do not assume true minimum-degree conditions. Sections 1–3 use Euclid's finite access/core and age results and actual original vertex-minimality where explicitly noted. Section 4 additionally imports the guarded signed estimate. BC-WEAK, BC-STRONG and Erdős #64 remain open. The remaining alternatives include a genuinely large spread among the other labels (the private-leaf guard fails), long access-tree core, unbounded ratio in the actual private arms, or the single-arm/defect cases. No new absolute series ceiling is claimed.
