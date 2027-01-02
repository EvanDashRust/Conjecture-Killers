# Pass 958 — Leviathan: sealed strings are genuine two-edge-cut modules, and narrow activation windows must repair their rank deficit

The lock-string reduction of Pass955 can be pushed back into the actual series-cut geometry when all contacts of an outside owner are confined to one string. We separate that exact physical localization from a new rank-deficit bill for material activated in a narrow window. Neither argument assumes a bound on the unknown receiver order.

## 1. Strictly sealed string

Work in the original actual two-pole series component C of H, with bank [l,u], old low hull F_a, first outside price m, and D0=m-a. Use a maximal ordinary degree-two string S=z0,...,z_h in F_a of common interior age r as in Pass955. Call it **strictly sealed** when every outside owner that touches one of its ordinary interior sites has **its entire actual contact list in the strict interior** of this same string. Require a nonempty interior and for the nontrivial high-module assertion require at least one such owner. We do not allow extra owner incidences to the two outer endpoints in this definition.

Let M contain every ordinary string interior site and every ordinary site of those owners. M is connected. Its only H-exterior edges are the two actual rail joins z0-z1 and z_(h-1)-z_h: all hull-interior sites have degree two in F_a, no owner touches an ordinary F contact outside the string, and no original ordinary C site has an H incidence outside C. Thus this is a genuine physical two-edge cut of H; the component has full ordinary stars, with at most the original possible defect. The two outer endpoints are distinct by the true low paths. Keep their exterior incidences out of the new test, rather than treating those endpoints as full internal sites.

Every simple z0,z_h module passage moves along the string or visits outside owners with both excursion endpoints inside the string. Write q_i for the actual excursion lengths and s_i for their spans. By Pass955, all gains q_i-s_i >= Delta_r=m-r>0. The absolute rail-coordinate movement, counting each excursion's span, is at least h. Therefore the module minimum is exactly its unchanged rail of price h, and every nonrail passage has price at least h+Delta_r. More precisely if

    gamma = min over actual proper owner excursions (q-s),

then its least nonrail price is exactly h+gamma: take the actual pair and path attaining gamma and use the outer rail flanks. Any route using two or more excursions costs at least h+2gamma. Multiple visits to the same owner cause no false independence here, since we only sum the gains of one already simple actual route. This is a genuine adjacent price gap from h to h+gamma. Its size does not need to be a large fraction of the *old* threshold a.

Use an actual low witness of age r traversing the entire rail and keep its two true outer flanks, of combined cost r-h. They miss all module interior (the original low path cannot enter an owner). Attach the original bank. The module inherits the true full interval

    [l+r-h,u+r-h],     width W,     signed excess E-(r-h).

Every old defining witness and actual module route uses two independent flanks only in this specified way. The inherited signed excess need not stay positive. This yields an actual smaller two-terminal receiver rather than an abstract collection of cut-labeled menus.

Under the true through-completion assumption on C, every module ordinary site is on some proper passage between its outer endpoints: follow an original s,t path through that site, which enters and leaves M through the two joins (s,t are outside). Its two-terminal completion is therefore of the required through form. The strict physical order and original possible defect are retained. Pass911's guarded bounded-ratio top-gap bound applies to the genuine module: if its maximum P_M <= R(h+gamma) for fixed R, then h+gamma <= B_R(1+h+z_M), with its named guarded Mabel dependencies. Thus when gamma/h grows a sealed module cannot have bounded ratio above its first high price. This uses h, not the potentially enormous old low threshold. Without the bounded top-ratio guard, no such exclusion is claimed.

## 2. Exact relation to the original maximal series class

Suppose C is specifically the ordinary connected receiver component obtained by deleting a **maximal genuine two-edge-cut series class Q** (two distinct actual attachment ports). It has no bridges. Indeed any bridge of C that leaves both ports on the same side would be a bridge in H. Otherwise it separates the two ports. Every actual cycle using a Q edge travels through this component and must use the bridge, and any cycle using that bridge must leave the component via the original series ring and use the Q edges. Thus the bridge would be equivalent to Q, violating maximality.

Consequently for a strictly sealed module in C there is an actual z0,z_h bypass in C avoiding M. Otherwise removing one of its two real joins disconnects C. The new series class of its two joins is distinct from Q. Inside the module, membership in this new class is **exactly** the uncovered rail edges:

* an internal rail edge is uncovered when no actual owner touching the string has contacts on both sides of that rail edge;
* if uncovered, deleting that edge splits the module's interior rail and no owner can join the sides, so every traversal through the true joining pair must use it, and an H cycle containing it must also use the joins;
* if covered, a true proper excursion between opposite-side contacts, with the two appropriate rail flanks, gives a module traversal avoiding the edge. Close with the actual exterior bypass. Thus it is not equivalent to the joining pair;
* no edge inside any owner is equivalent to the joins, since the unchanged rail is itself an actual traversal.

Hence the new class has exactly 2 plus the number of uncovered internal rail edges **among edges of the module and its two joins**. It could have additional edges in the complement. In a long sealed string, either many uncovered edges give another genuine series class, or many actual internal edges must be covered by real owner spans. This is an exact structural dichotomy, not an assumption that the original Q grows by moving to a new class.

If **every** outside owner of the original F_a is wholly attached to the strict interior of some single degree-two string, the whole original C is obtained from F_a by these independently located modules. Any simple path between hull sites outside the involved module interiors projects by replacing traversals with their true rails; for a pole path the projected route is simple because each module has just two exits. Every bridge of F_a not on one of these strings remains a bridge in C, since no owner joins its separated sides. If a string has a bridge edge in F_a, all its rail edges including its outer joins are bridges in F_a (its interior has degree two there) and those joins remain bridges in C; no owner attached strictly inside the string crosses an outer join. Thus F_a has no bridges in this fully localized case for a true maximal-Q component. In particular a compulsory low-hull serial **edge** cannot survive under the all-local hypothesis. Ordinary articulation sites, and actual outside owners whose contacts span different strings or non-string old sites, are not ruled out by this argument.

## 3. Physical rank repair at an activated window

Use the edge-age filtration E_a and exact beta_a from Pass957, with a genuine original full-star receiver, allowing z explicitly inherited low ordinary sites (at most the original defect in a full genuine receiver). Let b>a be any higher threshold and R=beta_b-beta_a. Write O=V(E_a), N=V(E_b)-O, and let I be the total increment of actual edge-hull degrees at old sites:

    I = sum_{v in O} (deg_{E_b}(v)-deg_{E_a}(v)).

Every new ordinary vertex is on a genuine defining s,t path in E_b, so its edge-hull degree is at least two. Both poles are old. The exact degree ledger is

    2R = I + sum_{v in N}(deg_{E_b}(v)-2).                  (1)

This follows by subtracting the actual two edge counts and the new site count from their connected cycle ranks. It does not need an asymptotic graph density estimate.

Suppose the narrow window [m,b] with b<m+D0 contains a high outside-visiting path. By Euclid PathVariation it has one actual excursion of price q>=D0, with q-1 distinct new ordinary sites. By (1), at most 2R-I of all new sites have degree >=3 at E_b. Therefore that one actual excursion contains at least

    L = max(0, q-1-2R+I-z)

different full ordinary sites with edge-hull degree two at E_b. Each of these owes an incident edge of strictly later height. Notice that the future edge can join two already activated sites, so we charge actual missing incidence, not future new vertices. In particular the further cycle rank of the entire true edge universe satisfies

    beta_final - beta_b >= ceil(L/2),

again by (1) applied to the completion. If there is no later edge price through b+g-1 (integer heights, g>=1), each of those L sites has a gap of at least g between successive incident heights: its two present defining edges have heights <=b and another actual edge has height >=b+g. Pass957's internal-only form of Euclid CycleVariation gives

    L * g^p <= 2 sum_{Q in actual internal cycle basis of C, |Q|-2>=g} (|Q|-2)^p

for p>=1. No charge is assigned to the long original bank cycle. If only some sites have a verified later gap, keep only those sites on the left.

Thus Pass957's rank-versus-widening result for the narrow window comes with an additional exact repair obligation: when little cycle rank is activated and a long actual excursion emerges, its many full ordinary sites cannot all finish their incidence growth in that window. At a subsequent large forbidden gap they must either have already been repaired with real rank increments or be charged to large internal incident-height gaps. The ledger includes no assumed max degree, no equal density or independence of alternate paths, and no unbounded count hidden in a constant.

## 4. Remaining branches

The new module reduction distinguishes genuinely new physical series classes from the original Q, and exactly identifies their covered internal links. A fully localized receiver must have a bridgeless low hull if it is a maximal-Q component. A cross-string owner, a high-ratio strictly sealed module, or a bridgeless hull with costly activation may remain. Neither the new rank accounting nor the bounded-ratio top-gap deduction is an absolute class-length ceiling. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass958.js) and [receipt](check_pass958.txt) check actual sealed module projection, two real joins and exterior bypasses, exact uncovered rail bridges, inherited flanks, and the exact rank repair identity on actual edge-age hulls. The fixtures have artificial bivalent sites and verify finite identities, not the existence of a true minimum or the guarded bounded-ratio theorem.
