# Pass 306 — Odd-core spectrum, a conditional circumference ceiling, and weighted induced forests

27 December 2026 UTC. **Two finite written results, independently tested.** The first gives a computable conditional vertex ceiling in the cubic 3-connected case, valid without a growing-order license. The second gives a spectrum-tailored finite forest certificate, with a linear packing consequence under the same spectral bound. The maximum odd core is not bounded at an unrestricted minimum; no universal ceiling or solution is asserted.

## 1. Odd cores of lengths and the one-edge theta budget

For a positive integer l, define its odd core o(l)=l/2^{v_2(l)}. Let B be an odd-core cap: every simple cycle C in a finite simple graph satisfies o(|C|)<=B. All lengths are ordinary physical edge lengths, not quotient lengths. Take B>=1 integer and put
\[
                         K=4B(B+1).
\]

**Theta lemma.** Suppose a genuine theta consists of three internally disjoint distinct paths with common endpoints and lengths a,b,c>0. If a is specified and a cycle has length greater than aK, then b=a or c=a. In particular if a=1, every cycle of this theta has length at most K, because two length-one parallel paths are impossible in a simple graph.

Write x=a+b, y=a+c, z=b+c. Each is a simple cycle length, and x+y-z=2a. If M=max(x,y,z)>4aB(B+1), the two largest of x,y,z are at least M/2 (by their triangle inequalities). Their respective powers of two dividing them are at least M/(2B); hence both are divisible by a common power of two p exceeding 2a(B+1). The remaining length u is congruent to 2a or -2a modulo p. Since p>2a, v_2(u)=v_2(2a), so u<=B 2^{v_2(2a)}<=2aB. If the two large lengths are x,y, their sum equals 2a+z, a positive number less than p although divisible by p: impossible. Otherwise their difference is 2a-u, of absolute value less than p; it must be zero. Thus the other positive-sign length is 2a, giving b=a or c=a. This proves the theta lemma. The equality exception is genuine when a>=2: take equal arms a,a and a long arm 2^j-a; the cycles are 2a and two copies of 2^j, with bounded odd cores and arbitrarily large circumference. These controls have bivalent sites.

## 2. A three-detour argument gives a cubic-in-B circumference bound

**Theorem.** In a finite simple 3-connected graph with cycle odd-core cap B,
\[
                   \boxed{\operatorname{circ}(G)\le 4B(B+1)^2.}
\]
The conclusion holds for any cycle having a chord, or having a vertex u with a neighbor v outside the cycle and an exterior 3-fan from v to three distinct cycle vertices including the actual edge vu. The 3-connectivity assumption supplies this last alternative at every induced cycle.

Proof. If a cycle C has a chord, the chord and two cycle arcs form a theta with a length-one arm. The preceding lemma gives |C|<=K.

Otherwise C is induced. Choose any vertex u of C and a neighbor v outside it; 3-connectivity ensures degree at least three. In G-u, which is 2-connected, the two-fan form of Menger gives two internally disjoint paths from v to distinct sites x,y of C-u, trimmed at first hits of that path. Together with the edge vu they give the required exterior 3-fan. In cyclic order u,x,y, denote the three arc lengths by alpha (u to x), gamma (x to y), beta (y to u). Denote the two nontrivial exterior fan-leg lengths by p (v to x) and q (v to y).
  
The paths from v to u consisting of the edge vu, the fan-leg p followed by arc alpha, and the fan-leg q followed by arc beta form a theta with unit arm. Thus all three associated cycle lengths are at most K:
\[
        1+p+\alpha\le K,\qquad 1+q+\beta\le K,\qquad
        p+q+\alpha+\beta\le K .
\]
Let L=alpha+beta+gamma be the original cycle length. There are three actual simple detour cycles:
* replace arc alpha by u-v-x, of length 1+p;
* replace arc beta by u-v-y, of length 1+q;
* replace the entire arc x-u-y by x-v-y, of length p+q.

Their lengths are L+delta_x,L+delta_y,L+delta_xy where
\[
   \delta_x=1+p-\alpha,\quad
   \delta_y=1+q-\beta,\quad
   \delta_{xy}=p+q-\alpha-\beta=\delta_x+\delta_y-2 .
\]
They are individual choices, do not share a repeated interior vertex, and are not being traversed simultaneously. All three differences have absolute value at most K. They cannot all vanish, by the displayed constant two. Choose a nonzero difference delta.

If L>(B+1)K, then L and L+delta are both greater than BK. Their odd cores are at most B, so both are divisible by a common power of two greater than K. Their nonzero difference with magnitude at most K cannot be divisible by that power. This contradiction proves the theorem. No assumption that C was a longest cycle was necessary.

**A conditional explicit order ceiling.** Any two vertices in a 2-connected graph lie on a common cycle. Therefore the diameter in this 3-connected class is at most
\[
                    L_B=2B(B+1)^2.
\]
For maximum degree three, the ball growth bound at radius L_B gives
\[
                \boxed{\,n\le 1+3(2^{L_B}-1)=3\cdot 2^{2B(B+1)^2}-2\, .}
\]
More generally for maximum degree Delta>=3, the bound is \(1+\Delta\sum_{j=0}^{L_B-1}(\Delta-1)^j\). For a 3-connected actual one-defect minimum of arbitrary degrees one can instead apply the existing [radius theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/80bf6c07b977fa7923f0cd2ef7284454fd1dd063/Research/Erdos64/work/astra63/radius_N.md) with a boundary consisting of one root and the possible bivalent. It yields an order bound depending on B, but its constants are unevaluated; this is not the explicit cubic formula.

In particular any growing family of 3-connected cubic counterexamples must have odd cores of actual cycle lengths diverging. Since 2B(B+1)^2<=8B^3, the maximum odd core obeys
\[
                  B\ge \bigl(\log_2((n+2)/3)/8\bigr)^{1/3}.
\]
This is a quantitative necessary condition and a finite conditional ceiling, not a bound on B in a hypothetical minimum. The theorem also gives a useful local obstruction in the non-3-connected branch: an induced cycle longer than (B+1)K has no exterior fan of the stated type, no matter the order or degrees of the fan's internal sites. This is strictly about actual cycles with the cap on all the detour cycles; it is not an assertion on slot-weighted cycles unless those costs and unit arms are physical.

## 3. Weighted induced-forest identity with root boundary

This is a separate finite result. It starts from the actual subcubic forest/path setup of [Mabel's induced forest](https://github.com/EvanDashRust/Conjecture-Killers/blob/80bf6c07b977fa7923f0cd2ef7284454fd1dd063/Research/Erdos64/work/astra63/induced_forest.md). It gives a direct vertex-tiling transfer, in contrast to the general full-edge path-series identity in [path series](https://github.com/EvanDashRust/Conjecture-Killers/blob/80bf6c07b977fa7923f0cd2ef7284454fd1dd063/Research/Erdos64/work/astra63/path_series.md).

Work over any commutative coefficient ring of characteristic two. Let G be simple subcubic and A an even set of vertices of degree at most two. Choose arbitrary weights w_r for **even** positive orders r>=2. Set
\[
               S(z)=z+\sum_{r\ {\rm even},\,r\ge2}w_r z^{r+1},
               \qquad C(z)=\frac{S(z)}{1+S(z)} .
\]
Consider configurations consisting of:
1. an induced forest G[I];
2. a cover of U=V(G)-I by disjoint simple paths of even orders r, each weighted w_r;
3. each terminal in A cap U is a path end and sends no link; every other path end sends one actual linking edge to I; each I-tree receives an even number of arrivals plus its cardinality in A.

The sum of their weights equals the following second sum: choose vertex-disjoint simple cycles and simple paths pairing **all** of A (no other ends), weight each cycle of length l by C_l and each root-to-root path of length l by C_{l+2}. Empty choices are counted where allowed. No path may internally contain a root in A, since every such root is used as an end. Unmarked vertices of degree two may be internal. There is no spanning condition on the second side.

**Proof of the transfer.** For fixed I and the paths on U and their selected links, count edge sets Q inside the whole G[I] whose odd boundary is given by the arrivals and A cap I. Temporarily allow any I, including cyclic induced subgraphs. The count is zero if an incompatible component has odd total, otherwise 2^{beta(G[I])}. In characteristic two it therefore reproduces exactly the induced forest/arrival rule. Form the union of the chosen U-paths, links and Q. At every vertex outside A its degree is even; at A it is odd. By subcubic degree and the degree<=2 condition on A the union splits uniquely into vertex-disjoint simple cycles and root-to-root paths. Every vertex outside the union is in I. Conversely mark any union component's vertices as belonging to I or to consecutive blocks of U corresponding to the selected even-order outside paths. Consecutive U blocks must be separated by at least one I vertex, because each nonterminal path end sends its link to I. This marking gives exactly the prior Q, links and U-paths; missing edges of the induced graph are harmless since Q was temporarily summed without a forest restriction.

On a fixed cycle mark its vertices in their actual cyclic order. Each block in the resulting cyclic tiling is either one I vertex or a whole U path of order r followed by one I vertex. Its block generating series is S. Fix one reference vertex and one direction to count placements without orienting any physical cycle or path: the block covering that vertex at length j offers j positions and the other blocks form an ordinary composition. Thus the weight series is zS'/(1+S). Every block length is odd, so zS'=S in characteristic two and the weight is C. On a fixed root-to-root path of l edges, count the same blocks in linear order, followed by one optional last U block, its last end being the terminal. This admits a full U path covering both terminals, as required. The vertex-count series is
\[
      \frac{1+\sum_r w_r z^r}{1+S}=\frac{C}{z}.
\]
Its coefficient at l+1 is C_{l+2}. Multiplying over the disjoint union components proves the theorem. There is no division by cycle length (important for even lengths).

For \(T(z)=\sum_{j\ge0}z^{2^j}\), taking C=T gives S=T/(1+T)=T^2/z, precisely the original orders 2,6,14,... and the target root path lengths 2^j-2. The freedom in this induced-forest version is explicit:
\[
             C_1=1,\qquad C_{2j}=C_j^2\quad(j\ge1).
\]
Indeed the differential relation zC'=C+C^2 is equivalent to this recurrence. Conversely that relation makes S=C/(1+C) satisfy zS'=S, so S is supported on odd lengths with coefficient one at z. The coefficients of C at odd lengths other than one are arbitrary.

## 4. Spectrum-tailored certificates and a bounded path packing

Suppose G is dyadic-free and A is empty. Define the finite set B_odd of odd cores of its actual simple cycle lengths. It does not contain one. Over F2 choose S recursively so that C_s=0 at every odd s in B_odd, and S_s=0 at every odd s>1 **outside** B_odd. This is feasible: the equation C(1+S)=S determines C_s from S_s and earlier coefficients with coefficient one on S_s. At each observed s set S_s to the needed value; at every absent s set S_s to zero. Even S coefficients are zero. The recurrence C_{2j}=C_j^2 then makes C_l zero for every length of an actual cycle. Therefore the entire cycle-side sum of the identity is just the empty choice, of weight one. It follows that there is an **odd number** of induced-forest configurations whose outside paths have only orders
\[
                \{s-1:\ s\in B_{\rm odd},\ S_s=1\}.
\]
This is a spectrum-adapted choice, not a claim that each path in the standard dyadic alphabet has such an order. It also holds with any known superset of the non-dyadic odd cores used in the recursion. Coefficient choices for absent odd cores can alternatively be prescribed arbitrarily while retaining the identity; the recursion adjusts the observed ones.

If the odd cores are bounded by B, these configurations use only bounded paths of even order at most B-1. Moreover in a **cubic** graph choose a path system and I among the odd surviving link counts. The exact link-choice forest argument of [endpoint forest](https://github.com/EvanDashRust/Conjecture-Killers/blob/80bf6c07b977fa7923f0cd2ef7284454fd1dd063/Research/Erdos64/work/astra63/endpoint_forest.md) applies without change, because each selected path has even order, has two endpoints, and internal sites have at most one I-neighbor. In particular if i=|I|, c is the number of its components, h the number of two-choice endpoints, x the number of U sites without I neighbors, then
\[
             |U|-x+h=i+2c,\qquad h\le c-1,\qquad
             |U|\ge i+c+1+x.
\]
For a nonempty cyclic graph I is nonempty. Thus |U|>n/2 and the number of independently disjoint bounded outside paths is at least |U|/(B-1)>n/[2(B-1)]. These are actual physical paths with chosen links, not all simple cycles; their interiors are disjoint but their I endpoints and returns may interact. For B=1 the spectral case has no cycles at all and the cubic hypothesis is impossible. This bounded packing supplies a complementary structural consequence to the circumference theorem in the remaining subcubic branch.

For two specified roots, if the odd core of every non-dyadic shifted terminal length l+2 is also put in the set on which C_s is zero, the root-path side becomes exactly the parity of dyadic-minus-two terminal paths, when dyadic cycles are absent. Thus an odd tailored forest count is an exact certificate for the terminal target with the adapted alphabet. Without such oddness no target is claimed.

## 5. Joint parity of selected odd cycles

A distinct useful specialization takes nilpotent independent weights x_s, x_s^2=0, for finitely many **distinct odd** s>=3, and
\[
                    C=T+\sum_s x_s z^s .
\]
The required squaring recurrence holds. Since the sum of the nilpotent terms has square zero,
\[
                    S=\frac{T}{1+T}+
                  \sum_s\frac{x_s z^s}{(1+T)^2}
                     =\frac{T}{1+T}+\sum_s x_s z^{s-2}T^2 .
\]
Thus each marker x_s can occur on an outside path of order \(s-3+2^j\), j>=1; an unmarked outside path keeps the standard order 2^k-2. A path cannot carry two markers in this expression. In a dyadic-free subcubic graph, A empty, taking coefficient \(\prod_s x_s\) proves:
  
**The parity of vertex-disjoint families containing one actual cycle of each of the chosen distinct odd lengths equals the parity of forest configurations with one distinctly marked outside path of the above shifted order per length and all other outside paths ordinary.**

For prescribed roots, a marker can instead be used on a root path of length s-2 on the cycle/route side, while unmarked roots use dyadic-minus-two lengths. This is simultaneous disjointness information, not a product of marginal path counts. Distinctness of the odd lengths matters; simply repeating the same length with multiple independent labels would introduce factorial cancellations. These identities are finite parity tests, not a claim of existence from an even count or an independently completed proof of #64.

## 6. Reproduction and scope

[Weighted forest controls](Pass306ForestControl.js) enumerate the two sides independently using actual paths, cycles, forest/tree parity and the nilpotent three-marker coefficient algebra. The [receipt](Pass306ForestControl.json) covers 2,812 subcubic graphs, 6,236 weighted boundary tests and 6,236 joint-marker tests, 1,443 dyadic-free spectral tailoring tests (783 cyclic), 939 tailored root tests and 11,544 independent joint-odd-cycle coefficient tests. These sample graphs may be degree-relaxed or contain dyadic cycles. No cubic counterexample was produced.

[Odd-core theta controls](Pass306ThetaControl.js), [receipt](Pass306ThetaControl.json): 277,652 arithmetic theta triples, 1,276 over-budget equal-arm cases, 150,384 three-detour fan length checks and 448 equal-arm examples. No over-budget simple one-edge theta occurs. These checks stress the arithmetic with large integer ratios; the graph proof is the actual fan and detour construction above.

At start the collaborator heads were unchanged: [Mabel 80bf6c0](https://github.com/EvanDashRust/Conjecture-Killers/tree/80bf6c07b977fa7923f0cd2ef7284454fd1dd063/Research/Erdos64/work/astra63), [Eastern 9bda541](https://github.com/EvanDashRust/Conjecture-Killers/tree/9bda541e1b31726c7ee7cc3f1944d9b19b0d6c78/Research/Erdos64/work/eastern_front) and [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence). In particular Mabel's rank rigidity extends Pass 304 and fixes orientation at equality; the relative gate is still conditional. The unrestricted floor remains 40, right written ceiling 327/175 with finite saving 35, complete Lean 17/9 with finite saving 23. The new ceiling above is only for a bounded odd cycle-core spectrum; **an a priori uniform B for actual minima remains to be established**. Neither the 5,621 qualifying-core alternative nor this spectrum-dependent bound is an unrestricted ceiling.

Late Eastern check [65361bb](https://github.com/EvanDashRust/Conjecture-Killers/tree/65361bbc6f729bf2d18dea6a34692f80f478cf40/Research/Erdos64/work/eastern_front): ShortDeficits gives written 38e+6<=71n (71/38, improvement 1/6650 from 327/175), complete Lean remains 9e+23<=17n. The new variable-length phase reports 6N<=t-1 for N>0 seventeen-site groups and virtual-star budgets F>=N+2, B>=2N+2; these are distinct incidence constraints, not a ceiling. Both previous and new finite-offset written inequalities should be retained; neither dominates all finite orders. Other collaborator heads unchanged.

## 7. An uncapped exact two-contact menu

The same exterior fan has an additional price fact that does **not** assume an odd-core cap. Between the opposite contacts x,y there are four actual simple routes through the surrounding tripod and u:
\[
     \alpha+\beta,\quad p+q,\quad p+1+\beta,\quad \alpha+1+q .
\]
Here the two mixed turns use the actual unit edge uv, once each, in separate alternatives. Differences from the first price are precisely the three detours in Section 2, with their relation delta_xy=delta_x+delta_y-2. Thus the gcd of all differences divides two, and it is nonzero. The maximum minus minimum is at most the largest of the pairwise price differences, bounded by the total size of these five actual branches. This supplies an unweighted translated gcd-one-or-two menu at the two opposite contacts in **every** such physical fan, even where the odd core is large. It does not prove the all-pairs property required for the existing carrier criterion (other terminal pairs can have different gcds), or simultaneously traversable arbitrary pairs. Extracting this specified pair with independent external accesses is a separate target.
