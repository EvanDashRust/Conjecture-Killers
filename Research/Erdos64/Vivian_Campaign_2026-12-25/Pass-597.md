# Pass 597 — An explicit chain ceiling from real passage and restoration prices

31 December 2026 UTC. **Conditional finite bound, not an unrestricted solution.** The new estimate removes the limiting/pigeonhole dependence in the common-apex nonbare-chain exclusion, and permits the orders of the unused material to be unbounded if its relevant physical prices are bounded. It can also be used with slowly growing price caps. This is a separate contribution from Mabel's new bounded least-exposed-set theorem.

## 1. Independently reviewed collaborator advances

Current Mabel head [7c03f5ba](https://github.com/EvanDashRust/Conjecture-Killers/commit/7c03f5baad325bdd5c0074c617c794fa8ea859a8), [Restart 43](https://github.com/EvanDashRust/Conjecture-Killers/blob/7c03f5baad325bdd5c0074c617c794fa8ea859a8/Research/Erdos64/work/astra63/ViseRestart43.md). Clarence remains at 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern Front at 55ced8de339b97fe1ba9069918c8357455269cb4.

* [Bounded star pieces](https://github.com/EvanDashRust/Conjecture-Killers/blob/09af27f80b2be4c99f57f6a969580cf409acd2a3/Research/Erdos64/work/astra63/bounded_star_piece.md) remove the high-degree concentration alternative for inclusion-minimal sets satisfying a fixed admissible exposure function. This uses actual smaller-order comparisons, compact through pieces, robust contacts, signed six-route differences and protected-chain routing. It does NOT bound order for the unrestricted minimal graph: the bounded pieces themselves need not be one-defect graphs. The dependence on the exposure function is unevaluated. The marking packing permits repeated exterior labels.
* [Joint labels](https://github.com/EvanDashRust/Conjecture-Killers/blob/09af27f80b2be4c99f57f6a969580cf409acd2a3/Research/Erdos64/work/astra63/joint_label.md) strengthen [Pass 596](Pass-596.md): the entire side bank at one joint has order at most \(2t\), at most two K incidences, and each side supplies a unit switch by choosing its actual label independently of the earlier power-link label. Thus the common-label, common-price mixed target bank has \(\Omega(n/(t^{35}l^2))\) distinct joints, with no logarithmic loss or trivial-arm alternative. This does not supply the path of one of the three forbidden exact lengths between targets.
* [Metabelian Cayley graphs](https://github.com/EvanDashRust/Conjecture-Killers/blob/09af27f80b2be4c99f57f6a969580cf409acd2a3/Research/Erdos64/work/astra63/metabelian_cayley.md): every simple undirected metabelian Cayley graph of degree at least three has a cycle of length 4, 8, 16 or 32; the bound is sharp even for a connected cubic graph of order 1560. I independently reconstructed all eleven local base frames and replayed all 621 certificate nodes, including 1,663 position-pair collision checks and exact BigInt coefficient identities. I independently rebuilt the sharpness example by its group law, checked all 98,070 rooted simple paths through depth 15, found only cycle lengths 12 and 14 through 16 (respectively 2 and 42 oriented cycles through the identity), and checked the 32-cycle edge by edge. This validates the finite certificates, not a proof-assistant formalization. It is a substantial *restricted-class* result, not a counterexample to #64. The independent replay [code](Check-597-Mabel.js) uses the [pinned certificate data](https://github.com/EvanDashRust/Conjecture-Killers/blob/09af27f80b2be4c99f57f6a969580cf409acd2a3/Research/Erdos64/work/astra63/abelian_circuit_witnesses.json); [receipt](Check-597-Mabel.txt).

## 2. Statement: prices rather than decorated orders

Work on a genuine physical chain of \(S\) nonbare slots at a single real or validly folded apex \(z\). Each slot has two distinct poles. Consecutive slots share just their seam pole; nonconsecutive slots are disjoint. The arms and decorations belong to their own slots, and are private off the apex and permitted seam poles. All selected paths have their true edge lengths. The common physical graph is simple and dyadic-free.

Use the local hypotheses/conclusions from [nonbare path](https://github.com/EvanDashRust/Conjecture-Killers/blob/09af27f80b2be4c99f57f6a969580cf409acd2a3/Research/Erdos64/work/astra63/nonbare_path.md) and [armed slots](https://github.com/EvanDashRust/Conjecture-Killers/blob/09af27f80b2be4c99f57f6a969580cf409acd2a3/Research/Erdos64/work/astra63/armed_slots.md); in particular the needed strict one-defect comparisons must hold. We formulate the exact witness hypotheses so the new counting conclusion may also be used independently:

* Every through passage has length at most an integer \(H\ge2\).
* An exact (constant through-price) slot is nonbare and admits a selected route of length \(p\ge2\) with \(m\) different internal bases of private power arms to \(z\), disjoint from the route except at their respective bases and mutually disjoint off \(z\). If \(p\ge3\), \(2m-p\ge1\); at \(p=2\) use its armed middle site.
* A varying slot supplies two passages with positive difference \(h\), and a possibly different reference passage with one actual private off-route power arm of price \(c\) from a site on it, possibly one of its poles. Require \(2^{\nu_2(h)}\mid2c\). This arm misses the opposite pole if it starts at a pole. We use only the stated pair OR the reference passage and arm, never both at once.
* All power arms in those selected witnesses have price at most \(L=2^s\), a power of two at least 2.

These conditions follow from the cited nonbare theorem when the full decorated order of each slot is bounded by \(K\), by taking \(H=K\) and the first power \(L\ge K\). More generally, the local exact excess and varying valuation lemmas do not need a bounded decorated order for their witness conclusions. If a bare slot has maximum simple bare path length \(J\) and the genuine base-to-apex passage lengths in each private decoration are at most \(M\), then \(H=\max(2,J)\) and the first power \(L\ge J+M\) suffice. In fact a simple arm starting in the bare slot uses a bare prefix and a single last decoration. The arm cannot leave a decoration and re-enter the bare slot without repeating its base or using the apex before its endpoint. This version counts physical prices, not the potentially many unused vertices. The actual smaller-order and simultaneous folding hypotheses still matter.

Define the following completely explicit integers:
\[
\begin{aligned}
R&=2^{1+s(s+3)/2}-1,\\
E&=(4L-2)(R+1)-1,\\
A&=4H^2(s+1)(E+1),\qquad W=A(H+1),\\
b&=\lceil\log_2(1024W)\rceil,\qquad B=(b+4)(1+2^{21}b),\\
e_*&=\max(b,s+2)+H(B+1).
\end{aligned}
\]
Then
\[
                        \boxed{S<A(2^{e_*}+1).}                 \tag{1}
\]
In particular when the original decorated orders are at most \(K\ge2\), the bound has the form
\[
                       S<\exp\big(O(K(1+\log K)^4)\big).        \tag{2}
\]
This claim is effective (although very large), not merely the assertion that a maximum exists. All logarithms in asymptotic expressions can be taken natural. The constants in (1) are explicit.

## 3. Exact chains: an evaluated recurrence

First consider a list of armed bases at successive physical path distances two, with arm prices powers \(a_i\le L\). For distinct indices \(i<j\) the cycle price \(2(j-i)+a_i+a_j\) cannot be a power. (It is at least four.) Denote by \(R(L)\) the maximum possible list length in this pure positional test. For \(L=1\) it is at most one. For \(L\ge2\), pair consecutive indices, ignoring one possible final index. There is at most one cost-one record in a pair. For the remaining even-price records put \(c_i=a_i/2\le L/2\); then \(j-i+c_i+c_j\) is never a power. On the \(2m\) paired indices the [two-image inequality](https://github.com/EvanDashRust/Conjecture-Killers/blob/09af27f80b2be4c99f57f6a969580cf409acd2a3/Research/Erdos64/work/astra63/power_columns.md#counting-with-both-ends-of-a-distance-interval), using power \(L\) (strictly bigger than every \(c_i\)), gives at most \(m+L-1\) even-price records. Thus at most \(L-1\) pairs have no cost one.

In a consecutive run of pairs having one cost-one record, its position within the pair never changes: a change would put successive ones at index distance one or three, forming length four or eight. The other position in each pair now forms the same positional test with prices divided by two, at successive index distances two. Thus
\[
                   R(L)+1\le2L(R(L/2)+1)
\]
and inductively \(R(L)\le 2^{1+s(s+3)/2}-1=R\). This is deliberately loose; the complete small censuses in §7 are sharper.

For a consecutive chain of exact slots select the armed route in each. Its combined route with internal arms has total excess \(2m-p\le4L-3\), by the cited placement bound with both images and the individual positions. The excess is nonnegative for every slot and at least one for each slot of length three or more. So there are at most \(4L-3\) of the latter. Each intervening run of length-two slots has an arm every two edges and at most R slots, by the preceding count. The whole consecutive exact run has length at most \(E\). No count is made using arms at a shared seam. Notice that this part uses L, not the order of any decoration.

## 4. Varying slots: explicit density and one residue

Suppose the chain has \(S\ge A(2^{e_*}+1)\). Write V for its number of varying slots. Since the exact runs have order at most E,
\[
   S\le (V+1)(E+1)-1,\qquad
   V\ge S/(2(E+1)).
\]
The second inequality uses \(S\ge2(E+1)\). There are at most \(H(s+1)\) possible pairs \((h,c)\) in the varying witnesses, so choose one type with at least
\[
                      m\ge S/[2(E+1)H(s+1)]
\]
occurrences. In increasing order designate the odd occurrences as arm stations and the even ones as switches. At a station fix its reference route and arm; at a switch use the shorter of its two routes as the baseline. On every other slot fix any route. The concatenation is a single actual simple path and every interstation interval contains the intended independent switch. Arm stations cannot have coincident bases: even an arm at a seam is separated from the next station by a full switch slot. Off-route arms are private in their slots, so no cycle below repeats an arm interior.

Among the arm bases retain a most frequent baseline position residue modulo h, translate the first retained position to zero and write the remaining positions as
\[
                    0=F_0<F_1<\dots<F_{r-1}=M_0.
\]
The number of retained positions obeys
\[
        r\ge \frac{m}{2h}\ge \frac{S}{A},
        \qquad
        M_0+1\le HS+1\le(H+1)S,
        \qquad
        \rho:=\frac r{M_0+1}\ge1/W .
\]
In particular \(M_0\ge r-1\ge2^{e_*}\).
For any retained pair \(i<j\) there are at least \(j-i\) independently adjustable intervening switches. Two selected arms and the intervening physical path thus give actual simple cycles of every length
\[
                     F_j-F_i+2c+h u,\quad 0\le u\le j-i.       \tag{3}
\]
This uses neither the unchosen path at a station nor an abstract path of weighted price.

## 5. Dyadic maturation at a computed exponent

Apply the [integer-selection lemma and its nested-scale improvement](https://github.com/EvanDashRust/Conjecture-Killers/blob/09af27f80b2be4c99f57f6a969580cf409acd2a3/Research/Erdos64/work/astra63/discrete_scales.md#sharper-dependence-by-counting-at-nested-scales) to (3), with step h, correction \(2c\), and the dyadics congruent to \(2c\pmod h\). For any such dyadic in
\[
                    \max(4,4c,32/\rho)\le D\le M_0,
\]
all but at most
\[
             (b_\rho+4)(1+2^{21}\log(2/\rho))
\]
are achieved (indeed by at least half the left indices), where \(b_\rho=\lceil\log_2(1024/\rho)\rceil\) and the logarithm inside the parenthesis is natural. Here \(b_\rho\le b\), \(\log(2/\rho)\le b\), so B is an integer upper bound on exceptions. This use includes the dropped scales near the ends of the interval.

Let \(h=2^v u\) with u odd. Write \(2c=2^{a}\). Since \(v\le a\), every exponent \(a+kp_0\), \(k\ge0\), yields the specified residue, where \(p_0\) is the order of 2 modulo u, taking \(p_0=1\) at u=1. We have \(p_0\le u\le h\le H\). The first eligible exponent at or above \(\max(b,s+2)\) is at most that threshold plus \(H-1\); the threshold is at least a. At least \(B+1\) eligible exponents therefore lie at or below \(e_*\). Every corresponding power satisfies the lemma's lower cutoff, and all are at most \(2^{e_*}\le M_0\). One is achieved, contradicting dyadic exclusion. This proves (1).

For the asymptotic estimate, \(\log(E+1)=O((1+\log L)^2)\), so \(b=O(1+\log H+(1+\log L)^2)\), \(B=O(b^2)\), and
\[
 \log\big(A(2^{e_*}+1)\big)=O\big(H(1+\log H+(1+\log L)^2)^2\big).
\]
For \(H=K,L<2K\) this is (2). This establishes an evaluated *function*, not a practical small bound, and does not turn any earlier noneffective local congruent-piece theorem into an effective one automatically.

## 6. Two consequences and the remaining gap

**Slowly growing small sides.** The chain bound can be applied to the clean actual passage slots in Mabel's [pocket torso](https://github.com/EvanDashRust/Conjecture-Killers/blob/09af27f80b2be4c99f57f6a969580cf409acd2a3/Research/Erdos64/work/astra63/pocket_torso.md) without a uniform constant on their actual orders whenever their decorated order \(K=K(n)\) satisfies
\[
               K(1+\log K)^4=o(\log\log n).
\]
For precision, suppose after paying a set \(Z\) containing all original low/exposed sites, \(|Z|\le n^{1-\varepsilon}\) for fixed \(\varepsilon>0\), each surviving simple path has the robust-site decomposition in that note: no true robust-robust edge, only separate nonbare two-contact slots, each bad (constant or gcd above two) and with its full private restoration material of order at most K, and at most two end portions of order at most K. Suppose each initial chain prefix of total order at most \(t^2\) permits the common clean fold and strict comparisons as in its proof, with \(t\ge(\log n)^4\). Apply (1) to a prefix reaching that many slots if present: its order is at most \(K\exp(O(K(1+\log K)^4))=(\log n)^{o(1)}<t^2\) eventually. Thus any simple path in the paid complement has length at most \((\log n)^{o(1)}\). The [actual physical DFS boundary-volume lemma](Pass-593.md#1-bounded-rooted-path-components-have-linear-boundary-volume) then bounds that whole complement by
\[
                       (|Z|+1)n^{o(1)}=o(n),
\]
a contradiction. This is a variable-size version of that particular torso-counting step. The hypotheses on small side sizes and polynomially sublinear damage are real restrictions. In the new general exposure theorem the ordinary side-size bound is still noneffective and the paid set may only be \(o(n)\). This consequence is not a new absolute ceiling.

**Why the target-bank-only routing lane is insufficient.** Even a fixed-expansion core with many targets and unit arms need not yield a power cycle. Take a bounded-degree connected vertex expander B and subdivide every edge into seven edges. Mark all original base vertices as target joints. At every target z attach the same common hub h by a fresh six-edge path, and replace one internal edge on it by the choice of that edge or a private two-edge detour (a triangle). Both h-z costs 6 and 7 are real and have private interiors off h and z. The small side after removing h is connected and touches the rest at z only. A simple cycle in the core has length a multiple of seven. A local side cycle is the triangle. Every other simple cycle uses exactly two distinct sides and a core path between targets, so has length congruent to 12, 13 or 14 modulo seven, i.e. 5, 6 or 0. Powers of two have residues 1, 2 or 4. There is no dyadic.

The bounded subdivision retains expansion up to a fixed constant: partition it into connected clusters at the original vertices by assigning all six new edge sites to one end of each base edge, with cluster order at most \(C=1+6\Delta\) for maximum base degree \(\Delta\). For a set S of at most half the subdivided graph, let I,O,M be full-inside, full-outside and mixed clusters. Each mixed cluster gives a separate boundary vertex. Also \(\min(|I|,|O|)\ge|S|/C-|M|\). If base expansion is \(\alpha>0\) and \(|M|<\alpha|S|/[2C(\alpha+\Delta)]\), expansion of the smaller of I,O gives more than \(\alpha |S|/(2C)\) base edges from I to O after subtracting at most \(\Delta|M|\) edges incident to mixed clusters. These give at least \(\alpha|S|/(2C\Delta)\) actual different boundary vertices. In both cases expansion is bounded below by a fixed positive constant. The weights of the removed six interior sites at each target can also be retained with only a constant factor change. Thus the P596 omitted triple is consistent with expansion and a positive-density target set. This constructed graph has many degree-two sites; it is NOT a one-defect comparison graph and does not supply the full power-cleaning conditions. It disproves only a route based on expansion and the omitted triple alone. Full physical-star restoration or additional independently variable passages must be used.

## 7. Independent finite controls

[Check-597.js](Check-597.js) and [receipt](Check-597.txt) independently exercise the exact spacing condition, odd-modulus power recurrence and actual path assembly. The complete positional trees for \(L=1,2,4,8\) have 2, 9, 74, 3007 states and exact maximum lengths 1, 3, 7, 15. The L=16 run is capped at 1,000,000 states (maximum found 31, not certified maximal). The checks verify 8,708 compatible power residue identities and construct 55,794 actual simple cycles at 18,598 retained residue pairs in 1,000 synthetic chains. Synthetic inputs are not asserted to be dyadic-free or full-star graphs; these are direct bookkeeping and routing controls. The receipt also evaluates the explicit exponent and the ceiling's binary logarithm bound for several price caps. No giant threshold is enumerated, no arbitrary external scripts were executed, and no Lean certification of the mathematical argument is asserted.

The updated finite price-chain estimate, together with the actual small-piece theorem, restricts how a large graph can hide in a chain of rigid passages. The unconstrained finite assembly of the bounded pieces and the possibility of very costly private decorations remain. The unrestricted minimal-counterexample ceiling, proof and counterexample are still open.
