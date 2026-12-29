# Pass 495 — Absorb arbitrarily large adjustable restorations into the finite congruent-core bound

29 December 2026 UTC. Follow [Pass 494](Pass-494.md). The new argument is a physical packing bound, independent of the modulus and of the true prices of the core links. It enlarges the bounded-restoration closure to allow arbitrarily large private sides whenever they give a sufficiently adjustable full interval of genuine terminal lengths. In particular failure of a fixed size cutoff alone is no longer a sufficient obstruction.

## 1. Hypotheses and notation

Work with exactly the real finite comparison of Pass 494: a dyadic-free simple graph U+ below the one-defect minimum N, a genuine common apex v, and a connected actual two-terminal core F in U+-v with common terminal-path length modulo g>2 (or exact length). At internal bivalent sites, full restorations are private connected sides from a joint w to v, or a direct edge. Their interiors do not meet F or one another. Old degree exceptions are marked as in Pass 494. All degrees and paths in this note refer to original physical vertices and edges, not a quotient or a virtual cap.

Write n=|V(F)|. For a selected full restorer at w let A_w be its set of actual simple w-v path lengths. Define its interval surplus by

    E(A_w)=max{u-2l : [l,u] is a nonempty full integer interval in A_w}.

The maximum may be negative. A positive surplus is stronger than merely having a large maximum price or a high ratio of extrema. We only select intervals that are completely realized. An individual selected interval uses one actual path at a time, not simultaneous choices within the same side.

## 2. Pairwise separation of adjustable marks

Take two distinct actual joints i,j, with private full restorations and selected full intervals [l_i,u_i] and [l_j,u_j]. Let E_i=u_i-2l_i and E_j=u_j-2l_j. For ANY simple i-j path in F of length t, its concatenation with the two independently chosen restorer paths gives an actual simple physical cycle. The three interiors are disjoint and the only common apex is v. Hence every integer in

    [l_i+l_j+t, u_i+u_j+t]

is a realized cycle length. Its lower endpoint L is at least three. For integer L>=3, the least power of two at least L is at most 2L-2: when L lies strictly above the preceding power the integer lower bound is one more than that power, and when L itself is a power the assertion is immediate.

Consequently its upper endpoint must be strictly below 2L-2. In terms of the selected surpluses,

    E_i+E_j-t <= -3,  i.e.  t >= E_i+E_j+3.                 (1)

In particular use a genuine shortest path of F. If both marks have nonnegative surplus, their closed metric balls in F of radii E_i,E_j are disjoint. If there are at least two such marks, each ball contains at least E_i+1 actual vertices, by taking the first E_i edges of a geodesic to another mark, which is longer than E_i by (1). Therefore for any bank S of at least two nonnegative-surplus restoring joints,

    sum_(i in S) (E_i+1) <= n.                              (2)

The single-mark case does not bound that mark's radius by n; it is handled separately rather than silently assuming a long geodesic.

For every fixed integer R>=0, the number h of simultaneously selected marks with surplus at least R satisfies

    h <= 1 + n/(R+1).                                        (3)

Indeed for h>=2 one has the stronger bound without the 1. This packing theorem holds for all private restorer menus in the given actual graph, regardless of their size or degree. It does not include arbitrary menus with shared interior vertices.

A related mixed-distance constraint is useful: take one such interval at i and an actual fixed w_j-v path of price c in a different private side. The cycle interval now has lower l_i+c+t>=3 and excess E_i-c-t. The same test gives

    dist_F(i,j) >= E_i-c+3.                                   (4)

Thus a large-surplus arm is physically far from all chosen bounded-cost restoring marks. This conclusion is not based on their order in a logical band.

## 3. Absorption into the Pass 494 theorem

Fix a finite original size cutoff B. Pass 494 provides a finite integer Q_B>=1 such that retaining all chosen full restorations of order <=B and omitting unresolved sides gives a graph of order at most Q_B(d+1), where d counts the original unresolved marked sites. No cap on any complete true through price or maximum degree is needed. Take a fixed integer R>=2Q_B.

Partition the original joints as follows, always using the actual private full restorations licensed in Pass 494:

* Good: a bounded full restorer of order <=B is available and selected.
* Adjustable: no bounded one was selected, but there is an exception-free private full restorer whose actual menu has a full interval of surplus at least R. Select one such interval and its restorer.
* Residual: all other unresolved sites, including old degree exceptions not already remedied by the licensed bounded choices.

Let h count adjustable sites and b count distinct residual sites. The independence of the restorer groups is exactly the independence in Pass 494. In applying that theorem omit the adjustable restorations as well as the residual sides; they are not being artificially shrunk. Let U_G denote the order of the counted real core with the chosen good groups (or simply the core, if only that is counted). Its hypotheses give

    U_G <= Q_B(b+h+1),      n <= U_G.

The actual original graph still contains the adjustable sides, so their metric packing (3) gives

    U_G <= Q_B(b+2) + Q_B n/(R+1)
        <= Q_B(b+2) + U_G/2.

We conclude the finite theorem

    |F| <= U_G <= 2 Q_B (b+2).                               (5)

The bound on U_G is optional and counts only the bounded chosen groups, never the physical interiors of the oversized adjustable or residual restorations. This is a written consequence of Pass 494 and the explicit physical pair-cycle lemma (1); it requires no new limiting host, graph edit, or evaluation of Q_B.

In particular, if every interior site is full or can be restored by either a bounded side or a sufficiently large-surplus private side, the actual congruent core has bounded order even when there is **no upper bound at all on the order of the latter sides**. With exceptions, only the distinct residual sites pay the linear bound. If n tends to infinity while the old exception count is o(n), then at any fixed B there must be linearly many original bivalent joints where the bounded restoration option fails AND the available valid private full restoration intervals have surplus less than R. This is a stronger target than merely growing private restoration order.

## 4. Interface to the bounded-ratio slot theorem

For restorations that are genuine physical ordinary slots in the sense of [Pass 453](Pass-453.md) (an actual chain of ordinary bodies and the licensed unit leads/joins, not an arbitrary path menu), that pass says for each fixed finite ratio bound H, if p=max A, d=min A, p<=H d, and p is sufficiently large in terms of H, then E(A)>=c_* d for an absolute c_*>0. Thus after fixing B and R above, choose a finite threshold P_*(H,R) ensuring both this hypothesis and c_*p/H>=R.

Every genuine ordinary-slot restoration whose maximum is at least P_* and whose ratio is at most H is then adjustable for (5), regardless of its total order. Equivalently, a residual site with such a valid ordinary-slot option must have either an intermediate maximum p<P_* or ratio p/d>H. This is a **fixed-threshold** consequence, not a uniform bound across all H. We have not assumed that every possible hanging side is an ordinary slot, nor that its extrema alone supply an interval. The classification requires that slot geometry to be verified at the application.

It would be circular to enlarge B until it includes every intermediate-price support, and thereby leave R fixed: Q_B and the required R may increase with B. The intermediate-price exception cannot yet be removed by that argument. Also a large menu ratio alone need not give a positive surplus. The next target is the actual residual large-order, low-surplus bank, in particular its high-ratio ordinary slots and any non-slot geometric alternatives.

## Controls and verification scope

[Independent arithmetic and metric controls](Pass-495-controls.js) test the pair-interval and fixed-price cycle criteria, disjoint separated metric balls and the absorption inequality; see [receipt](Pass-495-controls.txt). The metric fixtures are not claimed to be counterexample graphs. The written theorem relies on the stated Pass 494 finite congruent-core result and, only for §4, the written bounded-ratio slot theorem. No independent Lean replay of those dependencies, numeric Q_B, unrestricted vertex ceiling, or final proof of Erdős #64 is claimed.
