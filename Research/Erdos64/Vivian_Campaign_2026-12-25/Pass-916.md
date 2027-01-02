# Pass 916 — Leviathan: controlled-damage descent and the shared original exterior bank

Pass915 rules out a high component attached exclusively through cheap low witnesses, but one late contact need not be a serious physical obstruction. We now allow a rigorously counted **small low-degree budget** in descendants. A residual component with cheap contacts supporting a real transverse pair can be stripped of its late incidences unless doing so creates linearly many genuinely new low ordinary sites. This substantially strengthens the mixed-contact alternative while preserving all inherited pair banks. In addition, when the state begins with one actual exterior bank, every descendant interval is a controlled translation of **that same bank**, giving a common interval and a finite bound on the old-label collisions that can prevent a composite path from closing.

## 1. Count the actual low sites, not discarded label names

Use the state of Pass913 with a connected actual open graph U and its retained used exterior labels L. We now permit U and its incidences to be a **subgraph** of H, not necessarily a full open test in H. Let z count the actual ordinary sites of degree below three in this retained test. We keep no label-label edges, and the closed test has order strictly below N. Every retained pair has the independently realizable true exterior interval in H missing the open U. All old-cycle avoidance arguments remain valid in this subgraph. Let D_* be the greatest over nontrivial cuts of the minimum proper crossing price; W and F are the least retained pair width and greatest positive signed debt. Require
```
F <= eta D_*,    z <= delta D_*,
```
for any fixed eta,delta>0. A full-star initial receiver with at most one defect satisfies the second condition at sufficiently large D_*. The constants can be chosen as small as needed later; we do not pretend these descendants retain all H-stars.

The transverse spectral-gap descent of Pass913 (with the sharper fans of Pass915) works unchanged: every surviving ordinary site keeps its whole **old test** star, so z does not increase; D_* grows strictly by at least the prescribed factor >=3/2. A proper path in the reduced graph is still a real old path in H even if another incidence at one of its sites had previously been omitted.

## 2. Strip late contacts while allowing actual damage

Choose any old cut and integer a>=2D_*. Let F_a be the induced transverse low hull of Pass915, with contact ages mu. Choose a fixed
```
0 < theta <= eta/[4(1+eta)],     r=floor(theta a).
```
For a component Z outside F_a, let M be its complete contact list in the old test. Keep just the cheap contacts M_0={c in M:mu(c)<=r}, omitting all its incidences to late contacts M-M_0. The ordinary interior Z stays connected. Suppose M_0 contains at least two different contacts suitable for a new transverse pair: if both are old labels, they must have opposite old colors; if at least one is ordinary low-hull site, its new color can be chosen to make the pair transverse. Keep old colors of preserved old labels and assign new colors to preserved ordinary ones. Full exterior paths are inherited for **all** pairs of M_0, including same-color old-label pairs, as in Pass915.

Every proper path through Z crossing the new cut has price at least a+1-r: the actual opposite-color fan of cost <=r lifts it to an old transverse path through a site outside F_a. This uses only the retained proper paths. It does not assert that an omitted incidence to a late contact ceases to exist in H. Thus
```
D_*' >= a+1-r,   W' >= W,   F' <= F+r.
```
Write m_Z for the number of actual ordinary vertices of Z which were full-degree (at least three) in the old test but have become degree below three when the late contacts are removed. Before this removal their old stars are intact in the full Z test: all other incidences of Z to the old test lie at M. Therefore the new ordinary low count is at most z+m_Z (and can be computed exactly by summing only the old low sites in Z and the newly low sites). This charges neither high degree nor the number of label names by fiat.

If m_Z<=delta a/4, we get
```
z' <= delta D_* + delta a/4 <= 3 delta a/4 <= delta D_*',
F' <= eta D_* + r <= eta(a+1-r) <= eta D_*'.
```
Indeed theta<1/4 and (1+eta)r<=eta a/4. Again D_*'>(3/2)D_* and actual ordinary rank strictly decreases because a defining transverse low witness removes at least one ordinary site. Closed order does not increase and remains strict.

We may therefore perform either the cut-gap descent or **this damaged cheap-contact descent** whenever present. At termination both Pass913's connected-band condition and the following physical obstruction hold. For any old cut, a>=2D_* and component Z of its low-hull exterior, either its cheap contacts do not permit a transverse pair (at most one label, or only old labels of one color), or removal of the late contacts makes
```
m_Z > delta a/4                                           (1)
```
distinct previously full ordinary sites in Z genuinely low. In particular this many sites each lose an incidence to a late ordinary contact. This is stronger than merely requiring one late contact, and does not require any bound on the proper path packing or arity. If all the late contact sites have degree three in H, each has two genuine incidences within F_a along its defining low witness; hence such a site can touch at most one site outside the hull. In that case (1) forces **linearly many different late contacts** of that component. At arbitrary degrees the exact conclusion is a large set of new low sites, and one high contact can still support many such incidences. Do not conflate the two.

## 3. Track the shared original bank exactly

Suppose the initial state comes from an ordinary-bank receiver with a single actual exterior interval [l0,u0], W=u0-l0, realized by genuine old bank paths between the two original ends whose interiors miss the initial open U and both endpoints. In particular no current ordinary vertex or new contact will be an original bank interior site. Every exterior interval obtained by the above descents is a translation
```
[l_xy,u_xy]=[l0+t_xy,u0+t_xy],   t_xy>=0,
```
and every option is realized by a path consisting of an actual original bank choice and two fixed access portions, possibly trivial, of total length t_xy. This holds by induction because each descent appends disjoint true approaches to the old chosen pair; the new concatenation is simple by the proof of Pass913/915. The fixed portions for different pairs need not coexist. Let T=max t_xy.

Fix any epsilon>0 beforehand. In the cut-gap step choose lambda>=max(11,3+2/eta,2+6/epsilon), so even the old two-fan cost 2v is at most (epsilon/3) D_*' by the strict geometric growth D_*'>(lambda-2)v. In the cheap-contact step also choose theta<=epsilon/(3+epsilon); its added shift <=r<=theta a is at most (epsilon/3)D_*'. Each step multiplies D_* by at least 3/2, so the sum of the new D_* values over the entire finite descent is at most three times the final one (geometric series). Starting at zero shift, induction on the maximum over inherited pair choices therefore gives the exact bound
```
T <= epsilon D_*                                           (2)
```
at every state. This is a choice of a controlled normalization, not a claim for arbitrary unbounded sequences of unrelated exterior paths. If the starting intervals were different, the degree/debt normalization in §§1–2 still holds but the common-bank assertion need not.

Consequently, when T<=W, **every pair** has all prices in the common exterior interval [l0+T,u0]. Write E0=u0-2l0 for the initial signed surplus. A proper path of any pair at price p<=E0-2T would close independently to a true cycle interval of nonnegative signed excess, contradicting dyadic avoidance. Its lower endpoint is at least three, so that interval contains a power of two of at least four. With D the actual least all-pair proper price this gives
```
D > E0-2T.                                                 (3)
```
Even if the common interval were empty the asserted bound is vacuous whenever E0>=0 and T>W, since E0<=W.

For a long bounded ordinary-piece bank the additive signed margin and fixed seed loss give E0>=e W for a fixed e>0 depending only on the piece bound (for instance any sufficiently small reciprocal of K for K-bounded charged prices and enough ordinary pieces). More generally retain this as an actual hypothesis E0>=eW. If W>=4 epsilon D_*/e then T<=eW/4 and (3) gives D>eW/2>=2 epsilon D_*. Thus in this wide-bank regime even the **all-pair** minimum is comparable to the bottleneck minimum; the possibility of negligible within-class distances disappears. In the complementary regime of small W/D_*, every label pair still has a true exterior path of length at most l0+T<=W+epsilon D_* when E0>=0. For arbitrarily small fixed epsilon, this produces a quantitative alternative between separated all-pair minima and a small actual outside metric, not an absolute size bound.

In the bounded P/D_* regime, Pass914's packing proof is also valid with the initial ordinary low count z added to the retained separator losses: its q+1 becomes q+z. Choose eta below the indicated gamma/4 and delta sufficiently small depending on the fixed ratio guard R. Its linear packing bound remains valid (possibly decreasing the coefficient). With the wide-bank assumption all packed paths then have actual length Omega(D_*), since D>eW/2. Thus one obtains linearly many mutually ordinary-disjoint **long** excursions, not merely many cheap same-class paths. The signed cut theorem used for that last packing consequence keeps its own guarded dependencies; §§1–3 themselves require no such analytic input.

## 4. Finite forbidden-label obstruction for composite paths

For each actual current pair x,y let B_xy be the set of other current labels visited by the two fixed exterior access portions from §3. Their number is at most T+2 since the total edge length of the fixed portions is at most T. The actual original bank's interior has no current label: every later label either was an old end or belonged to a previously retained ordinary region. Thus B_xy is independent of the choice of price in the retained interval. All current open U is avoided by the whole exterior, as required by the inherited invariant.

Consider any actual system of proper excursions joining a sequence of **distinct** current labels from x to y, with pairwise disjoint ordinary interiors. It concatenates into one simple real x,y path using precisely those intermediate labels and otherwise staying in U. If its total price p satisfies
```
Dpower-u0 <= p <= Dpower-l0-T
```
for a power of two Dpower>=4, then its internal label set must meet B_xy; otherwise it closes with the appropriate actual common-bank price to give an old dyadic. This conclusion admits different path choices in different systems.

In particular a family of such tuned x,y systems whose sets of internal labels are pairwise disjoint contains at most T+2 members, even if their ordinary interiors overlap **between** different systems. As an elementary special case, among all distinct z for which two actual compatible excursions x-z,z-y sum into that target window, at most T+2 labels are possible. This exact obstruction charges small fixed access length, not every label of the normalized high owner. It does not claim that connected intermediate-price offers necessarily supply a large family of tuned two-detour routes. Making that physical combination reliable is a next target.

## 5. Status and controls

The descent now forces actual linear late-induced damage or lack of a compatible cheap pair, rather than just occurrence of one late contact. The shared-bank invariant also gives either a comparable all-pair minimum or a relatively short actual exterior metric, and an exact forbidden-label bound for tuned multi-visit paths. These deductions remain valid with controlled degree loss and arbitrary boundary arity. BC-WEAK, BC-STRONG and Erdős #64 remain open; no unconditional series-class ceiling follows yet.

[Controls](check_pass916.js) and [receipt](check_pass916.txt) check the exact damage, signed-debt, cumulative translation, and common-interval arithmetic, and explicit actual exterior-bank/access path fixtures with blocked and unblocked multi-visit closures. They are finite support/price checks, not a certification of the true-minimum hypothesis.
