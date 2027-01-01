# Width carriers and short disjoint paths to their damage

1 January 2027 UTC. Use the [terminal-majority alternative](expander_terminal_majority.md) with its hypotheses, including the extra damaged-service and fixed-modulus tests or the stated substitute. Write
\[
            \tau=\delta/4,\qquad e=\tau^2/10^5,\qquad
                   \eta=e/8,\qquad \beta=1/(2+\eta).
\]
Here the power \(2+\eta\) is a *lower* volume threshold at an actual width witness. A principal consequence is an alternative for initial damage as large as the width. A carrier at or below the threshold must admit many disjoint **bounded length** paths from its terminals to different damaged sites. These paths are in the original graph.

## 1. A width lower test always gives terminals

For any graph F with \(1+\operatorname{tw}(F)>2h\) there are h sites Y for which, after any deletion D of size at most \(h/10\), some component contains at least \(h-|D|\) sites of Y.

Indeed if no such Y exists, recursively decompose induced pieces with at most h specified sites, initially none. Stop at order at most \(2h\) with the whole piece as a bag. Otherwise pad its specified sites to exactly h. A failure set of size at most \(h/10\) can be taken within the piece: intersect the ambient failure set with the piece and note that each remaining component is inside some surviving ambient component. Put the h sites and the cut set together in a bag. Each child consists of one component off this cut with the cut added back, carrying the sites of the bag it contains as the new specified sites. Each has fewer than h specified sites and is smaller than its parent. The latter assertion follows since no one component contains all surviving specified sites. Joining the resulting decompositions to the indicated bag gives a valid tree decomposition with maximum bag size at most \(2h\), as claimed.

For a simple dyadic-free graph F at order \(m\le 2N\) and d actual low sites this gives the lower test
\[
                 w=1+\operatorname{tw}(F)
                      \ \lesssim\ 1+d+m^\beta .                 \tag{1}
\]
To see the dependence, take a 2-connected block K realizing w when w exceeds two. It has at most \(d+4\) low sites by the [single-joint charge](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound). If the displayed estimate fails by an unbounded factor, take \(h=\lfloor w/3\rfloor\to\infty\) and the terminal set above **in K**. Its order is at most \(m=o(h^{2+\eta})\) with low count \(o(h)\). The concentration alternative forces \(\Omega(h)\) original low sites in K, impossible. Thus an order \(O(w^{2+\eta})\) cannot support growing width w with \(o(w)\) defects. Formula (1) concerns actual induced regions, and is equally valid for any tested subgraph since no edge completion is used.

One consequence inside a graph with at most one original low site and robust terminals Y as in (1) of [terminal majority](expander_terminal_majority.md#1-the-concentration-alternative) is
\[
              |Y\cap U|\lesssim_C
                    1+|\partial U|+|U|^\beta                    \tag{2}
\]
for every U. Indeed any subset of k terminals still obeys the retention \(k-C|D|\) for \(|D|\le k/(10C)\). Unless \(|\partial U|\ge k/(20C)\), a centroid on those k sites forces bag size \(\Omega_C(k)\) in the closure of U, by deleting the exterior and the centroid together. The measured low count in the closure is at most \(1+|\partial U|\). This proves (2). The same argument gives an extra term d for arbitrary original damage. It does not replace a width witness by the number of terminal **occurrences**.

## 2. Bounded distances to actual losses

Let X be a 2-connected graph under (1)–(2) of [terminal majority](expander_terminal_majority.md#1-the-concentration-alternative). Let Z be the sites of degree below three in X itself. There are constants \(c>0,L_0\) independent of h such that there are at least \(ch\) disjoint paths of length at most \(L_0\) from Y to Z, including disjointness of all ends. One-site paths are allowed.

Let Q be the \(o(h)\) sites given by that alternative and P the resulting majority component, of order \(O(h)\). Work in P, which still has \(h-o(h)\) terminals. If the claim fails uniformly, take a sequence with \(h\to\infty\), integers \(l\to\infty\) as slowly as necessary, on which no family of \(h/l^2\) disjoint Y-to-Z paths of length at most l exists. Delete all sites D of a maximal family of such paths in P. This costs \(o(h)\). In \(P-D\) every remaining terminal has distance greater than l from all remaining Z, including infinity for disconnected pairs.

Take distances in \(P-D\) to the set of its remaining terminals. Some layer j with \(1\le j\le l\) has \(o(h)\) sites by the order bound on P. Let U consist of the sites at finite distance below j. Its entire exterior in X lies in that layer and \(Q\cup D\), hence has order \(o(h)\), and \(Z\cap U=\varnothing\). The induced closure of U has order \(O(h)\), low count \(o(h)\) and bag size \(\Omega(h)\) by retention of \(h-o(h)\) terminals after any additional sufficiently small linear deletion and the centroid test. This contradicts (1). Equivalently at this last step use the [full-star partition](expander_half.md#1-result) at cap \(h/4\) to obtain a terminal separator of size \(o(h)\). The contradiction proves the stated uniform path lower bound. Thus one repeated neighbor of the entire set of terminals cannot be the whole explanation for the initial number of low sites.

## 3. A lower alternative in the full graph when the short closure is damaged

Let G be 2-connected with at most one low site, simple and dyadic-free at order \(n\le2N\). Take any connected induced F of order \(m=O(h^{2+\eta})\) containing h terminals Y satisfying the retention (1) of [terminal majority](expander_terminal_majority.md#1-the-concentration-alternative) **inside F**. Let D be the sites of F missing a G incidence, of order \(O(h)\). Suppose
\[
            \operatorname{dist}_F(Y,D)\ge R,\qquad
                               R\ge h^{1-\delta/16}.             \tag{3}
\]
Use also the inputs of [the uniform quotient test](radial_uniform_turn.md#1-parameters-and-statement), \(p=1/(1-\delta),\ q=1+p\). Then
\[
                      n\gtrsim h R^q/\ln^p(2R).                 \tag{4}
\]
The bill adds for disjoint such regions at a common h,R. The distance in (3) refers to actual missing incidences, not just to low vertices in F. An exterior vertex of high degree in F can still permit a rapid return in G.

For the proof take a central block K of F, retaining a majority of Y after the loss of any one joint. Explicitly orient the block-cut tree toward the unique component containing \(h-O_C(1)\) terminals at each cutvertex, and each block toward any cutvertex pointing away from it. At most one such cutvertex exists by disjointness of those large sides. A terminal block exists. The groups off it at each joint contain at most C terminals by (1). Thus K has at least \(h/(C+1)\) sites and is nonbridge. Project each terminal onto its joint or itself if it lies in K. At each occupied image x choose one original terminal \(y_x\) projecting there. The resulting set \(Y_K\) has \(h'\ge h/(C+1)\) distinct sites.

This image set satisfies retention with a changed constant inside K. For a small deletion in K the original selected terminals all but \(C|D'|\) lie in one component of \(F-D'\); ignore also at most \(|D'|\) selected images lost themselves. Each remaining chosen terminal reaches its image outside these losses since a group has only its own joint in K. Connectivity of the surviving images in F is connectivity within K by the one-joint property. Thus the retention bound \(h'-(C+1)|D'|\) holds. K has \(O(h)\) low vertices by the single-joint charge in §1. Apply §2 in K: there are \(\Omega(h)\) disjoint paths of length at most a fixed \(L_0\) from distinct images x to distinct K-low sites t.

First suppose a positive fixed fraction of these paths start at images with \(\operatorname{dist}_F(y_x,x)\ge R/3\). Then the **ambient** balls of radius \(\lfloor R/5\rfloor\) about the corresponding originals \(y_x\) are disjoint. Each stays inside the attached group at x without reaching x itself, since leaving F requires reaching D and the sole way to the rest of F is through x. All radii are completed. At least half these balls have order \(O(m/h)=O(h^{1+\eta})=o(R^{1+\delta/2})\). By [the disjoint thin-ball estimate](radial_uniform_turn.md#1-parameters-and-statement) these already give (4).

Otherwise retain \(\Omega(h)\) paths ending at K-low sites t within \(R/3+L_0<R/2\) of Y in F. Except for at most one actual G-low site, each t has a nonempty group off K attached at t. Indeed it is outside D by (3), so its missing K incidence goes into this group. Choose one such component \(A_t\). Use the binary functional on the cycle space of G counting incidences from t into \(A_t\). It is nonzero by 2-connectivity of G and there is an incident edge of K at t. Every simple cycle witnessing that coordinate must leave F through a D site in \(A_t\) on its branch from t. Otherwise it could only come back through t, giving even parity. Its path up to this first exit spends at least \(R/2\) edges in \(A_t\cup\{t\}\), by (3). These charged sets are disjoint for the different t. The [joint representative calculation](expander_width_ball.md#4-joint-comparison) gives (4) also in this case. The two kinds of bills add up to a factor two by using the corresponding family controls separately.

## 4. A consequence without damaged closure

The [outward-path dichotomy](expander_width_ball.md) now holds with the small-neighborhood threshold \(O(h^{2+\eta})\) in place of \(h^{2+s}\), and the loss \(h^{1-2s}\) can be replaced by \(c h\). Use any fixed constant C in the terminal retention criterion, selecting sufficiently small c after fixing C and the constants of (1). In that argument a cut below \(c h\) would give an actual closure with bag size \(\gtrsim_C h\) and at most \(1+c h\) low sites at order \(O(h^{2+\eta})\). To see why this is impossible at a **fixed** order coefficient, take its largest-width block, choose at least \(c' h\) robust terminals as in §1, and apply terminal majority there using an order constant depending on \(c'\) and the original coefficient, and a low allowance of \(h'\), where \(h'\) is the number of chosen terminals. This gives at least \(c'' h\) lows in that block, independently of sufficiently small c. The single-joint bound \(5+c h\) contradicts this.

If no such cut exists, take \(c h\) outward paths instead. In the [block test](expander_width_ball.md#3-actual-branches-for-the-remaining-outward-paths) only \(O(h^{2+\eta}/R^{1+\delta})=o(h)\) can stay in one block when the radius scale is \(R\ge h^{1-\delta/16}\). In this estimate one may take \(R\le C' h^{1+\eta}\), since otherwise the outward paths alone exceed the order bound. This also ensures the term \(O(h)\) from their count is absorbed in \(O(h^{2+\eta}/R)\). The disconnected-start proof works at the new count since \(h^{1+\eta}=o(R^{1+\delta/2})\). The same joint charge gives
\[
      |B_{5R}(Y)|\le C_0 h^{2+\eta}
                  \quad\Longrightarrow\quad
                         n\gtrsim_{C_0,C} h R^q/\ln^p(2R).       \tag{5}
\]
In (5) the h terminals need only be robust in the **ambient G**, and Y need not be connected. In particular one can take \(R=h\) for the exponent \(1+q>3\). One cannot drop the ball-size hypothesis. In the other branch the local order lower bound is superquadratic but need not be cubic.

## 5. Finite controls and dependency order

Run `python -B expander_terminal_checks.py` with NetworkX. The [script](expander_terminal_checks.py) checks projection of 367 terminal names to 192 distinct images, 1,648 actual boundary tests, 758 disjoint short paths and 119 residual narrow layers. It verifies 500 rational parameter choices. [Receipt](expander_terminal_checks.txt). These are checks on separate finite implications. The proof uses [terminal majority](expander_terminal_majority.md), [the gate cuts](expander_gate_slabs.md), [nested promotions](expander_promote.md) and the stated uniform path and apex budgets before the additional [outward comparison](expander_width_ball.md).

## 6. A constant-expansion region in the concentrated case

Under the hypotheses of §2, the retained component P of order at most \(C_1 h\) even contains a genuine induced 2-connected K on \(\Omega_C(h)\) sites, of expansion at least a fixed \(\kappa_C>0\). There are necessarily \(\Omega_C(h)\) sites low **inside K**. The entire retained graph before taking its central block contains \(\Omega_C(h)\) original X-low sites. This gives a positive expansion conclusion on the concentration side, but fails the vanishing low-density hypothesis. Here is the lower extraction.

Keep the earlier \(o(h)\)-site deletion list Q. Repeatedly at the current connected retained component Z delete the exterior **inside Z** of any nonempty side A with
\[
        |A|\le |Z|/2,\qquad
                    |\partial_Z A|<\epsilon |A|,
\]
then retain the component of the terminal majority. Choose \(\epsilon>0\) small enough that \(2 C_1\epsilon<1/(40C)\). The new losses are charged to the number of sites no longer retained. Indeed the majority lies inside A or entirely off A together with its deleted exterior. Either way at least \(|A|\) sites disappear. The bound on \(\epsilon\) also covers the next cut before taking a majority, by \(|P|\le C_1h\). Thus the terminal majority always exists and retains at least \(9h/10\) terminals at large h. This terminates with an induced graph of expansion at least \(\epsilon\).

At every cutvertex the total attached order off its large side is at most \(1/\epsilon\), by expansion and grouping components up to half. Orient toward the large side as in [the central block argument](ambient_extremal.md#2-an-almost-spanning-genuine-block). The central block K has order at least \(9h/(10(1+1/\epsilon))\) and internal expansion at least \(\epsilon/2\) by the single-joint comparison. The [finite expansion upper bound](expander_finite.md#1-the-finite-result) applied at that fixed expansion gives linearly many sites of degree below three in K. They need not be low in X.

For the original low count in Z, let D denote the full cut list including Q. Thus \(|D|\le o(h)+C_1 h\epsilon\). Take \(X[Z\cup D]\), of order at most \((C_1+1)h\), with at most \(|D|+d_X(Z)\) low sites, where \(d_X(Z)\) counts original lows in Z. The [sub-half partition](expander_half.md#1-result) at cap \(h/4\) gives a cut of size \(o(h)+C_2(|D|+d_X(Z))\), with fixed \(C_2\) independent of \(\epsilon\). Deleting this cut together with D in X would leave at most \(h/4\) terminals inside each surviving component in Z, and at most \(h/10\) terminals elsewhere since these were already outside Z. Thus the combined size is greater than \(h/(10C)\) by retention. Taking \(\epsilon\) small enough also that \((1+C_2)C_1\epsilon<1/(30C)\) proves \(d_X(Z)\gtrsim_C h\).
