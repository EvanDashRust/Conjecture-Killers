# Pass 915 — Leviathan: a sharper two-fan and a gap-free cheap-boundary descent

The normalization of Pass913 needed a genuine absence of transverse prices throughout a long interval. Here a different descent works even if that interval is densely populated: take an actual low-path hull at a large price threshold, and descend through an outside component whose true contacts already belong to a substantially cheaper low hull. The new cut minimum is then large because **any path visiting an outside ordinary site is too expensive to be a defining low witness**. No gap hypothesis on the spectrum is needed. The process preserves every real pair bank and gives a sharply defined contact-age obstruction at the endpoint.

## 1. Sharp cost of two disjoint low approaches

Use an open graph U and true exterior labels L with no edges between labels, partitioned into two nonempty classes A,B. Fix a transverse witness price ceiling a. The induced low hull F_a consists of all old labels and all ordinary sites on actual transverse proper paths of price at most a. For an ordinary site v in this hull let
```
mu(v) = least length of an actual transverse proper path containing v.
```
Put mu(v)=0 for the original labels (including unused isolated old labels in the hull). These are prices of individual paths, not the distance in an artificial quotient.

For any two different ordinary hull sites c,d, choose their shortest defining witnesses P_c,P_d. There are two vertex-disjoint ordinary approaches from c,d to old labels of opposite colors, whose total price is at most
```
max(mu(c),mu(d)) <= a.                             (1)
```
In fact if neither witness contains the other start then their total price is at most floor((mu(c)+mu(d))/2).

To prove this, if either witness contains both starts, take its opposite two outer tails. They are disjoint and have total price at most the length of that witness. Otherwise use the actual union of the two witnesses as a directed network, with both orientations on ordinary edges, arcs from ordinary sites to their old terminal labels, and each old label leading only to its corresponding color sink. Split vertices with unit actual vertex capacities, impose unit supply at each start and unit demand at each sink. Send half a unit from c along each of the two tails of P_c and half from d along each tail of P_d. No other vertex has load above one, because each is on at most two witness paths and within either witness only its own one tail contribution of one half. The two starts are exclusive by the present case, and the two color sinks receive a unit each. Every label is also of capacity one, since each witness has exactly one endpoint of either color. This is a feasible fractional flow with total edge-length cost (mu(c)+mu(d))/2. Integral minimum-cost flow on the vertex-split network gives two vertex-disjoint actual directed paths at no greater cost. Delete any cycles in the realized flow; costs are nonnegative. Approaches end at the first actual label. This proves (1) without a choice of compatible trajectories outside the witness union.

If one start is an old label, take its trivial approach and the other site's witness tail toward the **opposite** color, at cost at most its mu. If both are original labels, the two trivial paths work for every pair, with opposite colors required only when the pair itself has opposite colors. Thus all-pair exterior path inheritance works as in Pass913, but the price increment is at most the larger of the two individual witness costs, not their sum.

## 2. Stronger induced low-closure threshold

There is also a finite improvement of the low-union closure from Pass880/913. If the induced F_a contains a transverse proper path of price >a, then its least such price p satisfies
```
p <= 3a+2.                                        (2)
```
This is a statement about the induced hull, not about a gap in the original graph.

Suppose p>3a+2 and take a minimum such actual path Q inside F_a. At a middle vertex take the shorter tail of its defining low transverse witness, of length at most floor(a/2). Orient Q so that this tail ends at a label of opposite color to Q's start. The starting coordinate of the tail is at most one half unit from p/2. At successive hits of Q along that tail, a strictly shorter off-Q piece can substitute for the portion between the corresponding coordinates. Its genuine path has the same actual transverse ends. Before the first strict shortening all earlier hit coordinates differ from the middle by at most floor(a/2). Thus the span of this first shortening is at most ceil(p/2)+floor(a/2)<p-a, and its replacement cannot reduce the price to <=a. It would give a strictly shorter high transverse path inside F_a, contrary to minimality.

If no strict shortening occurs, every hit stays within those same middle bounds. In particular the terminal of the approach cannot be a Q end. At its last hit concatenate the initial Q part and the remaining tail to its opposite-color old label. The resulting actual proper path inside F_a has price at least floor(p/2)-floor(a/2)>a and at most ceil(p/2)+a<p. Again impossible. This proves (2). Therefore any actual transverse price gap with upper endpoint >3a+2 implies induced low-closure; earlier 6a+4 suffices but is not needed here. No order or signed-interval input was used. In the two-label case this also strengthens Pass911's geometric step.

## 3. Contact ages give an exact bound even with no spectral gap

Let Z be any actual ordinary component of U-F_a, with complete true contact list M in F_a. If c,d in M are both ordinary or one is ordinary and the other an old label, use the opposite-color approaches of §1. If both are old labels of opposite original colors use trivial approaches. Any proper path of price p in Z between these contacts lifts to an actual transverse old path containing at least one ordinary site **outside F_a**. Therefore the lifted price is >a, since otherwise that ordinary site would itself belong to a defining low witness. With t the actual approach cost,
```
p+t >= a+1,      t<=max(mu(c),mu(d)),
p >= a+1-max(mu(c),mu(d)).                         (3)
```
No common gap or upper cluster bound is needed. For two old labels of the same color the conclusion is not asserted, as trivial approaches need not give a transverse path.

Keep the complete true contact list of Z and assign its old labels their original colors; color its ordinary labels freely. If Z is traversed by a proper transverse path of the original state, this allows a nontrivial new cut: one of that path's Z excursions has two distinct contact ends, which either include an ordinary contact or are the two original opposite-colored ends. Assign opposite colors to that pair. Formula (3) then holds on *every* proper path crossing this chosen new cut.

For **all** pairs of M separately, including the same-color old pairs, carry forward their old exterior bank by the two actual low approaches (both original labels trivial). For a new pair c,d the inherited interval is
```
[l_xy+t_cd, u_xy+t_cd],   t_cd<=max(mu(c),mu(d)).
```
As in Pass913, old exterior paths avoid U internally, the new approaches lie in F_a and avoid old labels internally, and proper paths in Z miss the whole low hull except their ends; closure is a simple actual cycle. New exterior routes may visit other new labels, which is legitimate for one proper-pair closing passage. We do not combine independent exterior routes in a single old cycle. Every ordinary H-star of Z is retained.

## 4. Cheap-boundary descent in the normalized state

Take the state and invariant of Pass913: D_* is greatest over nontrivial label cuts of least transverse proper price, W the minimum retained pair-bank width and F the maximum positive signed debt, F<=eta D_* with fixed eta>0. For any chosen old cut pick an integer threshold a>=2D_*. The defining transverse low hull is nonempty because that cut has a proper path of cost at most D_*.

Put theta=eta/[4(1+eta)]<1/4 and r=floor(theta a). Suppose a component Z outside this hull is traversed by a proper transverse path and **all** its actual contacts have mu<=r. We call this a cheap boundary; this includes all old labels without cost. Section 3 gives a valid new cut and exact pair banks with
```
D_*' >= a+1-r > (3/2)D_*,
W' >= W,
F' <= F+r <= eta D_* + r <= eta(a+1-r) <= eta D_*'.
```
The debt inequality uses D_*<=a/2 and (1+eta)r<=eta a/4. The number of actual ordinary sites decreases strictly (at least one low witness had nonempty ordinary interior); closed order does not increase and stays strictly below N. No maximum-price guard, upper-tail gap, bounded arity, short cycle generator assumption, or signed interval theorem is used. This is a genuine descent even if **every integer transverse price between the previous minimum and a is attainable**.

Perform this descent whenever available, or the transverse-cut gap descent of Pass913 whenever available, with its fixed lambda. Each preserves the same all-pair bank invariant, and decreases the same actual integer ordinary-region rank while increasing D_* geometrically. Thus there is a common endpoint state satisfying both conclusions:

1. At every integer D_*<=v<P/(2lambda), the graph of actual proper offers in [v,lambda v] joins all labels.
2. For every nontrivial label cut and every integer a>=2D_*, **every component outside its induced transverse low hull that is visited by an actual transverse proper path has at least one ordinary contact whose least defining transverse witness length exceeds floor(theta a)**.

This is a physical contact requirement even at scales with asynchronously populated price bands. It rules out the possibility of a huge residual owner attached only through old labels or early-activated short witnesses; the high residual must make actual contact with the newer low-hull population. It is not a claim that every high path itself uses that late contact, that one late site cannot touch many components, or that the number of such sites is bounded. Those need physical incidence/packing arguments. The original possible defect is not duplicated, and a many-label descendant is not treated as a new global minimum.

There is a useful exact reformulation of (3): in this endpoint state, every actual proper excursion through a high component between two *cheap* compatible contacts (each mu<=r) is itself at least a+1-r. If a component has both cheap and late contacts, the two-color minimum cannot be inferred by dropping the late incidence. It is now the precise mixed-contact obstruction requiring further attack, not an assumption of independent terminal choices.

## 5. Status and finite controls

The new normalization handles both spectral gaps on arbitrary cuts and a separate gap-free physical escape, with improved costs of all inherited banks. The remaining task is to show that late contacts cannot indefinitely provide the required mixed-boundary structure, or to turn the connected intermediate-price graph into compatible physical intervals. BC-WEAK, BC-STRONG and Erdős #64 remain open; no N-dependent constant is used here, and the finite descent itself is unconditional.

[Controls](check_pass915.js) and [receipt](check_pass915.txt) enumerate actual low hulls on small graphs, verify opposite-color disjoint approaches and the sharper average-cost inequality for exclusive witnesses, least-high induced closure bounds, actual gap-free age lifts and exact signed-debt inequalities. Artificial fixtures are not minimum counterexamples, and no analytic signed theorem is certified by those controls.
