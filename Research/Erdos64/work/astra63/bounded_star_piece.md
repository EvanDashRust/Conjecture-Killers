# Least exposed sets are bounded at arbitrary degree

31 December 2026 UTC. This closes the high-neighborhood alternative in [minimum star pieces](minimum_star_piece.md) **at the one-defect order comparison**. It does not close the alternative without this order assumption. The proof combines the [two contacts or an edge](pocket_torso.md), [three-port routing](three_port_buffer.md) and [protected chains](signed_chord_chain.md). The small-size alternative remains an independent issue.

## 1. Theorem

Take a positive nonincreasing function f on \([1,\infty)\) with \(f\le1/4\) and \(x f(x)\) eventually nondecreasing and tending to infinity. Suppose for all sufficiently large n there is t satisfying
\[
 \begin{split}
       (\log n)^4\le t,\qquad &t^{300}\le n,\\
       f(n/2)-f(n)\ge2/t,\qquad &f(n)=o(f(t^{120})).
 \end{split}                                                      \tag{1}
\]
Use the little-oh along the prescribed choice of parameters. Examples include \(a/(1+\log n)^\beta\) and \(a/(1+\log(1+\log n))^\beta\) for any fixed \(\beta>0,\ 0<a\le1/4\), by choosing a sufficiently large fixed power of \(\log n\) for t. Another example is \(a n^{-1/2000}\) with \(t=n^{1/1000}\).

Let G be finite, simple, dyadic-free and of order at most N for the [one-defect minimum](terminal_comparison.md). Mark any additional sites. For a nonempty set S count in \(b(S)\) each site of S that is marked, is of degree below three in G or has a G neighbor outside S. Count a site at most once.

There is a finite \(B(f)\) such that **every** inclusion-minimal nonempty set V with
\[
                           b(V)\le |V| f(|V|)                      \tag{2}
\]
has \(|V|\le B(f)\). One may therefore find such a bounded set inside any set satisfying (2). No upper bound on maximum degree, incident edge multiplicity at the lost sites, or girth is assumed. The constants are unevaluated and the result does not rule out the first finite example in the one-defect class.

## 2. Joint adjustment from small menus without a common difference

Use \(Q=\lceil t^{13}\rceil\), \(R=\lceil4t+2\rceil\) for large t. Suppose there are at least \(50Q\) supports in a chain. Each offers a translated finite integer menu, of diameter at most R, whose difference gcd is one or two. Translations may be different. All substitutions are independent on the chain. Then there is a baseline price from which every even increase through \(24Q\) is available.

Delete temporarily every menu having any positive difference that occurs at fewer than \(5R\) supports of the original list. At most \(5R^2\) menus are deleted. Pick one of the remaining menus and use **its** difference list. Start with any one positive difference h there. Select additional differences on that list decreasing the running gcd until reaching its final value g, one or two. If the successive gcd values are \(g_0=h,g_1,\ldots,g_j=g\), and difference \(d_i\) reduces \(g_{i-1}\) to \(g_i\), allocate \(g_{i-1}/g_i-1\) supports offering the change \(d_i\). The total number used for these changes is at most \(h/g-1\) by multiplying the successive ratios. Also allocate \(3R\) supports offering h. All can be chosen distinct in the original list since fewer than \(4R\) are needed and each requested difference occurs at least \(5R\) times. Only one pair of prices in a support is prescribed.

From the lower selection in each pair, the increments using just the \(d_i\)'s contain representatives of all multiples of g modulo h. Indeed each step covers the cosets of the former subgroup in the newly generated one. Every such representative costs at most \(R(h/g-1)\). Using also the h increments now covers **every** multiple of g in \([Rh,3Rh]\). This includes the case with no \(d_i\). The endpoints are multiples of g and the width is at least \(2R\).

Restore the remaining menus one by one. If the progression has step one, every addition extends its width by the added diameter by overlap. For step two do the same on its lattice if the added menu has a single parity. If there is a mixed menu, use it first after the allocated supports. From the old lower end plus its maximum to the old upper end plus its minimum every integer occurs, using opposite-parity translates. This costs at most R in width and leaves a unit-step interval of width at least R. The remaining menus all have positive diameter. In all cases the final progression has width greater than \(24Q\). Its lower endpoint can be used as the baseline. Nothing in this calculation counts two prices on the same route at once.

## 3. Set up the protected supports

Suppose the asserted bound fails and put \(n=|V|\to\infty,\ H=G[V]\). All bounded comparisons in the finite congruence inputs hold eventually, since any fixed one-defect graph is ruled out below N. The [boundary argument](minimum_star_piece.md#2-expansion-at-u) applies to marked sites without change. Explicitly, for \(S\subset V\) of size \(s\in[1,n/2]\), let X be the external neighborhood in H of size x. If \(S\cup X=V\) then \(x\ge s\). Otherwise use (2) on V and its strict reverse on \(S\cup X\) and \(V-S\), counting all new losses at X. When \(s+x\le n/2\) this gives
\[
                 2x > s(f(n/2)-f(n))\ge 2s/t .
\]
We need the same expansion conclusion for sets crossing \(n/2\) after adding their boundary. It suffices here to require \((s+x)f(s+x)\ge s f(n/2)\) for \(s+x>n/2\). This holds if \(u f(u)\) is eventually nondecreasing. Thus H has vertex expansion at least \(1/t\).

Take the first dyadic P at least \(1000Q^2\). Reserve \(15P\le t^{29}\) disjoint buffers as in [the entrance construction](expander_entrances.md#3-reserving-connected-sets-before-choosing-the-supports). Use five new buffers for each of \(3P\) supports. We give the parameter checks for replacing \(t=n^{1/1000}\) by (1).

* The preliminary \(O(t^{201})\) removed sites, and the \(O(t^{203})\) bound needed to prevent a large jump in the pruning, are \(o(n)\). Pruned graph diameters are \(O(t\log n)<t^2/2\) for large t.
* The sampling estimate uses only the buffer-size powers of t, with unchanged \(t^{29}\) selection bound. For a specified buffer, deleting the other buffers and then forbidding up to \(t^{43}\) more sites outside it still leaves the large reachable component of the proof, by the same second pruning. All joins retain the length bound Q.
* Before each support remove all buffers and earlier reservations outside them, and prune anew. The buffers cost at most \(t^{80}\) sites and the additional reservations at most \(3PQ<t^{42}\). Hence the final deletion set K has order at most \(t^{83}\), and J has expansion at least \(1/(2t)\). All auxiliary small-side and giant arguments are on J or the separately pruned buffer graphs as specified there.
* The three-port construction takes at most \(t^3\) local passage sites. After deleting those, the two ends and at most two other sites, the giant has diameter \(O(t(t^3+\log n))\), so the short avoidance paths there can still use \(L=\lceil t^{4.1}\rceil\). Their two-deletion certificate costs \(O(t^{12.3})=o(Q)\).

Thus [the interior alternatives](pocket_torso.md) apply at every step, since (1) also gives \(f(t^{120})\ge1/t\). At a true robust edge construct the [three-port support](three_port_buffer.md) involving three inner buffers, with its two outer buffers free for later joins. It has through prices at most Q satisfying a three-against-three signed difference of two.

In the second alternative use the actual two-neighbor component U with robust ends x,y. Use only the two outer buffers of this step, leaving the other three forbidden. To attach x and y to different buffers by disjoint short paths, apply [the two-path argument](expander_entrances.md#6-two-simultaneous-short-attachments). Indeed after at most one deletion in the auxiliary graph, a surviving pole reaches the giant off \(U\cup\{x,y\}\) and the deletion by a first edge. Delete the opposite pole and the possible one other vertex in J. The chosen pole is robust and sees the same giant. No simple path to it can first go inside U since the only other exit was deleted. The giant intersects the pruned graph of an available buffer and the same small path-union proof applies. The two attachments can be fixed independently of the choice of passage in U. The resulting support including all passage alternatives has order and prices less than Q and offers a translate of a menu of diameter at most R with gcd one or two.

The five-buffer reservations in the first type lie outside all **outer** buffers, although they can enter the assigned three inner ones. Subsequent construction avoids every buffer and every prior reservation off the buffers. Thus the \(3P\) supports are fully disjoint. The final joins between outer roots avoid all other buffers including all inner ones, with the same additional forbidden budget \(3PQ+10P<t^{43}\).

## 4. The cycle

Follow [the three-chain construction](signed_chord_chain.md#3-a-routing-test-that-has-no-surplus-requirement). At the first \(100Q\) supports of each chain one of the two types occurs at least \(50Q\) times. In the second type §2 gives a true baseline with every even increase up to \(24Q\). For the first type use the [disjoint triple selection](three_port_buffer.md#5-matching-at-linear-cost). There is a triple with change two whenever more than \(4(2Q+1)\) such supports remain. Taking disjoint triples until reaching that threshold yields at least \(12Q\) of them, sufficient for the same adjustment. Set every other passage arbitrarily. In either case every selected price is at most Q, including the baseline choices.

Thus the first \(100Q\) supports with their joins cost at most \(300Q^2\). Extend each chain to a first baseline length at least \(P/2-12Q\), still below \(P/2-9Q\), using at most P supports per chain. The two trees at the ends give an even cycle between \(P-24Q\) and P by the pairwise parity argument. One of its chains can supply the exact missing increment, without changing any part used by the other chain or by the trees. This is a genuine simple cycle of length P, a contradiction.

This proves the theorem under its cited written inputs, including those of the bounded congruence argument. Among those inputs are earlier limiting and computer-assisted steps. The proof neither evaluates a bound for the minimum order N nor assumes an implication from an asymptotic denial to exclusion of a particular finite witness.

## 5. A packing consequence that allows repeated exterior vertices

Let G have order m and d low sites as in §1. Start with the low sites marked. While the total number of marks is at most \(m f(m)\), the full set is eligible. Choose an inclusion-minimal eligible set V for the **current** marks and mark all vertices in V. This progresses since at most \(|V| f(|V|)\) were already marked. It uses only sets of bounded size, with the bound independent of the marks.

Keep the unexposed interior of each selected set. It has all original stars into that set, and at most \(|V| f(|V|)\) exterior neighbors. Distinct interiors are disjoint and there is no edge between them. Indeed all neighbors of an earlier interior are already marked when a later interior is selected. These statements allow repeated use of a high-degree vertex as a boundary label. The total number of interior vertices exceeds \((3/4)(m f(m)-d)\) when the latter expression is nonnegative. This uses that each interior accounts for at least three quarters of the order just selected. In particular there is no degree factor in this estimate.

The bounded regions are not necessarily 2-connected and need not have only two contacts. A new comparison or a compatible global assembly is still required. The [finite controls](check_bounded_star_piece.py) and [receipt](check_bounded_star_piece.txt) test the additive construction and the marked packing. The simultaneous route verifiers are linked in the respective input notes.
