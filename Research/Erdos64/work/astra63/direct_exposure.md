# A direct proof for profiles with a small limiting rate

31 December 2026 UTC. This gives a shorter alternative to the [dynamic exposure proof](slow_exposure_plateau.md). The main input is the [closed-support matching theorem](terminal_scale_matching.md), which uses [marked slot loss](marked_slot_loss.md) and [expansion away from a boundary](physical_gap_boundary.md). This proof deliberately uses those substantial earlier comparisons. It needs no expansion property of the given graph or of the selected induced set.

## Statement

Use any fixed function \(f_0\) on positive integers with \(s f_0(s)\to\infty\). There are \(\eta>0\) and a finite \(C\), depending only on this function and the named inputs, such that the following holds. Let G be finite, simple, dyadic-free and have order at most N. Give it any additional marked sites. For a vertex set S let b count each site in S that is marked, has degree below three in G or sees a neighbor outside S. Suppose V is nonempty, of order n, and
\[
                      b(S)>|S| f_0(|S|)
                        \quad(\varnothing\ne S\subsetneq V).
\]
Then
\[
                    n\le C(1+b(V)).
\]
In particular \(b(V)\le\eta n\) forces bounded order. There is no monotonicity assumption on \(f_0\). The assumption \(b(V)\le\eta n\) does not follow just from \(b(V)\le n f_0(n)\) unless the profile is sufficiently small at the tested n.

## Proof

Take an integer \(J\ge3\) so that \(s f_0(s)>2\) whenever \(s>J\). Use \(X=G[V]\) and mark the \(b(V)\) indicated sites and any further sites needed to have at least three marks, handling order below three directly. Every low site of X is marked.

Suppose a connected open set U has two exterior neighbors x,y in X, with all of \(U\cup\{x,y\}\) unmarked. Put \(S=U\cup\{x,y\}\). Every vertex of U has its full original star inside S, so \(b(S)\le2\). As S is proper in V this forces \(|S|\le J\). In particular there can be no candidate support of price above J in the matching theorem. Applying that theorem to X with the empty maximal family gives
\[
                         n\le C_J(4+b(V)).
\]
This proves the result. One can take \(C=4\max(1,C_J)\), \(\eta=1/(2C)\).

Consequently every inclusion-minimal nonempty V passing \(b(V)\le |V|f(|V|)\) is bounded if \(f\ge f_0\) and eventually \(f(n)\le\eta\). For linear packing, for instance, fix \(f=f_0+\theta\) with \(f_0\to0\) and \(0<\theta<\eta\). If the full graph initially has at most \(\theta|G|/2\) exposed sites, repeat the [marking argument](bounded_star_piece.md#5-a-packing-consequence-that-allows-repeated-exterior-vertices). At each step the small set has bounded order and its interior is nonempty if \(f<1\) throughout. Taking \(f_0\le 1/4\) and \(\theta\le1/4\) gives a linear total of pairwise disjoint nonadjacent interiors. Contacts can be reused.

This proof does not bound the order of all of G. A family of arbitrarily many copies of bounded true two-terminal pieces is one of the possibilities the matching input allows.
