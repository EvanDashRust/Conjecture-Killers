# Near-linear simple-cycle subspaces in cubic graphs

30 December 2026 UTC. This iterates the [two-sweep operation](dense_cycle_subspaces.md) by retaining prescribed directions and a synchronized list of marks. The estimate loses a factor \(2^{O(\sqrt{\log r})}\) in order.

## Statement

For every fixed \(g\ge4\) and every sufficiently large integer r there is a finite simple 3-connected cubic graph with girth at least g and order
\[
                             n\le r\,2^{O_g(\sqrt{\log r})}                  \tag{1}
\]
whose binary cycle space contains an r-dimensional linear subspace W with the following simultaneous properties.

1. Every nonempty word is a **single** simple physical circuit.
2. Every edge is in some word.
3. Every word has length divisible by six.

In particular the [zero separator degree](separator_planarity.md) is at least \(n\,2^{-O_g(\sqrt{\log n})}\), even though the whole witness W for that lower bound is free of dyadic lengths. Removing s arbitrary physical vertices and e further edges preserves a simple-cycle subspace of dimension at least \(r-2s-e\) by [the linear restriction](cycle_subspaces.md#4-robustness-under-deletion). The graph has more cycles than those tested in W. This is a limitation on the use of large selected subspaces. It gives no counterexample to Erdős–Gyárfás.

## 1. Directed marks

Use the [labeled wires and gates](dense_cycle_subspaces.md#1-building-blocks) with independent input bits. All labels are nonzero linear forms. A position is a marked point inside a wire. Temporary subdivision sites are permitted and suppressed at the end. A transposition between two different forms is always implemented by a **triple** of gates. Whenever both bits are active the two routes exchange positions. When just one is active it continues separately, and when neither is active there is no route. Each triple adds zero or six occupied trivalent sites. For equal forms the exchange is just a crossing of the prescribed connections with no new site.

Fix \(C=1000\). Our recursive statement for \(r\ge4\) uses an arbitrary positive integer t and an arbitrary power of two \(m\ge Cr\). In addition to the single-circuit and nonzero label conditions, we require t **sweeps** of m directed marks each. The label list \(u_1,\ldots,u_m\) is the same at each sweep. On every nonzero assignment:

* between \(m/4\) and \(3m/4\) of these m labels are active,
* one can orient the single circuit and begin a cyclic reading such that the marked positions appear in the order
\[
   (1,i_1),\ldots,(1,i_k),\ (2,i_1),\ldots,(2,i_k),\
                \ldots,\ (t,i_1),\ldots,(t,i_k).
\]
Here \(i_1,\ldots,i_k\) list the active indices once each, in **any order depending on the assignment**. Every mark is traversed in its prescribed direction. Inactive marks do not occur.

The construction at a leaf of the recursion costs \(O(t^2 r^2)\) trivalent sites regardless of m. Use the smallest power of two \(m_0\ge Cr\), a list of \(m_0\) nonzero forms with active fractions between one third and two thirds by [the sampling estimate](dense_cycle_subspaces.md#3-maintaining-many-available-positions), and concatenate \(t+1\) copies in the ordered gate construction. That sampling argument uses just the lower bound on list size. The first copy ensures that all top caps of the next t copies are visited in the same direction on their corresponding active positions, by [the cap order proof](dense_cycle_subspaces.md#two-synchronized-sweeps), which works with any number of concatenated copies. Repeat each marked position \(m/m_0\) times in series in that direction. The marks themselves are free of trivalent cost.

## 2. One contact, including its orientation

We recall the [local insertion](dense_cycle_subspaces.md#2-inserting-the-sweeps-into-one-receiving-circuit). An inserted circuit has two positions with label u and directions \(L_1\to R_1,\ L_2\to R_2\). The receiving circuit has a position with label v and direction \(L_3\to R_3\). The two graphs use disjoint groups of independent variables. An insertion of two gates, each tripled, pairs the ends as follows when both bits are one:
\[
                         L_3R_1,\quad L_1L_2,\quad R_2R_3 .              \tag{2}
\]
Otherwise the occupied positions continue separately. The first gate exchanges the first u wire with the v wire. The second acts on the continuation of v and the second u wire, reversing the latter's direction in assigning the ends. More explicitly, if J is an intermediate point on the v wire, make the first exchange between \(L_1,R_1\) and \(L_3,J\), and the second between \(L_2,R_2\) and \(R_3,J\).

At a contact used for an output mark we also need the following operation. In the first elementary gate of the first triple, mark its joining edge of label \(d=u+v\). In the one-bit case that edge is traversed in opposite directions according as the first u position is used forward or the v position is used forward. We normalize this difference without changing (2).

Name the ends of the joining edge P,Q in the direction for u alone. Make these the entrances of two parallel d positions which end at a common cap. Use as auxiliary V a piece of the v wire **before** the first exchange. With P,Q now denoting the corresponding positions, apply
\[
                          (P,V),\quad(Q,V),\quad(P,V)
\]
as three transpositions, each tripled. If d and v are both one, their product exchanges P and Q and fixes V. In every other state the active routes stay straight. Thus the entrance ends are still joined by a single d path when active, and V still passes through whenever active. They have disjoint internal supports, with no other component. Mark the cap from its P end to its Q end. When only u is active this direction is traversed on the forward first u position. When only v is active it is traversed on the forward v position because the exchange reversed the cap ends. The new marked bit is d. All three pairs of forms \(u,v\), \(d,v\) and their sums are nonzero as required.

## 3. The merge

Split the r variables into independent nonempty groups of sizes a and \(r-a\), both at least four. Build an inserted graph A on a variables with **\(4t\)** sweeps of l marks, where l is the least power of two at least \(Ca\). Build a receiving graph B on \(r-a\) variables with t sweeps of m marks.

Repeat each A mark successively \(m/l\) times in its direction. Assign these m positions in each sweep bijectively to the m indices of B in the same way for all A sweeps. Write \(u_i,v_i\) for the resulting two lists. The bijection will ensure that whenever both assignments are nonempty there is some index i with \(u_i=v_i=1\), called a hit. It will also give the required active fraction for the output list \(u_i+v_i\), as proved below.

Read the \(4t\) sweeps in A as \(2t\) tracks in order
\[
                         X_1,\ldots,X_t,Y_1,\ldots,Y_t .
\]
Each track consists of two whole sweeps. Call the first preliminary, the second real. In every B sweep replace each mark by two consecutive positions at that site, preliminary and real, both directed as the old mark. At B sweep j and index i use (2) with tracks \(X_j,Y_j\) and that B position, once on the three preliminary positions and once on the three real ones. Use the orientation adjustment only on the real triple, supplying exactly one new directed mark per index and sweep.

### One traversal, including the wrap between tracks

Suppose both inputs are nonempty. Both their circuits are read in their own prescribed directions. For each track the hits have the same order. In particular its first hit is preliminary and its last hit real. Consider the route inserted between the two severed ends of a B contact at a hit in sweep j. It goes to the forward end of \(X_j\) at that hit. Until the last hit, it reaches the next hit in \(X_j\), turns by the left-left pairing in (2) to \(Y_j\) there, and goes backward on \(Y_j\) to the original hit. It then rejoins the B position it left, in the forward direction on B.

At the last hit the successor of \(X_j\) in the circular order of the A tracks is \(X_{j+1}\) when \(j<t\), and \(Y_1\) at \(j=t\). The successor of \(Y_j\) is respectively \(Y_{j+1}\) or \(X_1\). These two **successor** tracks are mates. Thus the route continuing forward from the last hit of \(X_j\) reaches the first hit of its successor and is joined there by (2) to the first hit of the successor of \(Y_j\). Following the latter backward returns to the last hit of \(Y_j\) and hence again to the **same** B contact. This is the reason for listing all X tracks first and all Y tracks second.

These routes use every A portion between successive cuts once, including the two ends of every track. They are disjoint, and replace just their respective B contacts. Thus the result is one circuit. No relation between the orders of the two different inputs is needed.

### Coherence of the output

Every new active mark occurs in one of two ways.

* At an index active only in B the real B position is traversed forward, giving the required orientation by §2.
* At an index active only in A the mark lies on the **first** u position of the real triple, hence on \(X_j\). Its occurrence is after the first preliminary hit. It is therefore traversed forward in the excursion from some hit of B sweep j. In particular it is not in the head portion of a successor track used in the wrap case. The two such head portions in a wrap contain no output positions at all, because the first hit of each track was preliminary.

Consequently all output marks of sweep j are read while processing B sweep j. Within it the order is determined by the B order, the ordered hit list on the two A tracks, and the real \(X_j\) slots between those hits, with the same rules at every j. These data are identical between sweeps, including the slots after the last hit. This gives the displayed common-order property of §1, in the prescribed directions. When only B is nonempty the surviving positions are simply on B's real copies in order. When only A is nonempty the output is read on the real sweeps in \(X_1,\ldots,X_t\) in order, also with the prescribed directions. The all-zero word stays empty.

The cost of the whole merge outside the recursive calls is \(O(tm)\). The joining edge carrying the output mark can be used again by later merges. Each operation preserves the labels at all pre-existing trivalent sites.

## 4. Matching the lists

Take a uniformly random bijection between the m repeated A positions and B indices. Fix nonzero assignments at both inputs. The active fractions \(p,q\) lie in \([1/4,3/4]\). The probability of no hit is at most \((1-p)^{qm}\le(3/4)^{m/4}\), by sampling without replacement.

The assigned active positions of A are a uniformly random set of size \(pm\). Equivalently take independent Bernoulli bits of probability p and condition on their total being \(pm\). This costs at most \(m+1\) in probability estimates, since \(pm\) is a mode by the ratio of successive binomial probabilities. Before conditioning, the XOR indicators are independent with mean fraction \(p+q-2pq\in[3/8,5/8]\). For Z the count of either symbol in the output, independence and the arithmetic-geometric mean give
\[
                    \mathbb E(2/3)^Z\le(1-(3/8)/3)^m=(7/8)^m .
\]
The probability that the output fraction violates either bound after conditioning is at most
\[
                  2(m+1)\big((3/2)^{1/4}\cdot7/8\big)^m .
\]
Both failure estimates added together, times \(2^r\), are below one for \(m\ge1000r,\ r\ge4\). The one-empty-input cases retain their previous fractions exactly. Thus a suitable bijection exists.

## 5. Size

Use one fixed \(0<\delta\le1\) throughout the recursion. Set
\[
                   \alpha=32^{-1/\delta},\qquad r_0=\lceil8/\alpha\rceil .
\]
For \(r<r_0\) use the leaf construction. Otherwise take \(a=\lfloor\alpha r\rfloor\). Write \(S(r,t,m)\) for the number of trivalent sites. We get
\[
 S(r,t,m)\le S(r-a,t,m)+S(a,4t,l)+C_0tm,\qquad l\le2Ca ,
\]
for an absolute \(C_0\). Inductively,
\[
                 S(r,t,m)\le A_\delta t^2r^{1+\delta}
                                    +B_\delta tm\log_2 r .       \tag{3}
\]
Indeed \(\log_2 r-\log_2(r-a)\ge\alpha/2\), so one may use \(B_\delta=2C_0/\alpha\). The first-term saving is controlled by
\[
 r^{1+\delta}-(r-a)^{1+\delta}-16a^{1+\delta}
                       \ge a r^\delta/2.
\]
The extra term \(4B_\delta t l\log_2 a\le8 C B_\delta t a\log_2 r\) is therefore paid for by taking \(A_\delta\ge C_1 B_\delta/\delta\), since \(\sup_{r\ge1}r^{-\delta}\log_2 r=O(1/\delta)\). Enlarge \(A_\delta\) also to dominate an absolute multiple of \(r_0\) for the leaves. These choices have \(A_\delta+B_\delta=2^{O(1/\delta)}\).

At the top take \(t=1\), the least dyadic \(m\ge Cr\), and \(\delta=1/\sqrt{\log_2 r}\). This gives (1) before raising the girth.

## 6. Physical graph

Suppress all temporary degree-two sites, retaining the same label along a wire. There is no isolated wire circle since any two nonzero label forms are simultaneously one at some input, all such inputs yield a single circuit, and there are trivalent sites. The cycles remain single and nonempty. The map is linear with zero kernel. Every gate triple adds zero or six active trivalent sites, so the physical lengths are divisible by six. At each vertex the three labels are nonzero and span a plane. The [cut argument](cycle_subspaces.md#connectivity-follows-from-the-labels) gives simplicity and 3-connectivity.

For the [linear-cost girth adjustment](dense_cycle_subspaces.md#4-raising-girth-with-linear-overhead) we need an even edge count. Every merge has an even number of its elementary gate triples because the m-fold lists have even size. Every leaf likewise uses an even number of triples by the two operations for each index pair with unequal labels. Thus also at the top the order is divisible by twelve, giving an even edge count. The adjustment preserves (1) at fixed g, trivalence and all the stated word properties.

The [checker](check_recursive_cycle_subspaces.py) and [receipt](check_recursive_cycle_subspaces.txt) use deterministic crossing lists on actual labeled trivalent graphs. In each example they trace every nonzero assignment, check all directions and repeated orders before suppression and test the resulting cycle again afterward. These include the two kinds of recursive input and a wrap with several sweep pairs. The random-list and high-girth existence arguments are written proofs, separate from these tests.
