# Pass 815 — smaller-order replacement forces bridge-dominated thin corridors

**Status: new vertex-minimality constraint, using actual terminal-menu containment and three-coordinate exact rounding.** Pass 814 forced many ordered two-vertex separators in every sufficiently large near-linear ball. We can now show that its long clean serial corridor must be overwhelmingly joined by real bridge edges, rather than by identified degree-four block contacts. The resulting bridge edges all belong to one actual two-edge-cut class of the ambient minimum. This upgrades the quadratic separator obstruction to quadratic **two-edge cuts**, and yields all-root superlinear growth under 3-edge-connectivity, without a vertex-connectivity assumption. The genuine-defect minimum may still have long two-edge-cut classes; no unrestricted vertex ceiling or numerical rate is claimed.

## 1. The actual comparison setup

Let H be a vertex-minimal dyadic-free graph in the one-defect class (minimum degree at least two, at most one bivalent site). The argument also applies to a vertex-minimal unrestricted minimum of degree at least three, provided the tested local blocks have order strictly below the one-defect cutoff N. We use this strict local order range throughout; no unknown N-dependent absorption.

Let Q be a real full-star two-terminal serial corridor in H with distinct ends s,t, private open vertices, all H-incidences at open vertices retained, no actual global low site in its open part, and an actual exterior bypass as in Passes 808–809. Suppose Q starts and ends with nonbridge blocks. A leading or trailing bridge can be removed before applying the theorem, so the new endpoints are the original contacts of the first and last nonbridge blocks; the removed bridge stays outside the new corridor. At the resulting true ends the degree inside Q is two. Retain at least two nonbridge blocks.

Write g for the number of nonbridge blocks, f the number of joins by identification of their consecutive ports, and j=g−1−f the number of ordinary single-edge joins. There cannot be successive bridge edges between nonbridge blocks, because an open degree-two junction would be an original low site. For each block i write w_i for its physical order, d_i,p_i for its true min/max terminal prices. All its nonports have full original degree at least three and both ports have degree at least two. Since the block is strictly below N, both ports must be bivalent: otherwise the block is itself a smaller one-defect witness.

As usual all terminal choices in distinct blocks concatenate independently. Define the true corridor order and extrema
\[
              w=\sum_i w_i-f,\qquad
              d=\sum_i d_i+j,\qquad p=\sum_i p_i+j.
\]
Assume g≥αw for a fixed α>0. We will prove, uniformly for sufficiently large w,
\[
          \boxed{ f\le C_\alpha(U+1),\qquad
                   U=\max(1,\max_i p_i)=o(w). }                 \tag{1}
\]
In particular f=o(w), and j≥αw−o(w). This is a comparison in the **actual vertex minimum**, not a claim about arbitrary locally realizable dyadic-free chains.

## 2. The actual interval to be preserved

The strict finite [three-edge comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md) gives p_i−2d_i≥3. Hence
\[
               p-2d\ge3g-j\ge2g+1,\qquad
               p-d\ge2\alpha w,\qquad
               w-d-1\ge p-d .
\]
The last inequality uses p≤w−1 for a physical simple path.

By Pass 806 applied to a longest passage in each individual block with its two bivalent sites, \(p_i+1\le\gamma w+5C_\gamma\) for every fixed γ>0. Thus U=o(w) uniformly. Apply the constructive seed argument of Pass 809: \(\sum_i w_i\le2w\), g≥αw, so there are linearly many blocks of order at most a fixed K_\alpha. For sufficiently large w choose U such bounded blocks. Their independent unit pairs from the [strict-sub-N unit-passage theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/unit_passage.md#two-terminal-consequence) supply an actual consecutive interval seed of width U. Each other block can add either real extremal price, whose difference is at most U. The resulting integer intervals overlap or abut. Bridges have fixed price one. We obtain a genuine whole-corridor menu interval [a,b] with
\[
                     d\le a\le d+K_\alpha U,\qquad
                     p-K_\alpha U\le b\le p .                  \tag{2}
\]
This justification is deliberately not a claim that every individual block has a complete interval at either extreme.

## 3. A three-coordinate rounding lemma

For a finite list of real vectors v_i∈R³, and a common factor 0<t<1, there exist coefficients x_i∈[0,1] with at most three fractional entries and \(\sum_i x_i v_i=t\sum_i v_i\). Start all entries at t. If more than three are fractional, four associated vectors are linearly dependent. Move along a nonzero dependence supported on those entries in either direction until some entry reaches 0 or 1; preserve all three sums and the box constraints. Repeat. This is a finite argument, not a numerical approximation.

Round the remaining at most three entries **down**. For nonnegative coordinates this gives a subset with each coordinate sum no greater than the fractional target. The shortfall in any coordinate is at most three times that coordinate's maximum. We need a lower approximation only on the shortest-price coordinate, whose individual maximum is small by the weak path theorem. The physical-order coordinate need not be uniformly small: rounding down can only make our smaller-order comparison safer, so a single huge block is not an obstacle.

## 4. If there are too many identifications, build a smaller actual corridor

Assume f>0. Put
\[
             e=\alpha f/4,\qquad
             t=\frac{d+e+1}{d+f+1}\quad (0<t<1).
\]
For every original block take the nonnegative vector
\[
                             (d_i+1,\ p_i+1,\ w_i).
\]
The three total coordinates are \(d+f+1,\ p+f+1,\ w+f\). Apply the rounding lemma and retain only entries equal to one. Make **disjoint copies** of those retained actual blocks and join every successive pair of ports by an ordinary single edge, with no identifications. Preserve the names of the original ends s,t as its first and last bivalent ports. For sufficiently large w in the comparison below at least two blocks remain, since the new minimum length is Ω(w) and no individual p_i exceeds o(w). There is therefore no duplicate edge between the two exterior end labels. The new chain has full internal degrees at least three, and no other exterior incidences.

Write d',p',w' for its true extrema and physical order. All joins are single edges, so the first two sums decrease by exactly one, and the third sum is its order. Since d_i+1≤U+1, rounding gives
\[
 \begin{split}
         d'&\ge d+e-3(U+1),\\
         p'&\le t(p+f+1)-1,\\
         w'&\le t(w+f).
 \end{split}
\]
The two target slacks are explicit:
\[
\begin{split}
 p-\{t(p+f+1)-1\}
       &=\frac{f(p-d)-e(p+f+1)}{d+f+1},\\
 w-t(w+f)
       &=\frac{f(w-d-1)-e(w+f)}{d+f+1}.
\end{split}
\]
Both numerators benefit from the same \(p-d\ge2\alpha w\). All of \(p+f+1,\ w+f,\ d+f+1\) are at most 2w (since f≤g−1≤w−1 and p≤w−1). Thus the two slacks are each at least \(\alpha f-e=3\alpha f/4>0\).

If f is larger than a sufficiently large fixed multiple C_\alpha(U+1), then e−3(U+1)≥K_\alpha U and the first target slack is at least K_\alpha U. By (2),
\[
                         a\le d'\le p'\le b,\qquad w'<w.
\]
Every actual terminal path length of the replacement is therefore an integer in the original **complete** interval [a,b]; its exact path menu is not assumed to equal that interval, only to be a subset.

Replace Q's open vertices and interior edges by this actual chain, keeping the outside graph and both ends. End degrees inside are unchanged (two bivalent ports); all new interior vertices have degree at least three, and the original low site if any remains outside the open region. Any cycle in the new graph either lies inside an actual copied block (dyadic-free), lies in the unchanged exterior, or uses a real terminal passage of the new corridor together with a real exterior path between s,t. In the last case the new passage length lies in [a,b], so using a real original Q passage of the **same length** produces a simple cycle of that same length in H. Simplicity and independence hold because the open parts are private; no virtual route or only extreme-value matching is involved.

The new graph is strictly smaller in vertex order and still belongs to the relevant dyadic-free minimum class. Contradiction. This establishes (1).

This argument explains why a linear supply of identifications is too costly: turning them into bridges increases minimum passage length per copied vertex, while **decreasing** both the order/minimum ratio and maximum/minimum ratio. Retaining a carefully chosen subset of blocks then matches the original certified terminal price interval at strictly smaller physical order. Choosing the subset by three-coordinate rounding is what avoids any assumption that all blocks have bounded order or identical menus.

## 5. Consequence for every sufficiently large near-linear ball of a true minimum

For fixed A, Pass 808 gives in any large completed near-linear ball |B_R(o)|≤A(R+1) a private full-star two-ended corridor with Ω_A(R) blocks and order O_A(R), excluding the original low site. Its local order is strictly below N by the size slack in Pass 809 (and is certainly proper in the true one-defect minimum). Delete at most the two leading/trailing bridge edges if necessary to start and end at nonbridge blocks. Since successive bridges cannot occur, there are still g≥c_A R nonbridge blocks and w≤A(R+1), in particular g≥α_A w. Apply (1).

The real joining-edge count j=g−1−f is now Ω_A(R), with f=o_A(R) uniformly (since U=o(w) and w=O_A(R)). These are genuine actual H-edges, not collapsed graph edges. Any two of them cut off the nonempty intermediate sequence of blocks from the rest of H, because all open stars are private and there are no other connections between that segment and the outside. Thus **every unordered pair of these joining edges is an actual two-edge cut of H**, cutting off a region that avoids the original global defect. Equivalently every simple cycle containing one such joining edge must contain all of them, so they lie in one actual cycle-incidence equivalence class (also called a series class). In particular the number of distinct real two-edge cuts is at least
\[
                           \binom{j}{2}=\Omega_A(R^2).
\]
This strengthens the two-vertex separator obstruction of Pass 814: a thin ball in a vertex minimum is not merely a long 2-vertex-separator corridor. Its clean ordinary corridor is asymptotically **bridge-dominated** in the sense above.

If H is 3-edge-connected, no two distinct edges can disconnect it. Consequently for this branch of the vertex minimum every fixed A has a uniform threshold R_A above which **no** completed radius-R ball is near-linear with multiplier A. As in Pass 814, diagonalization gives a graph-independent all-root lower multiplier F(R)→∞ with |B_R(o)|≥(R+1)F(R) for every completed radius in that class. This extension does not even require 3-vertex-connectivity.

For the genuine-defect branch, the next target is now sharp: bound the length of one actual two-edge-cut class in a least graph, or prove that a long class and the remote component containing the global defect cannot coexist with the independent terminal-menu restrictions. The dyadic cycle spectrum can be analyzed by decomposing this class into a real ring of components, one possibly carrying the original defect, while all other components have full interiors. A bound depending only on fixed small comparison data for that class would remove the remaining near-linear obstruction. We have not established that bound, a numerical power growth rate, a fixed-block universal expansion theorem or an unrestricted ceiling.

## Controls

[Exact BigInt rational rounding control](check_pass815.js) uses abstract nonnegative triples representing pole prices and orders, finds an exact rational kernel dependence for each four fractional entries, verifies all three invariant sums, rounds down, and checks the actual shorter-chain target inequalities. [Receipt](check_pass815.txt). The input triples are illustrative arithmetic test data, not claimed realizable dyadic-free blocks; the actual graph replacement is justified by the analytic menu-containment argument in §4.
