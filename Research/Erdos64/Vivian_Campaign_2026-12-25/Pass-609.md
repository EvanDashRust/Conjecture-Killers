# Pass 609 — Linear price budgets for the unrestricted first-crossing certificate

31 December 2026 UTC. This improves the finite proof-or-counterexample test of [Pass 433](Pass-433.md) and its [saturation addendum](Pass-433-Addendum.md), **without assuming W, a weak raw interval, or a finite ceiling on the unrestricted circumference**. The new budget is for total charged child prices, rather than merely the number of children on each separate slot. It replaces the old quadratic reserve loss and reduces the reconstructed departure order bound from quadratic to linear in the (still unevaluated) regional skeleton bound. It is not an evaluated empty round.

## 1. Inputs and bookkeeping

Use precisely the actual ordinary graph class, opened rigid skeletons and genuine disjoint slot choices of Pass 433. At a fixed threshold s, the small-body alphabet is the complete finite set of raw terminal menus with their minimum-order real small reconstructions, obtained by the earlier conditional front end. No W or V filter. A genuine counterexample encountered during that front end is returned rather than treated as an ordinary entry.

For a stored raw price set A let X=1+A be its charged menu, m=max X, d=min X, w=m-d and k=|X|-1. Every retained necessary comparison has k>=1 and consecutive choices, so its difference gcd is one. Define the following **exact rational catalogue data**:
```
 gamma = min_X (m-2d)/m > 0,
 F     = max_X m/k,
 H     = max_X w,
 E     = ceil(12 H F).
```
An empty catalogue requires no nonbare words, as before. For a nonempty catalogue gamma<=1 and F>=1. The additive three-edge margin on uncharged bodies gives m-2d>=2. The [ordinary margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/d306eddada0727bae86749e7c4796da31998de6f/Research/Erdos64/work/astra63/ordinary_margin.md) and [linear terminal count](https://github.com/EvanDashRust/Conjecture-Killers/blob/d306eddada0727bae86749e7c4796da31998de6f/Research/Erdos64/work/astra63/linear_terminal_unbounded.md) alternatively give uniform positive gamma and uniform finite F on actual bodies strictly below N, subject to those written inputs. The finite catalogue computation uses the rational values, even if the uniform constants are not evaluated.

Take an arbitrary word of charged menus X_i, repeating records by disjoint copies if appropriate. Put S=sum m_i, D=sum d_i, W=S-D, K=sum k_i. Use the [uneven sumset theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/d306eddada0727bae86749e7c4796da31998de6f/Research/Erdos64/work/astra63/uneven_sumsets.md#an-uneven-sumset-test), translating each summand to its minimum zero. It gives every integer from D+ceil(12HW/K) to S-ceil(12HW/K) inclusive, whenever nonempty. Since W<=S and K>=S/F, the following simpler interval is always valid when nonempty:
```
                         [D+E, S-E].                          (1)
```
If (1) is empty, W<2E; since 2W-S=sum(m_i-2d_i)>=gamma S, this implies S<4E/(1+gamma)<=4E. For a sharper implementation compute H,W,K locally for each actual word and use its actual loss, not the worst catalogue E.

Any physical realization with fixed join shift c gives the translated interval (1)+c, with excess at least gamma S-3E-c. All choices here occur on one actual traversed list of slots or on a simple circuit. They never combine parallel alternatives on one passage.

## 2. Fixed regional parameters, without W

For a single nonbare slot of q ordinary children and z identifications the actual menu is 1-z+sum X_i, including true leads and all interfaces. Thus c=1-z<=1, p=max slot price=S+c<=S+1. Let
```
        J_* = 1+ceil((6E+2)/gamma),
        delta_* = gamma/4,
        Lambda = J_*(1+1/delta_*).
```
If p>J_* then S>(6E+2)/gamma, hence W>=S/2>2E. The interval (1) exists. Its translated excess is at least gamma S-3E-1>=gamma S/2>=gamma p/4 (use p<=S+1<=2S). The slot therefore satisfies the real proportional interval test at these fixed rational data. If p<=J_* it passes the small-price alternative. Bare price one is included.

These inputs are fixed from the smaller-occurrence alphabet, before using the [regional certificate](https://github.com/EvanDashRust/Conjecture-Killers/blob/d306eddada0727bae86749e7c4796da31998de6f/Research/Erdos64/work/astra63/regional_rounds.md). No price restriction on a departure root is assumed. Let B be its returned skeleton cap (also covering the all-bare no-bivalent branch). Its termination is precisely the earlier conditional regional result, not a new unconditional algorithm.

Comparison with Pass 433: writing J=max raw price in the small alphabet, the old parameters scale as J_* = O(J^3), delta_*=1/(J+2), Lambda=O(J^4). On admissible catalogues the cited uniform cardinality and margin imply H<=J+1, F=O(1), gamma bounded away from zero, and hence the new J_*=O(J), delta_*=Omega(1), Lambda=O(J). For unrestricted raw front-end rows not known below N, compute the rational gamma,F and use the actual values; no universal linear estimate is assumed for such unlicensed rows. One may run either certified parameter set, taking the better verified cap rather than blindly assuming it is monotone in the inputs.

## 3. Global charged price cap on the one-layer departure

On any genuine simple logical circuit of j slots, let S count the charged maxima of **all** its child terms, with each occurrence counted once. The full cycle shift is c=j-z<=j, where z counts actual identifications. When there are no child terms S=0. Otherwise apply (1). Every resulting cycle length is real and at least three. A consecutive integer interval avoiding powers of two at least four has excess at most -3 (the upper endpoint is strictly below the next power and the lower strictly above the preceding one).

If (1) is nonempty this gives gamma S-3E-j<=-3. In the empty case we already obtained S<4E. Both are covered by the uniform per-circuit inequality
```
                           gamma S <= j+4E.                     (2)
```
The inequality is independent of the number of terms, their relative positions, and the number of identifications. A separate arity bound follows from S>=m_min*q where m_min is the smallest charged catalogue maximum. Every slot lies on a real circuit, so no slot needs a word exceeding
```
                floor((B+4E)/gamma)   total charged maximum. (3)
```
This is tighter than bounding each word by the former quadratic reserve count times the largest menu price; it prunes individual expensive words regardless of arity.

Crucially, (2) gives a **single global bound**. Let S_e be the total charged child maximum on edge e. A uniform even edge set F of the opened rigid skeleton has each edge with probability one half, since the opened graph is bridgeless. Decompose F into edge-disjoint simple logical circuits. If the skeleton has girth g>=3, at most |F|/g circuits occur. Applying (2) to each gives
```
              gamma sum_{e in F} S_e <= (1+4E/g)|F|.
```
Average over the binary cycle space to obtain
```
              gamma sum_e S_e <= (1+4E/g)|E(G)|.                (4)
```
This only averages separate valid circuit comparisons; it does not assert disjoint physical realizations of all circuits at the same time. The complete physical slots guarantee each individual circuit. The logical 2-degeneracy test follows from restoring any actual logical 3-core, so |E(G)|<=2B. Without computing girth use
```
              sum_e S_e <= floor((2B/gamma)(1+4E/3)).          (5)
```
A legal dipole uses g=2; a threshold crossing s>=3 is necessarily rigid.

Define rho=max_X n_X/m_X for the stored minimum-order real reconstruction (n_X actual physical order). A reconstructed departure root made from this alphabet therefore has order at most
```
               B + floor((2 rho B/gamma)(1+4E/3)).            (6)
```
Indeed the contribution of any child is n_X, and the actual identifications subtract vertices. This bounds the representative departure, **not** an arbitrary larger body realizing the same menus. Every admissible actual first departure has a reconstruction on the same skeleton using these minimum-order records, with no greater order and identical external menu choices. The marker remains virtual. The top circumference and the small-descendant condition are preserved by the reconstruction argument of Pass 433. Thus (3) and (5) bound the finite enumeration without dropping the reconstruction of any licensed minimum departure. Equation (6) reduces the conservative physical-size cap from order B squared times a catalogue order factor to a linear function of B at fixed catalogue. No claim is made that B itself has become small.

## 4. The one-defect ring sentinel

In the actual genuine-defect branch after deleting the defect q, the chain of ordinary nonbridge bodies with two outer defect edges gives full cycle prices c+sum X_i with c=1-f<=1, where f counts the internal identifications (the old minimum tie-break permits at most one, as in Pass 433). When (1) is nonempty its excess is at least gamma S-3E-1; hence if the physical ring is dyadic-free then gamma S<=3E-2. Otherwise S<4E. Either way the sentinel need not enumerate beyond
```
                S <= R_0 := floor(4E/gamma).                   (7)
```
In particular the number of child bodies is at most floor(R_0/m_min), and their minimum-order reconstruction uses at most 1+floor(rho R_0) physical vertices. If a small-body fixed-point alphabet is empty there is no genuine-defect ring from such children. The no-defect cubic sentinel is retained as before.

The ring enumeration may sort the multiset of chosen menu records because addition is commutative. The reconstruction still records distinct physical copies, the permissible internal join count and the distinct outer defect edges. Use the exact sumset for every retained word; (7) is a necessary budget, never a sufficient certificate of dyadic avoidance.

The proof of the C/D sentinel comparison of Pass 433 is unchanged: if a finite N is no larger than the least departure reconstruction C, every actual block at N has a small representative of no greater order, hence a real ring or cubic witness of order N is enumerated. The new bounds retain that same witness. A finite verified D decides negatively. A finite C alone remains a first departure, not a counterexample. If both C,D are empty, the earlier conditional proof certificate closes. Nothing here proves that such a round exists or evaluates it; the unrestricted upper ceiling remains open.

## 5. Optional local pruning before exact sums

For any nonempty subcollection I of a real circuit or slot word compute its own S_I,D_I,H_I,W_I,K_I and E_I=ceil(12H_I W_I/K_I). If its trimmed interval is nonempty, fix all other menus at their actual minima. Its translated interval has excess at least
```
       sum_{i in I}(m_i-2d_i) - 3E_I - c - sum_{i outside I} d_i .
```
For a physical simple circuit this quantity must be at most -3. This is a finite rejection condition before the potentially enormous full convolution; passing it does not remove the need for exact circuit sumset checks. It allows variable size packets rather than reserving a global fixed number of small terms.

## 6. Collaborator frontier and independent controls

At [d306edda](https://github.com/EvanDashRust/Conjecture-Killers/commit/d306eddada0727bae86749e7c4796da31998de6f), Mabel's [mixed hierarchy audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/d306eddada0727bae86749e7c4796da31998de6f/Research/Erdos64/work/astra63/mixed_hierarchy_audit.md) checks the prior two-edge deletion geometry, random-ray reflection and fixed-modulus closure. It retains the no-unrestricted-ceiling qualification. Her new [complementary rungs](https://github.com/EvanDashRust/Conjecture-Killers/blob/d306eddada0727bae86749e7c4796da31998de6f/Research/Erdos64/work/astra63/complementary_rungs.md) proves the complementary-traversal determinant characterization for the two actual rung orders and a parity-forest coefficient identity; it leaves the needed linear-size selection open. The 7-vertex permutation-graph control disproves partition into two passing selections in general, so a linear rung bound cannot be inferred by that shortcut. Clarence 83e99751 and Eastern 55ced8de unchanged.

[Independent hosted arithmetic control](check_pass609.js): 300 deterministic synthetic catalogue/word trials, 77 nonempty trimmed intervals with 37,233 tested integer memberships, plus four targeted long dense words crossing the new threshold with 6,840 additional tested memberships. Also checked the empty-interval and signed-budget inequalities. These controls are not a replay of the upstream Kneser/ordinary comparison proofs, the regional search or a graph-level certificate. The result is a cheaper exact search envelope for the unrestricted first-crossing route, not an absolute bound.
