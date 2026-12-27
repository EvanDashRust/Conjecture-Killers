# Closing the degree-four case of the incidence test

**Finite descent, 27 December 2026 UTC.** This directly uses [Vivian 261](https://github.com/EvanDashRust/Conjecture-Killers/blob/008f7e3564681ba7a68a0846868b0821b83eb0ec/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-261.md). Her physical pair-system theorem and triple thinning already suffice after a preliminary restriction on the **branch** side. The branch threshold drops to four, even when every original incidence at every degree-four site goes to a triple. This removes the tight degree-four alternative in the search for a smaller comparison graph. The original all-branch Hall test really can fail.

## Selecting branches first

Take a finite relation between nonempty A and disjoint B. Let each middle \(b\in B\) have two or three distinct neighbors in A and each \(a\in A\) have at least four distinct neighbors in B. Then there exists a nonempty \(A'\subseteq A\) and a choice of exactly two of its neighbors for every b such that each retained branch is chosen at least three times.

Keep **all** of B. Choose an inclusion-minimal subset \(A'\) of A still meeting the neighborhood of each b at least twice. This exists, B is nonempty and \(|A'|\ge2\). Equivalently, repeatedly remove a branch whose incident middles all currently have three neighbors. No other branch loses any incidence. In the restricted relation each branch a has at least one incident middle of degree exactly two, since otherwise it could be removed. Its degree d is still its original degree. Therefore the number t of incident remaining triples satisfies
\[
                t\le d-1\le 3(d-3) \qquad(d\ge4).
\]
This is precisely the hypothesis of Vivian's triple_thinning on the restricted branch type. To see the assignment directly, a branch has \(d-3\) deletion slots. Every set S of remaining triples sends \(3|S|\) incidences to its neighborhood, at most three times the total available slots there. Finite Hall assigns each triple to one distinct slot and we discard that incidence. Every middle now has degree two and every retained branch has degree at least three.

For instance a four-regular branch side using only triple middles has \(4|A|/3\) triples and just \(|A|\) slots initially. The preliminary restriction is essential to this proof. It costs branch vertices, which is allowed in a descent.

## Exact physical interpretation

Suppose this is any chosen cross-relation in a finite simple dyadic-free graph G. Make a graph K on \(A'\), one edge between the two retained neighbors of each middle. No loop occurs. Two distinct middles cannot give the same pair, since they would make a physical square. Hence every degree is at least three in the simple graph K. Its order is positive and at most \(|A|<|G|\). Every simple cycle in K lifts to a simple cycle of exactly twice its length in G, since the middles are distinct on distinct edges and are disjoint from the branches. In particular K is itself dyadic-free. This is a **strictly smaller unrestricted counterexample**. Extra edges of G were never needed. The construction is impossible at a least unrestricted graph, or below or at the one- or two-defect order minimum.

The proof works verbatim when each chosen incidence is realized by a private path of the **same** power-of-two length, allowing one. Its interiors must avoid all branch and middle sites and be mutually disjoint. A repeated pair now gives a simple cycle of four times the incidence length. The lifted cycle multiplier is twice that length. No contraction preserving lengths only modulo a power has been used.

## Arbitrary numbers of contacts

There is a version without any uniform maximum on the middle side. Let every original middle have at least two neighbors. Suppose for each branch a its degree \(d_a\ge3\) is **strictly larger than the original degree of every middle adjacent to it**. Do the same minimal restriction. At a surviving a one incident middle has degree two, and all others have degrees \(r_b\le d_a-1\). Hence
\[
                 \sum_{b\sim a}\frac{2}{r_b}
                 \ \ge\ 1+(d_a-1)\frac{2}{d_a-1}=3.
\]
More generally this last inequality on the restriction suffices by itself. Assign \(r_b-2\) deletion requests at b and \(d_a-3\) slots at a. The fractions \(1-2/r_b\) on the incidences sum to the requested number at b and to at most the capacity at a. To enforce one use per **incidence**, use the integral flow network with source-to-middle capacities \(r_b-2\), unit middle-to-branch capacities, and branch-to-sink capacities \(d_a-3\). The displayed fractions give a saturating flow and integrality gives an integral one. Thus each b keeps two neighbors and the same descent applies. In particular degree at least \(k+1\) suffices against middle degrees from 2 to k for any \(k\ge2\).

## Finite restrictions on incidence loss

At an order minimum let A be a set of candidate branches, let B be disjoint, and use any incidences with at most three contacts at a middle. Put \(m_i=\#\{b\in B:d(b)=i\}\). For \(|A|\ge3\),
\[
          m_2+2m_3\le 3|A|-6,\qquad
          m_2+m_3\le2|A|-3 .                                   \tag{1}
\]
Indeed, for the first bound peel a branch meeting at most three currently shared middles. Such a branch exists by the theorem on the current relation after dropping all middles with at most one contact. Its removal decreases the left side by exactly the number of shared incidences removed. With j remaining branches this is at most \(\min(3,j-1)\) by square exclusion, since each shared middle needs its own different second branch. Sum to get the claim. This gives at most \(3|A|+|B|-6\) incidences for these orders.

For the second inequality just choose **one arbitrary pair** per shared middle. The projected pair graph on A is simple and every nonempty subgraph has a site of degree at most two, since otherwise that subgraph would itself be a smaller comparison by exact doubling. Summing \(\min(2,j-1)\) proves the bound. This second argument has no middle degree cap for the count of shared middles.

In particular, choose an unrestricted minimum first in order and then in edge count. Its vertices of degree at least four are independent, since an edge between two could be deleted while retaining minimum degree three. For **every nonempty subset** A of these vertices, some \(a\in A\) has at least \(d_G(a)-3\) neighbors touching no other site of A. The other endpoints all have degree three, so peeling applies. These contacts need not remain private with respect to removed branches.

Inside the induced qualifying core of [Vivian 260](https://github.com/EvanDashRust/Conjecture-Killers/blob/e7e1c37b2148ca10e5896acec9bce9e3c7d84e0c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-260.md), take for A the internally high sites and B the internally cubic ones. With \(m_1\) the private contacts, the estimate there and (1) imply, for sufficiently large minimum cores at the indicated minimum,
\[
              n/2 < (1+2\cdot4^r)|A|+4^r m_1,
\]
using the fixed deep radius r and the trivial small-order versions of (1). The finite descent and the two peeling estimates do not require a large core. These arguments leave private contacts, low cross-degrees and the case of few or no high vertices unresolved.

## Verification scope

The [independent replay package](IncidenceReplay.md) now checks the preliminary branch restriction, the physical degree-four contradiction and the unweighted bound of (1) in Lean, including the application to the induced-core contact inequality. The general nonuniform integral flow extension remains written. The two estimates in (1) were also formalized on main in [Vivian 263](https://github.com/EvanDashRust/Conjecture-Killers/blob/44748a3f513f69bc74d1970479f7d0352e53efd3/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-263.md). [Finite checker](check_branch_thinning.py) and [receipt](check_branch_thinning.txt) exercise the choice of branches, the physical pairs and a failure of the initial Hall test. These are independent diagnostics.

~~~sh
python -B check_branch_thinning.py
~~~
