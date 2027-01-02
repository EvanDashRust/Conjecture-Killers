# Pass 849 — small-hub compression impossible inside a thin completed ball

**New closure of the marked-hub branch of the saturated-rail theorem.** Pass 848 reduced arbitrary distributed repeated-tip powered ears to many bounded-price arms reaching a small set of actual labels. Its previous final alternative was metric compression along the longest path, eliminated only for geodesic bins. Here neither the route nor any of its bins need be geodesic. Adaptive thickening of the sparse label set, the exact block-tree hull, and the separately audited weak path-mass theorem eliminate this compression **inside a thin completed ball with sufficient depth margin**. This is a local closure of the powered-rail obstruction, not yet a guarantee that an arbitrary thin ball supplies a saturated powered list. Erdős #64 remains open.

## 1. A block-count lemma for neighborhoods of many centers

Use a finite simple 2-connected true one-defect minimum H of order N (one possible original degree-two site), or any 2-connected host of order at most 2N with at most a fixed number of original sites below degree three for the finite-test inputs below. Let B be a nonempty set of actual sites and \(W=B_r^H(B)\), r≥1. Write \(\partial W\) for the sites of W with a neighbor in H outside W. Set \(z=|B|+|\partial W|+1\). Then the total number of actual blocks of W, counting bridges and treating singleton components as contributing zero, satisfies
$$
 \boxed{b(W)\le300(r+1)z.}
$$
No degree bound or intrinsic connectedness assumption on W is involved. If W=H, H is 2-connected and the bound is trivial.

Each connected component of W contains at least one original center B: a shortest H-route to B remains in W. That route shows every site has intrinsic W-distance at most r from some such center. In each nonsingleton component use the actual block/site incidence tree, a node for each block and each physical vertex therein, with incidence edges. Mark all actual B sites, all exposed sites, and up to two further arbitrary physical sites per nonsingleton component to guarantee at least two marks there. Thus there are at most \(3|B|+|\partial W|\le3z\) marks.

Every actual block center belongs to the minimal subtree joining the marks. Indeed if a block center were on an omitted branch, follow the corresponding branch of the ordinary block-cut tree to a leaf block of the original component. All its sites other than its attachment are unmarked, including every exposed site. Hence this nonempty private piece has no H-neighbor outside the block except through the attachment, which separates it from the marked rest of the component in H. This contradicts 2-connectivity. If a component consists of a single block, two marked physical sites force its center into their hull. This argument also handles leaf bridges. All genuine cutvertices are likewise retained because each lies between two block centers.

In the retained subtree every degree-one node is marked. The number of marked or branching nodes is at most twice the number of marks, as is the number of maximal chains between such nodes, summed over the components. Every block center is within incidence-tree distance \(2r+1\) of a B mark: take one of its physical vertices, follow the actual shortest route to a B center, replacing each edge by its block incidence pair, and then add the one incidence to the original block. This is an upper bound on actual tree distance, not a shortening of a physical path. Thus no nonbranching chain between marked/branching nodes can have length greater than \(4r+6\): otherwise its middle contains a block center at distance greater than \(2r+1\) from both ends, hence from every mark B. (The physical-site/block-center alternation accounts for the two-place slack.) Counting centers on the chains and at their ends gives the displayed generous bound.

## 2. Arbitrary simple routes cannot spend a linear fraction near a sparse label set

Fix real A0≥1, c>0, and a fixed integer M≥1. There exist graph-independent constants L≥M, η>0, R0 such that the following is impossible in the true minimum H:

* a completed ball \(B_R(v)\) with \(R\ge R_0,\ |B_R(v)|\le A_0(R+1)\);
* a label set B inside \(B_{R-L}(v)\) with \(|B|\le\eta(R+1)\);
* one actual simple path Q (not required to lie entirely in the ball) with at least \(c(R+1)\) of its distinct sites in \(B_M^H(B)\).

Proof. Use the disjoint actual path weak bound of [Pass 806 §2](Pass-806.md) and its local block-transition extension in [Pass 808 §1](Pass-808.md). Explicitly, for any induced W of order at most N with \(\ell\) sites below degree three, b blocks and f disjoint simple physical paths in W, their total number of sites is at most
$$
 \gamma |W|+C_\gamma(1+\ell+b+f).
$$
This follows by splitting at actual block transitions, paying at most a constant times b+f discarded visits, and using Pass 806 on the remaining nonbridge-block-contained paths. It works in disconnected W by the arbitrary-graph version of Pass 806, with global \(|W|/N\le1\); no per-component hidden constant is required. This is the finite qualitative no_lines route, not a uniform power estimate subject to the Pass 804 audit.

Choose \(\gamma<c/(4A_0)\) and fix its C. Choose \(\epsilon>0\) so sufficiently small that \(1000C\epsilon<c/4\). Fix L≥M with harmonic sum \(\sum_{r=M}^L1/(r+1)>2A_0/\epsilon\). All \(W_r=B_r^H(B)\) for r≤L are inside \(B_R(v)\) by the label depth margin. The successive spheres \(S_r(B)\) are disjoint, so for some r in [M,L],
$$
 (r+1)|S_r(B)|\le \epsilon(R+1)/2.
$$
Exposed sites of \(W=W_r\) lie in this sphere. Its local low count is at most \(|S_r(B)|+1\). By §1,
$$
 b(W)\le300(r+1)(|B|+|S_r(B)|+1).
$$
Choose η small enough and R0 large enough that \((L+1)(|B|+1)\le\epsilon(R+1)/2\) throughout the stated range. Then \(b(W)\le300\epsilon(R+1)\).

Split the original Q into its maximal contiguous fragments of vertices within W. Every entry after an initial fragment is at an exposed site of W, and Q is simple, hence the number of fragments is at most \(|S_r(B)|+1\). They are actual disjoint paths in W. They have at least \(c(R+1)\) sites in total since \(B_M(B)\subset W\). But the weak bound gives at most \(\gamma A_0(R+1)+C(1+|S_r(B)|+1+b(W)+|S_r(B)|+1)<c(R+1)\) after increasing R0. Contradiction.

The crucial choice is harmonic, not a fixed additive average of layer sizes: the product r times actual exposure must be small, because r also pays the block-chain hull. All thresholds depend only on the specified constants and the finite weak theorem. No bound depending on an unknown minimum order has been hidden.

## 3. Consequence for the arbitrary-tip distributed list

Apply [Pass 848](Pass-848.md) to an actual longest terminal route Q in the true minimum. Suppose there is a sequence of completed radius-R thin balls (\(|B_R(v)|\le A_0(R+1)\)) and such private powered ear lists on disjoint selected bins, with
* m≥ξR for a fixed ξ>0, h=o(m), and \((J+1)(W+1)=o(m)\);
* for a sufficiently large fixed depth margin S, every record has at least one actual tip within \(B_{R-S}(v)\).

Then no such lists can survive at arbitrarily large R. First justify the bounded average and linear total count. Every ear of price at least two has a distinct first open vertex inside the ball (S≥1), so at most \(|B_R|\) such records. Price-one direct chords with both tips inside the ball form a simple dyadic-free physical subgraph, of at most N sites and at most three times its site count in edges by strict-sub-N degeneracy (or delete one vertex at equality). Thus m≤4|B_R|=O(R). Initial \(\min(p_i,S)-1\) open path sites from the deep tips are distinct in the ball, giving \(\sum_i\min(p_i,S)\le |B_R|+m\le Am\) for one fixed A depending on A0 and ξ.

Use the finite cutoff and M of Pass 848 at that A. Its marked set B has o(m)=o(R) sites and the distinct outside sites U reached by private powered paths of length ≤M number at least a constant times m, by the actual power projections. Only retain marked labels actually incident to these bounded-price records. Because each such record has one deep tip and length ≤M, both its tips have depth at most R−S+M. Hence these retained labels lie in \(B_{R-S+M}(v)\). Every U is a site of the single original simple path Q and belongs to \(B_M^H(B)\). Select the overall fixed S sufficiently large for Pass 848 and also \(S\ge L+M\) where L is §2's threshold for the resulting positive fraction c of R and this M. Then §2 contradicts their linear distinct coverage.

This eliminates the small-label metric-compression alternative in Pass 848 **in thin balls** without any geodesicity or degree restriction on the rails. It is consequently a uniform exclusion of all sufficiently dense distributed private powered-ear covers with the stated small headroom/interaction cost and a finite radial depth margin. In particular if the relative gap permits O(1) bins, the condition becomes h+W=o(m) and no bound on repeated actual tips is needed.

## 4. Exact remaining obligation

An arbitrary thin ball (or the large receiver outside the clean serial corridor of Pass 815) has not yet been shown to contain such a near-saturated powered ear list on one genuine longest route with all the stated depth and gap guards. The existing corridor theorem yields a long ordinary serial class; its huge exterior receiver and delayed return remain possible. We have removed the marked-hub, inter-bin, and repeated-tip loopholes **once the saturated powered cover is physically obtained deep inside a thin ball**. This does not deliver the vertex ceiling, universal series-class bound or a proof of Erdős #64. The next task is to force the cover from actual full-star structure, or to use this neighborhood lemma directly on a real receiver with nearby exposed ports and enough private high-gap arms. No protected radius floor is changed.

[Controls](check_pass849.js) and [receipt](check_pass849.txt) check the alternating incidence-chain cutoff and finite harmonic accounting. The proof of the block hull and the named weak path theorem are analytical, not graph enumerations.
