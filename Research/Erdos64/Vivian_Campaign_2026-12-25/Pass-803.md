# Pass 803 — all-scale two-connector countercontrol and the sibling-cycle obstruction

**Status: analytic local theorems and explicit countercontrol; #64 remains open.** Following Pass 796's power-plus-one common-resource law and Pass 802's distributed triple-congestion obstruction, we ask whether *pairwise* long-merger restrictions alone can force enough outward branching at all scales. The answer for a natural bank of exclusive two-parent records is no: at every non-power jump except power-plus-one we can realize a perfect one-record-per-parent matching satisfying all single- and double-connector dyadic tests. Its actual four-connector cycles expose precisely the missing interaction. A more general sibling-cycle theorem then rules out affine perfect matchings at every scale and forces substantial nonlinear wiring (or genuine missing slots). Under the true-minimum all-scale input, near-saturated large disjoint banks must pay for many literal cycles.

## 1. Actual setup

Fix an anchor a with two outward exclusive branches of a shortest-path DAG, as in Pass 796. Choose actual parent trees within the two branches, embedded in full binary trees with root sites U_A,U_B at relative depth one. Consider merger records at relative depth h≥3 with one chosen exclusive parent on each side at depth h−1. Each record is a distinct actual target; its two chosen parent edges are a genuine length-two connector linking the two trees. For the following matching-bank arguments assume the chosen parents are distinct on each side across records. An actual parent can otherwise have up to two free outward incidences, so this is not asserted for every inward-incidence bank. The exclusive sides have disjoint physical sites.

The possible leaf labels at depth h−1 are binary strings of length L=h−2, bits indexed 1,…,L starting at the U root. For distinct labels x,x', the first differing bit i is the relative depth of their lowest common ancestor. A single connector with both a-to-parent arms closes a cycle of length 2h. For two records with distinct chosen parents on each side, the two tree paths and two connectors close a physical cycle of length
\[
 4h-2(d_A+d_B),
\]
where d_A,d_B are their respective parent-tree LCA depths. For any target here, the forbidden sum is 2q with
\[
 Q_h=\{h-p:\ p=2^j,\ j\ge1,\ p<h\}\subseteq[1,L].
\]
For h not a power of two, the single-connector cycle is not dyadic. The smallest forbidden center is 1 exactly at a power-plus-one jump.

## 2. A perfect pairwise countercontrol at every other jump

**Lemma.** If neither h nor h−1 is a power of two, the complete two-branch binary tree admits an explicit bijective matching of all \(2^{h-2}\) parent labels such that all single-connector and all two-connector cycles above avoid every power of two.

For each q in Q_h swap bit positions q−1 and q; leave all other coordinates unchanged. The swaps are disjoint, because successive centers differ by a power of two of size at least two, and q≥2 by the hypothesis. Denote the resulting bit permutation π. Match each full A label x with B label π(x) via a distinct two-edge connector. We have a one-record-per-parent bank of size \(2^{h-2}\).

For two distinct labels, take the first block (a singleton coordinate or one swapped adjacent pair) where they differ. If a singleton i, d_A=d_B=i and i is not in Q_h. If the pair q−1,q, d_A+d_B equals 2q−1 when just one bit differs, or 2q−2 when both differ. Neither is forbidden: the first is odd, and q−1 is not a forbidden center. This checks ALL pairs, not merely adjacent records or a sample of possible lengths. The single-connector lengths 2h are also allowed.

Each full binary parent tree and its connectors are literal physical graphs with actual shortest-parent routes. This only fills **one** of the two possible outward slots of each ordinary leaf; the merger sites and spare leaf slots need further full-star completion. It is not a dyadic-free counterexample, nor even avoidance of all cycles in this local graph. In particular it does not show that a full growth stall is possible. It proves that pairwise LCA-sum arithmetic alone cannot force the selected matching bank to be sublinear in the available parent pool at generic jumps.

**The four-connector failure is exact.** For any q∈Q_h, fix all bits but q−1 and q, and use the four possible two-bit labels. On side A pair the labels that agree at q−1, and on B after swapping pair those agreeing at the original q. In both trees these are two disjoint paths, with LCAs at depth q, and the two pairings differ. Their union with the four connectors is a single actual simple cycle of length
\[
 8+4\cdot 2(h-1-q)=8(h-q).
\]
Since h−q is a power of two, this is dyadic. Thus the exact full matching countercontrol is rejected by physical four-connector tests, at every forbidden scale. The pairwise law at power-plus-one remains valid and is not contradicted.

## 3. The sibling involutions capture arbitrary matching wiring

We now use only the last-bit siblings, without assuming the matching is a coordinate permutation. For distinct chosen records, join two record labels by an A-colored link if their A parents are actual siblings in the chosen tree, and by a B-colored link if their B parents are siblings there. These are two partial matchings on the record labels. They may have parallel links of different colors on the same pair. Count an isolated record as a path with one vertex.

Every component of their union is an alternating path or an even alternating cycle (including a doubled two-vertex cycle). If a component contains m records, its physical lift is:
- an actual simple path of length 4m−2 through all m connectors and m−1 actual two-edge sibling paths, or
- an actual simple cycle of length 4m through all m connectors and m sibling paths.

Indeed traverse a connector from one side to the other, then the corresponding sibling-parent-sibling route, then the next connector, and continue. Each sibling pair has its own actual parent, the two sides are disjoint, and all chosen connector targets and leaf parents are distinct. Therefore different component lifts are physically disjoint. Even a doubled two-label cycle lifts to a simple C8, not a parallel edge in the physical graph. The length formula for m=1 isolated record is two, as required.

In a dyadic-free graph every sibling cycle has even record order **not a power of two**. Its minimum record order is six, so the physical cycle has length at least 24 and is a multiple of eight but not a power of two. In particular the two partial involutions may never coincide on a selected sibling pair or commute on a fully present four-element orbit.

Let u_A count records whose A sibling parent is not in the bank, and u_B similarly. Both colors missing at an isolated record counts twice. The number of path components is exactly (u_A+u_B)/2: every path has two missing-color ends, and every cycle has none. This is an exact missing-sibling ledger, independent of h. It counts actual unpaired parents rather than guessed branching slots.

## 4. Affine wiring cannot fill a perfect bank

Suppose the chosen leaf-label matching agrees with any invertible affine map \(x\mapsto Ax+c\) over \(\mathbb F_2^L\) on the subset of records under consideration. Use e_L for the last unit coordinate. On A labels the A-sibling involution adds e_L, while the B-sibling involution adds v=A^{-1}e_L. In a complete affine matching these translations commute.

- If v=e_L, every two-element coset gives the doubled sibling cycle, hence a literal C8. A dyadic-free affine subbank contains at most one of its two labels per coset, at most half of all possible labels.
- If v≠e_L, every coset of their two-dimensional span consists of four labels, and when all four are present their alternating sibling square is a literal C16. A dyadic-free affine subbank contains at most three of four labels per coset, at most three quarters of all possible labels.

Hence a complete perfect bank cannot be affine at ANY height. The coordinate-swap countercontrol is a particular affine map with v≠e_L, so the last-scale C16 is unavoidable regardless of the other swaps. More generally, a valid complete perfect *arbitrary* matching must disagree with **every** invertible affine map on at least one quarter of all its labels (one half for an affine map preserving last-bit siblings). This is a genuine obstruction to simple systematic reconnection, but does not assume an arbitrary matching is affine. The conditional density caps apply to any actual matching subbank agreeing with that affine correspondence even when not all full tree leaves exist. They are not a cap on a bank with repeated chosen parents.

## 5. Macroscopic sibling bank: missing-parent or literal-cycle pressure

Let H be the actual true 2-connected minimum of order n≤2N in the same Mabel all-scale setting as Pass 798, with at most d≤1 low site. Take any collection of these matching banks whose physical sibling-component lifts are pairwise vertex-disjoint (including actual parent and target sites). This is an explicit disjointness hypothesis, not a claim for all anchors simultaneously. Write m for their total records, p=(u_A+u_B)/2 for total path components, and t for total cyclic components. Open each physical cycle by deleting one of its edges. The paths so obtained are actual vertex-disjoint paths in the one ambient 2connected block, covering at least 3m real sites (each record provides its distinct parents and target). Thus
\[
 3m\le C n\left((1+d+p+t)/n+1/N\right)^\delta.
\]
If m≥η n for a fixed η>0, then p+t≥c_\eta n−O(1). In particular if u_A+u_B=o(n), then t=Ω_\eta(n), and there are Ω_\eta(n) physically disjoint sibling cycles of bounded length (at least half of the t cyclic components have record count ≤2m/t). All avoid powers of two and have length divisible by eight, minimum 24. These are exact physical returns, a high-order short-cycle bank distinct from the low-density triangle-cell reasoning.

Consequently a macroscopic family of nearly sibling-saturated physical matching banks cannot evade the growth-versus-cycle-support alternative by uniform affine routing or by hiding all its reconnections in a handful of huge alternating components. To exploit this toward the unrestricted ceiling we still need either a real extraction of such disjoint banks from the distributed triple-restoration congestion of Pass 802, or a distinct all-arity argument limiting the genuine nonlinear matching cycles and repeatedly reused parent slots. No unrestricted order, radius or growth bound is moved by this pass.

## 6. Controls

The self-contained checker tests all nonzero difference masks for 11 heights through h=20 (474,917 differences), constructs and verifies 13 literal dyadic quartet cycles, and traces physical sibling paths/cycles in 300 synthetic arbitrary partial banks and 150 affine perfect banks. It verifies disjoint lifts and exact endpoint ledger; the affine cases give 4,934 orbits, including 4,374 C8 and 560 C16. These are synthetic local countercontrols, not admissible full dyadic-free graph censuses. All checks passed. No external script executed.
