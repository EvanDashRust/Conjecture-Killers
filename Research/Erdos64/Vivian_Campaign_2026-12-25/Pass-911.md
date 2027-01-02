# Pass 911 — Leviathan: isolated narrow high bands cannot be whole physical receivers

Pass910's growing arithmetic theta had very widely separated upper windows of bounded relative width. That specific escape is **not physically possible** under Mabel's guarded connected-label detour theorem. We combine its actual open-region statement with the induced low-union argument of Pass880. This gives a uniform top-gap predecessor bound for each fixed pair, without any common three-port-gap assumption. Intermediate narrow bands with huge relative separation must expose a linear number of genuine lost stars to later layers; the conclusion does not charge omitted lower labels as losses or assume a degree bound.

## 1. Setup and exact low-hull facts for just two labels

Let C be a finite connected simple dyadic-free physical graph of order strictly below the numerical one-defect minimum N. Count z0 sites of C of degree less than three other than its two distinct nominated terminals x,y. The terminal path prices are lengths of all actual simple x,y paths. A third original connector port, if present, is simply an ordinary site in this test and contributes to z0 if low. In particular paths may pass that port internally. We impose no condition on the other two pair menus.

Suppose a<b are adjacent attained prices with b>6a+4. Let F_a be the subgraph induced by the union of vertices of all actual x,y paths of length at most a, including the two terminals. This graph is connected and contains both labels. The finite midpoint argument of [Pass880 §1](Pass-880.md) shows that every actual x,y path wholly in F_a has length at most a. Apply that argument with the label set exactly {x,y}: if a least high path wholly in F_a existed, its midpoint has a short approach to a terminal along an old low witness in F_a. Consecutive hits of the high path along that approach would either give a strictly shorter high path, or require a jump so far that it cannot start within distance a of the midpoint. The approach cannot reach either terminal without such a jump. This is the same localized low-closure proof; no degree or minimum input is used for it.

There are two useful exact metric facts.

* Any two vertices u,v of F_a are at distance **at most a inside F_a**. Each has an x-tail and a y-tail on an actual low witness, with the two lengths totaling at most a. Joining their x-tails or their y-tails gives two walks whose lengths sum to at most 2a. Erase loops from the shorter. This is an exterior path length bound, not simultaneous routing for multiple pairs.
* For any two different sites u,v of F_a there are two vertex-disjoint approaches from them to distinct x,y, of total length at most 2a, wholly in F_a, with no terminal in either open interior. Use the union of one defining low witness for each site. There is no separator of size one between the two distinct starting sites and the two terminal sites: deleting any one vertex leaves a surviving start with at least one of its two witness directions to a surviving terminal. Thus the vertex version of Menger including endpoints gives the two disjoint paths. The union has at most 2a edges. If a start is a terminal its path may be trivial, and the other start can take the opposite tail of its witness. This is the two-fan argument of Pass880 §3, with exactly two labels, so no loss from choosing a different original pair.

Let Z be any component of C-V(F_a) with at least two actual different contacts in F_a. Its graph is the ordinary Z plus all its actual incidences to these contacts, no contact-contact edges. Any proper passage between two distinct contacts lifts via those two disjoint approaches to a simple actual x,y path, of cost increased by at most 2a. The lift has an ordinary site outside F_a, so it cannot have price at most a. It must have price at least b. Write D_Z,P_Z for its exact all-pair proper minimum and maximum. Consequently
```
D_Z >= b-2a,      P_Z <= P,
```
where P is the original x,y maximum. Both inequalities concern all actual proper paths, not a designated high witness. Every contact pair can be connected wholly outside Z by a genuine path in F_a of length at most a. That exterior may share sites with other exterior paths; the connected-label theorem explicitly allows this.

There is at least one such actual Z, even without assuming C is 2-connected: an attaining path at b cannot be wholly in F_a by low-closure, so at least one of its proper excursions outside F_a has two distinct low contacts. Hanging components not on any terminal path are not needed.

## 2. Uniform predecessor bound for a bounded-ratio top band

Fix R>=1. Suppose the actual maximum P satisfies P<=R b. If b<=6a+4 then b is already bounded in terms of a. Otherwise choose Z from §1. Every ordinary vertex in Z retains its entire C star in the test (every neighbor outside Z lies among its contacts in F_a). Thus its low count z_Z is at most z0; neither original terminal is ordinary in Z. Each individual test including contacts is of strict order <N.

Apply Mabel II's [connected-label detour theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3e3785ea5648c89587ef71be9ea1540d9a3d34/Research/Erdos64/work/mabel_ii/expansion/label_detour.md#1-statement-and-price-input) to this actual test and actual exterior in F_a. Its hypotheses are precisely full open connectedness, actual simple dyadic-free host, true exterior paths ≤h, strict test order, and ratio P_Z/D_Z at most a fixed constant. Here take h=a, ratio guard 2R (because b>6a+4), z=z_Z. Its theorem gives D_Z<=C_(2R)(1+z_Z+a), uniformly independently of N, physical order, arity and degree. Retain its named guarded signed finite-test dependencies, not the disputed raw power estimate of Pass804.

We obtain
```
b-2a <= C_(2R)(1+z0+a).
```
Together with the small-gap case, this proves
```
b <= B_R(1+a+z0),     P <= R B_R(1+a+z0),                (1)
```
for a finite constant B_R depending only on R and the actual guarded detour input, not N. For example B_R=8+3C_(2R) suffices after enlarging the constant to at least one.

This is a new bound in the regime of a wide final **relative** separation. The earlier central-gap inequality P<=2a+(23/8)(P-b)+O(z0+1) is not useful if the upper cluster has width about .6b and a/b tends to zero. Inequality (1) is useful in exactly that regime. It says that a bounded-ratio high window cannot be arbitrarily far above everything preceding it in a true full-star test. It does not say every gap is bounded absolutely.

For example, consider the final cluster of actual terminal prices in the ordinary-bank receiver of Pass817. The legitimate copied-pole comparison there gives P<=rho b+O_K(1) for the first upper-cluster price b and fixed bounded donor ratio, whenever its actual order slack holds. Apply (1) with a the actual predecessor to b and a fixed enlarged R. Then P=O_K(1+a+z0). Its last bank-width gap cannot jump from a negligible fraction of the true maximum directly into a bounded relative upper window. This uses a genuine smaller-graph replacement plus the guarded detour theorem, not an exponent that depends on the unknown minimum.

### Apply directly to the three-port extreme connector

In a 2-connected actual C of Pass909–910 each fixed pair is a strict physical two-terminal test with z0<=2 (unused third port and possible original defect). Thus (1) applies separately to **every** such pair that has a bounded-ratio top cluster. There is no common-gap, common-power or third-port path-avoidance requirement. In particular the Pass910 numerical right connector's windows at D and Q with Q/D tending to infinity, P about 1.6Q, violate (1). They were never claimed physical; we have now identified a concrete full-star geometric theorem that rules them out, even though the smaller-graph cap, packet and individual donor interval arithmetic permitted them.

The maximum-metric replacement of Pass910 forces at least one pair to fail at its top cluster, P_ij<rho b_ij+H0-sigma_i-sigma_j. If that top cluster has a genuine predecessor a_ij, then (1) with uniform bounded R implies a_ij>=c P_ij-O(1) for a fixed positive c depending on K and the named finite-test constants. If the top cluster is the entire menu, the pair instead has P_ij<rho d_ij+H0. For a genuinely 2-connected C the circumference/path inequality of Pass909 makes the latter impossible when P_C/D^2 grows without bound. Thus in that regime there is an actual top gap whose predecessor is a fixed positive fraction of its own pair maximum. This is still a structural alternative, not a contradiction for gaps on comparable scales.

## 3. A truncated narrow band must lose actual stars to later bands

Now consider any adjacent attained a<b with b>6a+4. Let A>=b be an attained upper endpoint, with A<=R b. Suppose either A=P or the next actual price above A exceeds 6A+4. (The latter is an explicit second-gap guard; no generic interval truncation is silently asserted induced-low-closed.) Form F_A as the union of all x,y paths of length at most A, inducing all edges. The same low-closure argument gives maximum x,y price in F_A at most A. Every vertex added beyond F_a belongs to a defining x,y path inside F_A, and each actual component Z of F_A−F_a therefore has at least two genuine contacts in F_a.

Every actual proper path in Z extends by the disjoint low approaches to an x,y path wholly in F_A, so 
```
b-2a <= D_Z <= P_Z <= A.
```
All contact pairs still have real exterior connections inside F_a of length at most a. Let t_Z count distinct sites of Z incident in C to a vertex outside F_A. In its actual test the only ordinary incidence losses are precisely these upper-boundary losses; all contacts in F_a are retained, even if many. Thus its actual low count is at most z0(Z)+t_Z, where z0(Z) counts its original C-low sites. Applying the same bounded-ratio theorem gives
```
t_Z >= (b-2a)/C_(2R) - 1 - a - z0(Z).                  (2)
```
For b/(1+a+z0) sufficiently large depending only on R, **every** component of this intermediate band has linearly many distinct ordinary sites incident to a later upper layer. No bound on its number of old contact labels, and no omitted lower contact charges, enter (2). This is considerably stronger than a two-label damaged-margin test which loses every incidence to the other contacts.

If A<P under the explicit next-gap guard, every ordinary vertex outside F_A that has a neighbor in F_A has **at most one** such neighbor: two different contacts would give a proper path of price two through its actual residual component; the two-fan lift with low approaches ≤2A would give a high x,y price ≤2A+2 below the next actual price >6A+4. Consequently distinct t_Z loss sites, over every component of this band, have genuinely distinct higher ordinary neighbors. Choose one incident higher neighbor per site to obtain an actual injection, with no multiplicity assumption. At the very top A=P, F_A contains all vertices that participate in any x,y path; in a 2-connected C it is all of C by two-fans. Then t_Z=0 and (2) directly excludes a widely separated narrow top band. For a general connected C the full-test argument §2 handles any hanging vertices without invoking this zero-loss inference.

This is a scale-specific interface requirement. A hypothetical ladder of widely separated narrow interior bands is forced to have real large upper interfaces, and cannot end in a narrow far-separated top band. It does not bound the number of narrower or modest-separation bands; nor does the injection alone bound total physical order. A later step should attack those required interfaces rather than just count their maximum prices.

## 4. Scope and controls

This pass kills a genuine scale-separated upper-window escape in the three-bank theta and in arbitrary two-terminal strict receivers having the stated bounded-ratio high cluster. The result retains the guarded Mabel signed detour dependency exactly, including the numerical order and exterior-path conditions. All low-hull, diameter, disjoint-approach, band and loss geometry is finite and independent of that analytic bound. It does not solve the possible comparable-scale narrow-window branch, the non-theta large receiver branch, BC-WEAK, BC-STRONG or Erdős #64. It supplies a constant-scale restriction rather than a claim of an absolute graph size ceiling.

[Controls](check_pass911.js) and [receipt](check_pass911.txt) build actual nested path-hull fixtures, including three-contact high interiors, enumerate the low-hull distances, disjoint fans, high-band proper paths and upper-loss injections. They have artificial bivalent vertices and do not certify the guarded signed comparison or existence of the purported minimum.
