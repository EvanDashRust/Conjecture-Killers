# What the fixed-slot law can and cannot give at finite order

Use N for the one-defect minimum of [the terminal comparison](terminal_comparison.md). The following is a target implication of a complete growing proof. It is **conditional**. The [tagged closure](tagged_closure.md) and the [aggregate overhead argument](overhead_completion.md) now give the exclusions under the upstream inputs. The distinction between the quantifiers below is essential.

## A universal finite statement of the right strength

For each fixed \(J\ge1,\delta>0\), let \(\mathcal R(J,\delta)\) consist of actual simple rigid atoms R with their opening marker removed and the remaining slots filled as in [physical bodies](general_pole_geometry.md#physical-bodies-and-decomposition). Require an actual dyadic-free full two-terminal body of order below N, with every slot having maximum through price b above J admitting an interval whose upper end minus twice its lower end is at least \(\delta b\). Use the actual identifications and ordinary joins of the slots. In particular this does not include an arbitrary weighted graph satisfying only a mean bound.

The precise conclusion of excluding **all** growing fixed-data sequences in the [opening setup](nested_success.md#hypotheses-and-conclusion) is
\[
 \forall J,\delta\quad\exists B(J,\delta)<\infty\quad
 \forall R\in\mathcal R(J,\delta)\qquad |V(R)|\le B(J,\delta).
\]
Indeed if this fails, choose a sequence with skeleton orders tending to infinity at these same data. Every edge participates in an actual projected circuit, and the [interval sum around a circuit](nested_success.md#a-circuit-test-that-survives-a-fold) gives mean maximum at most \(L=J(1+1/\delta)\). A longest physical projecting cycle has length tending to infinity. Otherwise all slot maxima, hence their physical orders, are bounded, and then all physical cycles have bounded length, bounding the order of the full body by [the opening argument](high_route_access.md#the-path-and-a-hypothetical-failure). The cycle uses every slot on it at its maximum. It has a linear number of logical sites and a slot with price at most L. Remove such a least-price used slot, retaining the fixed endpoints of the remaining physical path. A longer path restoring that slot would have given a longer projecting cycle. This is the [true nonlocalization](true_nonlocalization.md) setting with m growing, including the omission endpoints in the cut. A full contradiction for its two limit regimes suffices.

The conclusion would bound the **physical order of each whole member** as well. In a bounded skeleton each slot is on a circuit of at most B logical edges. Hence each maximum is at most LB. Use the bounded-price slot-order bound and the finite number of edges. This step does not assert linear physical volume as a function of the sum of maxima.

## Which higher atoms this controls

Fix the route constants \(\gamma,\tau,A\) of [maximizing routes](maximizing_routes.md). At a node whose **proper descendants** all admit a maximizing choice with \(u\le A+\tau H\), the slot estimate of [lowest route](lowest_route.md#independent-prices-on-the-interior) gives a translated interval of excess at least
\[
                      \eta b-(1+\eta)-K_A .
\]
Here \(\eta=\gamma/2\) and \(K_A\) is fixed at this A. For the translation check, if s is the sum of child maxima on this slot and z its identification count, then \(b=1-z+s\) and the excess before translation is at least \(\eta s-K_A\). Translation by \(1-z\) subtracts at most one. Thus choose
\[
 J_A\ge\max\{1,\lceil2(1+\eta+K_A)/\eta\rceil\},\qquad
 \delta_A=\eta/2.
\]
Every rigid node of a route-good tree and the root of any lowest violation qualify at these **same fixed data**. A completed growing theorem would bound every skeleton in either tree by \(\max(4,B(J_A,\delta_A))\), since a parallel node has order two. The [whole-body bound](general_pole_bound.md) then bounds the root order as well, even for unbounded numbers of children in series before applying these inequalities.

This yields an exact finite testing target. For one fixed licensed choice of parameters, it would suffice to show that every lowest violating node allowed by that cutoff instead has some maximizing route with \(u\le A+\tau H\). One particularly strong sufficient test is \(B(J_A,\delta_A)\le A\) for \(A\ge4\), since \(u=1+\ell-z\le |V(R)|\) on a simple maximizing route of a rigid node. More generally one can check the actual choices at the finitely bounded lowest nodes. Every larger counterexample in the genuine defect case would need such a node by [the route theorem](maximizing_routes.md). The small-order exceptions to the route theorem and the separate branch without a bivalent would still have to be covered, for example by effective bounds and finite verification. An alternative purely finite certificate is a bound on **all** skeleton orders in a minimum, which gives the order test of [general pole bound](general_pole_bound.md#the-one-defect-minimum).

## Why this does not imply a ceiling on N

If N is finite, the order-below-N condition itself already rules out a growing sequence. Its impossibility gives no lower-order contradiction in that case. The universal finite statement above has qualitative quantifiers. It does not compute B or exhibit an A with the necessary test. The proper-descendant hypothesis used for \(J_A\) is not inherited by an arbitrary parent of a lowest violating atom. Taking A larger after seeing \(B(J_A,\delta_A)\) changes the slot data that justified it. The existence of a genuine counterexample therefore still needs an independent finite exclusion, or a different construction giving unbounded inputs with their own valid comparison budget under falsity.
