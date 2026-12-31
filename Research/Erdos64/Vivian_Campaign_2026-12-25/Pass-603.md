# Pass 603 — Physical cycle pressure forces near-scale logical atoms, not just huge raw volume

31 December 2026 UTC. Written conditional transfer in the ordinary physical derivation below the one-defect minimum. This answers the new weighted-expander escape identified by Mabel: its enormous raw bodies cannot hide all their mass in small-circumference logical atoms. The result does **not** exclude the remaining unrestricted large logical hierarchy.

## 1. New collaborator inputs and scope

Mabel advanced to [729fb52](https://github.com/EvanDashRust/Conjecture-Killers/commit/729fb52efcc29a927ebb5641f55b9710eb737e3a) since Pass 602. The relevant new written results, all at this immutable revision:

* [Linear prescribed anchor prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/linear_prescribed_anchors.md): fixed positive logical expansion extends the available true residue-class connector interval to a fixed positive fraction of logical order. The stable modulus is bounded in this setting.
* [Weighted modulus three](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/weighted_modulus_three.md) rules out the stable three-divisible case with modulus 3 or 6, using the actual donor correction. It leaves larger odd parts. [Receiver mass](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/weighted_receiver_mass.md) gives a quadratic-scale total price requirement up to expansion-dependent losses, concentrated at relatively few actual labels.
* [Short terminal activation](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/cheap_terminal_marker.md), its [volume version](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/cheap_marker_volume.md), the [polynomial-order improvement](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/polynomial_marker.md) and [logical-scale marker](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/logical_scale_marker.md) progressively recover all residues of a fixed modulus at sublinear real price. The last result handles the common logical-circumference scale, even when actual order is an arbitrary fixed polynomial in that scale.
* The [fixed-expansion weighted closure, Sections 5–6](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/weighted_linear_closure.md) now requires superpolynomial physical order in linearly many private raw bodies. More specifically, at each such body one has either very large order or superpolynomially many vertex-disjoint cycles of length a fixed positive fraction of the common logical circumference M.
* The [transitive limit audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/transitive_limit_audit.md) also supplies a shorter deduction of the connected vertex-transitive asymptotic theorem and a deterministic two-ended strip closure. It is a restricted, unevaluated order theorem.

Clarence 83e99751 and Eastern 55ced8de remain unchanged. No collaborator script has been executed here. All the asymptotic conclusions below are written deductions from the indicated prior theorems, not a Lean certification of their dependencies.

Use the [actual ordinary decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/general_pole_geometry.md): raw bodies are simple, dyadic-free, 2-connected, with two bivalent ports and all other degrees at least three, of physical order strictly below N. Each node is an opened rigid atom or a parallel dipole; slots are actual serial lists of raw bodies with their true unit or identification joins. All lengths count edges. Write M for maximum opened logical circumference across the common derivation, raised to three. Write R for the maximum true upper price of a marker-free circuit over it, raised to three. By [near-linear circuit pricing](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/nearly_linear_prices.md),

```
R <= C M log^C(2M).
```

The absolute constants here and below are unevaluated. Every actual physical cycle has a highest atom in the ordinary derivation: if it lies in one raw child descend into that child; otherwise it projects to a simple circuit of that opened atom. A cycle contained in one serial slot lies in a nonbridge constituent, because the chain joints separate its constituents. At a parallel opening it may use the two real alternatives. The virtual opening marker is never on an actual cycle.

## 2. A maximum rather than a sum of child circumferences

There is an absolute constant C0 such that for **each actual marker-free logical circuit** of length ell, its maximum physical price satisfies

```
P <= C0 (ell + 1 + max_i g_i),                           (1)
```

where i ranges only over the raw children actually traversed on this circuit, and g_i is the circumference inside that child's body **after removing both its poles** (zero for a forest). The maximum over an empty list is zero. The number of children or the sizes of their unused descendants do not enter this bound.

For the complete true, independently substitutable raw menus A_i on the circuit, let p_i,d_i be their maxima and minima, and k the number of raw terms. Set g=max_i g_i and W=sum_i p_i. The true join convention gives

```
P=u+W,        0 <= u <= k+ell,        k <= W.
```

Indeed the uncharged version of each slot price is the sum of its raw lengths plus k_e+1 minus the actual number of identifications. A bare slot costs one. Retain the ordinary uniform menu constants delta,gamma>0 (decreased to at most one if necessary) from [cardinality prices, Section 2](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/cardinality_prices.md) and [bare count prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/bare_count_prices.md):

```
|A_i|-1 >= delta p_i,
p_i - 2 d_i >= 2 + gamma p_i,
A_i has a consecutive pair.
```

There are absolute c,C>0 such that, using the port-deleted version of [linear omission](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/linear_omission.md),

```
E(A_i) = max_[a,b] contained in A_i (b-2a)
       >= c p_i - C (g_i+1).
```

This applies because the child is a full ordinary raw with two bivalent poles. Only genuine complete intervals are used.

Put Q=ceil(2(C(g+1)+1)/c), E=ceil(12Q/delta). Separate large terms of p_i>Q from the rest S.

* Each large child individually offers an interval of excess at least 1+(c/2)p_i.
* Let W_S=sum_{i in S}p_i, k_S=|S|. If W_S>=4E, the sum of their widths is at least W_S/2>=2E. The [uneven sumset theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/uneven_sumsets.md) gives the whole central interval of the sum hull with endpoint losses at most E each: all widths are <=Q and total excess cardinality is at least delta W_S. Thus the sum has excess at least 2k_S+gamma W_S-3E. If W_S<4E, fix all these terms at minima. Since k_S<=W_S and their sum of minima is at most W_S, its excess minus k_S is at least -2W_S. These two cases, including the empty sum {0}, yield the common bound
```
E(sum_{i in S} A_i)-k_S >= gamma W_S-12(E+1).
```

Sum the two banks' actual selected intervals and pay all u units. With eta=min(gamma,c/2)>0 the resulting interval of genuine physical cycle lengths has excess at least eta W-ell-12(E+1). Every represented length is at least three and no dyadic is allowed, so its excess is at most -3. Hence W <= (ell+12(E+1))/eta, and P<=2W+ell. This proves (1). The proof never combines two alternatives inside one child or uses a different child than the one on the chosen circuit.

In particular, a long physical cycle either projects to a comparably long logical circuit or must traverse **at least one actual raw child** with comparably long interior circumference. A bound on an average child circumference would not suffice for this identification. Equation (1) is the form needed for charging a disjoint packing; it strengthens a sum-of-interior-circumferences payment for this purpose.

## 3. Charging a whole bank to large logical atoms

Fix an ordinary proper occurrence X in the common derivation. Let T>=4 be a scale. For each opened atom v below X let n_v count its real logical sites, and let m_v count its opened circumference (two for a dipole). Define

```
S_T(X) = sum_{v below or at X, m_v >= T} n_v.
```

This is a mass of logical sites counted by actual occurrence. It is neither a physical order nor a count of distinct physical sites: identifications can cause overcounting. The definition deliberately measures only large-circumference atoms.

For any raw subderivation all of whose opening circumferences are <T, near-linear circuit pricing applied to that **subderivation itself** gives physical circumference at most

```
R_T = C1 T log^C1(2T).                                   (2)
```

This assertion on cycles needs no qualification of the subderivation root's exterior. We do not assert a linear bound on its longest arbitrary physical path.

Suppose a bank of b real vertex-disjoint physical cycles inside X all have length greater than C0(T+1+R_T). Each cycle is independently assigned a large atom as follows.

1. If its highest atom has opened circumference at least T, assign it there.
2. Otherwise ell<T. By (1), a raw child on its actual projected circuit has an interior physical cycle longer than R_T. By (2) that child's subderivation has an opened atom of circumference at least T; assign the cycle to one such descendant.

This assignment is controlled even though ancestor and descendant occurrences can overlap. At a fixed large v, at most n_v/2 of the assigned cycles can have v itself as highest atom: each such cycle uses at least two distinct actual logical sites there. For each strict ancestor w of v, at most one cycle with highest atom w can be assigned to v. Such a cycle has genuinely traversed the unique first raw child on the tree route from w to v. A second such cycle would meet both real poles of that child, which is forbidden by the disjointness of the original bank.

The ordinary maximum strictly decreases at every raw descent, even toward a child in an alternative not selected by a maximizing parent route, by [the maximizing descent lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/general_pole_geometry.md#a-maximizing-descent). Since X is proper, its maximum is <=R using its actual immediate parent circuit. The depth within X is <=R. Summing the charges and using n_v>=T gives

```
b <= sum_{m_v>=T}(n_v/2 + R+1)
  <= (1/2 + (R+1)/T) S_T(X).                              (3)
```

Thus a large disjoint cycle bank cannot repeatedly charge one small set of high-circumference atoms by hiding inside their arbitrarily many other children.

## 4. Controlling the entire small-atom fringe

The other alternative in Mabel's new theorem allows enormous physical order without guaranteeing the long cycle bank. We give a separate actual hierarchy estimate.

**Small individual atoms.** If a rigid opened atom has logical circumference <T, its number of logical sites is at most 4 * 3^T, even when its actual slots have unbounded order and price. To see this, fix any set A of its logical sites containing its two original marker ends. Consider the components of the opened atom minus A. Restore every physical slot internal to any retained component or leading from it to A, including its whole ordinary interiors. No slots within A need be kept. Every retained vertex outside A has full physical degree at least three; at its logical sites all original slot incidences remain, and all raw slot interiors have their full actual stars. Since the expansion is strictly below N, a nonempty retained graph must have a site of degree at most two. It belongs to A, and meets at most two retained components. Delete it and all of its incident components. Repeat; remaining components retain all their old stars. No component originally misses A as the opened atom is connected. This proves the component bound 2|A|. For a dipole the desired order bound is trivial.

The rigid opened atom is 2-connected: deleting the incoming edge from its simple 3-connected completion leaves a 2-connected graph. Choose any real adjacent logical sites a,b. By the prescribed-terminal form of [Briański et al., Lemma 4](https://arxiv.org/abs/2211.11410), as used in [Pass 510, Section 1](Pass-510.md#1-use-the-prescribed-terminal-treedepth-lemma), deleting a,b leaves treedepth no greater than T. Indeed any genuine a,b path other than the one-edge path closes with ab; its length is at most the logical circumference minus one. Delete the marker ends as well, starting with at most four marked sites. Add successive layers of an elimination forest. The remaining descendants of incomparable layer sites are in distinct components after the preceding layers are deleted, so each new layer has at most twice the number of already marked sites. Tripling at most T times proves the claimed bound. No weighted treedepth theorem is required.

**Small complete subderivations.** If an entire raw subtree has no atom of circumference >=T, its physical order is at most

```
B_T = 4 * 3^ceil(R_T).                                    (4)
```

This is the same argument in the physical raw body using (2), the two actual bivalent poles and the ends of any physical edge as initial marks. At sites outside the marks the physical stars are full. In particular this estimate is controlled by physical circumference and does not square the circumference by first bounding an arbitrary longest path.

**Arity.** At any rigid opened atom with n_v logical sites the marker-free graph is 2-degenerate. A logical min-degree-three subgraph would expand to a true physical min-degree-three subgraph strictly below N, by retaining every whole slot on its edges. Hence it has at most 2n_v edges; the parallel dipole also satisfies this estimate. Each slot lies on a marker-free circuit, so its true maximum is <=R. Its serial list has at most R raw children, since each true raw maximum is positive and actual join costs in uncharged prices are nonnegative. Thus a node has at most 2 R n_v immediate raw children.

Retain the ancestor closure (inside X) of all large atoms. If it is empty then (4) applies to X itself. Otherwise there are at most (R+1) times the number of large atoms in this closure. Every additional retained ancestor is an individual small atom and costs at most 4*3^T logical sites. So the total retained logical mass is at most

```
[1 + 4(R+1)3^T] S_T(X).
```

Every raw child leaving the closure begins an entirely small subtree and costs <=B_T. All physical sites belong either to a retained logical skeleton or to such a fringe subtree. There are no new sites hidden in an identification or unit edge. Overcounting shared ports is harmless. Using the arity estimate gives the uniform order bound

```
|X| <= B_T + [1+4(R+1)3^T] [1+2 R B_T] S_T(X).            (5)
```

The additive B_T includes the empty-closure case. This is entirely compatible with unbounded physical order if the large-atom mass is itself unbounded.

## 5. Consequence at the fixed-expansion frontier

Retain **all** the hypotheses of [Mabel's weighted linear closure, Sections 5–6](https://github.com/EvanDashRust/Conjecture-Killers/blob/729fb52/Research/Erdos64/work/astra63/weighted_linear_closure.md#5-a-stronger-consequence-inside-a-common-ordinary-derivation): true private ordinary slot support at order below N, fixed positive logical expansion, the logarithmic price occupation and exposure tests, common ordinary parameters with M=O(n), and the proper selected raw occurrences. Here n is the logical order of the tested region. For a growing sequence, the resulting selected arms have raw maxima at least c n and are in private systems in different logical slots. The common M grows because those maxima are <=R.

For every fixed epsilon in (0,1), put T=floor(M^(1-epsilon)), for sufficiently large M. **For every fixed D>0 there are Omega(n) separate selected raw bodies X with**

```
                         S_T(X) >= M^D.                          (6)
```

To prove it take the pressure alternative with omega=epsilon/2 and the cycle-count exponent D+3. In the large-order case, log(2+|X|)>M^(1-omega). The logarithm of the multiplicative coefficient and additive term in (5) is O(T log^C(2T)+log(2R))=o(M^(1-omega)). In fact S_T(X)>=exp(M^(1-omega)/2) for all sufficiently large M in this case. In the cycle-bank case each cycle has length at least c' M, which exceeds C0(T+1+R_T), and there are at least M^(D+3) of them. Equation (3) costs only O(1+M^epsilon log^C(2M)) per unit of large-atom mass, giving (6). The positive-density selection is the one of Mabel's pressure alternative at the fixed parameters. No varying exponent is substituted into her fixed-exponent theorem.

This turns the enormous raw-volume escape into a **near-scale logical-hierarchy escape**: at every prescribed exponent just below one, the mass in opened atoms above that circumference threshold must exceed any fixed polynomial in M. Large physical bodies assembled from arbitrarily many truly small-circumference atoms cannot account for this result.

There is a useful finite-branching consequence. Fix a,r finite, and suppose all atoms in a selected X have at most M^a logical sites. Give the retained ancestor tree of its T-large atoms the usual branching rank: a leaf has rank zero; a node has the maximum child rank, increased by one if that maximum occurs on at least two children. With height h<=R+1 and arity b<=max(1,2 R M^a), a tree of rank at most r has at most

```
h(1+b h)^r
```

nodes. For rank zero this is a chain. For rank r follow the unique rank-r child until there is no such child, at most h nodes. The at most bh offshoot trees have rank at most r-1, and induction gives the displayed bound. Thus S_T(X)<=M^a h(1+bh)^r would be polynomial. Applying (6) with a larger fixed D shows that, for every fixed a,r, linearly many private selected bodies must either contain an atom with more than M^a logical vertices or have a T-large-atom ancestor tree of rank >r.

The latter condition is stronger than requiring long chains: branching must persist through the parts of the hierarchy that actually contain near-scale logical circuits. The remaining issue is to bound such logical branching or the large atoms themselves at the actual unrestricted minimum, without assuming a fixed expansion rate on all openings. Neither (6) nor the prior marker theorem is an unrestricted ceiling on N.

## 6. Verification scope

[Independent deterministic controls](check_pass603.js) exercise the new arithmetic interval grouping, integer dyadic tests, actual slot traversal and disjoint-cycle charge, ancestor/fringe volume accounting and branching-rank estimate. They use only synthetic menus satisfying the specified numerical hypotheses and synthetic ordinary-style serial compositions (which need not be dyadic-free or satisfy the comparison hypotheses). Receipt:

```
2110 synthetic circuit sums, 9072 raw menus
8911 small and 161 individually large menu terms
1025540 attainable sum points, 329 dyadic-avoiding sums of minimum >=3
500 synthetic hierarchies, 89135 checked actual simple cycles
10368 greedily packed cycles, 3836 assigned charges
500 physical order decomposition checks, 428 rank counts
PASS synthetic controls only
```

These controls do not certify the upstream asymptotic graph-theoretic comparison inputs or replace the written proof. No unrestricted solution, counterexample, or new Lean closure.

## 7. Aggregate connector budget for the regular arms of Pass 602

A complementary improvement to [Pass 602](Pass-602.md) is available in a dense target bank. Retain its actual beta-expanding logical J on n sites with fixed independently usable physical connector lifts of prices at most W, private arm supports, two distinct target pools A,B with at least m sites each, and regular comparable-scale hypotheses giving a genuine power path whenever the real connector costs at most eta D/2. In particular the pool that supplies the full interval has the smaller maximum, and the other pool has the min/gap hypotheses; the pairing is otherwise arbitrary.

Every separating vertex set of size f (including possible target deletions) leaves disjoint reachable unions from the two pools, each of size at least m-f. The smaller has size at most n/2 and all its exterior neighbors in the cut, hence f>=beta(m-f). The inequality is also true when f>=m. Vertex Menger gives at least ceil(beta m/(1+beta)) mutually vertex-disjoint paths between the pools. Trim endpoints to consecutive visits to the two pools if necessary.

Lift these paths by their fixed true slot passages. They have a **joint** price bill at most T0=Wn, since the logical paths are vertex-disjoint. One may instead take T0 to be half the sum over vertices of the two highest incident fixed lift prices (missing entries zero), since the union of the paths has degree at most two. All actual used arms stay private off their K labels because they avoid the connector interiors and have distinct target sites. Discard paths of cost greater than eta D/2; there are at most 2T0/(eta D) of them. Every other connector gives a genuine same-label forbidden cycle or a different-label power path at one of at most five scales. The same simple projected-graph bound C_pi as in Pass 602 therefore gives
```
beta m/(1+beta) <= 5 C_pi h + 2T0/(eta D).
```
Avoiding a fixed f0 forbidden anchors adds at most f0 to the right by applying the cut argument to their union with the separator. For m>=rho n with fixed rho>0 and D>=4W(1+beta)/(eta beta rho), the long-path debit is at most half the left side. Thus m=O(h/beta), saving one reciprocal expansion factor over the earlier greedy path construction at this price scale. The old greedy result can be stronger for small pools; this matching does not construct a prescribed ordered multi-label ring.

This is a separate routing deduction. The independent code linked in Section 6 also checks it on 600 newly generated graphs, including 680 improving separator candidates under an exhaustive deletion scan, and 600 disjoint connector banks containing 1140 real paths, confirming the degree-two weight budget. These controls test the cut and aggregate bill, not the existence of the regular arms. It is not a substitute for the genuinely usable regular arm and projection hypotheses. In particular no conclusion that the physical volume tail consists of such regular arms is made.

## 8. Late collaborator check: physical expansion without an initial minimum-order assumption

Mabel's branch advanced again to [58acca2](https://github.com/EvanDashRust/Conjecture-Killers/commit/58acca2e8644da6648038af96a5290ac5ad6a322) during this pass. [Local expander obstruction](https://github.com/EvanDashRust/Conjecture-Killers/blob/58acca2/Research/Erdos64/work/astra63/local_expander_obstruction.md) is particularly relevant to the unrestricted ceiling. If a sufficiently large dyadic-free graph has expansion alpha>=n^(-1/1000) and at most 10^(-5) alpha n low sites, the proof obtains linearly many separate local supports. They give one-defect graphs of order <=2/beta+3 and two-defect graphs of order <=1/beta+2, where beta=(1-o(1))alpha. A folded vertex can be needed; these are not claimed to be existing subgraphs with the same full edges. Joining two one-defect copies if necessary gives an unrestricted counterexample of order <=4/beta+6. The written two-defect lower circumference 41 forces beta<=1/39. In particular the relative-damage and separator consequences of Pass 599, Sections 2–4, now transfer to the actual unrestricted minimum, not merely the one-defect minimum. With the full hypotheses they also apply at orders as high as a fixed power (<1000) of that minimum. This does not by itself bound its order or transfer the matching restoration hypotheses.

The new [cubic transitive invariant girth-factor theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/58acca2/Research/Erdos64/work/astra63/transitive_factor.md) excludes all finite connected simple cubic transitive graphs of girth at least five whose girth cycles form an invariant partition, including repeated seams. Its finite angular checks and written argument leave transitive graphs without the partition and general graphs open. No full external certificate replay is claimed for either new file.
