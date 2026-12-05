# Even nonbacktracking trace in irregular graphs

These are written estimates for the physical nonbacktracking walk on oriented edges of a finite connected undirected graph. Put `M=2|E|`, use the uniform law on oriented edges and its normalized `L²` inner product. The stochastic transition `P` takes `(u,v)` to `(v,w)`, `w≠u`, uniformly among the `deg(v)−1` choices. It is doubly stochastic. Assume all degrees are at least two. Write `J` for orientation reversal and `T` for the symmetric block at each tail sending `(v,u)` to each `(v,w)` with `w≠u` at probability `1/(deg(v)−1)`. With operators acting on column functions `P=JT`, `P*=TJ=JPJ`. A tail block has eigenvalue one on constants and `−1/(deg(v)−1)` on their orthogonal complement.

### Even trace when all degrees are at least three

For a nonreal eigenvalue `λ` with right eigenvector `f`, `TP=TJT` is Hermitian, hence `⟨f,Tf⟩=0`. Since the spectrum of `T` now lies in `[−1/2,1]`, the inequality `t²≤(t+1)/2` there yields

    |λ|²||f||² = ||Tf||² ≤ (⟨f,Tf⟩+||f||²)/2 = ||f||²/2.

All real eigenvalues contribute nonnegative terms at even powers and the eigenvalue one occurs. Counting algebraic multiplicity, without assuming diagonalizability, gives for every even `L`

    trace(P^L) ≥ 1−M 2^(−L/2).

This uses no mixing or bipartiteness assumption.

### Passing an ordinary positive gap to the oriented-edge symmetrization

Let `γ` be the upper spectral gap of the ordinary vertex random walk with stationary weights `deg(v)/M` (the bottom of the spectrum may equal minus one). Put `Q=(P+P*)/2`. For each `v`, write `a_i=f(v_i,v)`, `b_i=f(v,v_i)`, `A=mean(a)`, `B=mean(b)` and `g_v=(A+B)/2`. Set

    D_v=Σ_i(|a_i−g_v|²+|b_i−g_v|²),
    E_v=(deg(v)−1)^(-1) Σ_{i≠j}|a_i−b_j|².

The Dirichlet energy of `Q` is `Σ_v E_v/(2M)`. For `d=deg(v)≥3`, expansion around `A,B` and Cauchy–Schwarz on the omitted diagonal give

    E_v ≥ d|A−B|²+(1−1/(d−1))(Σ|a_i−A|²+Σ|b_i−B|²) ≥ D_v/2.

Let `D=Σ D_v`. Comparing `g_u` and `g_v` through `f(u,v)` and `f(v,u)` gives `Σ_{uv∈E}|g_u−g_v|²≤D`. The weighted mean of `g` is the mean `μ` of `f`. The exact two-incidence variance split then gives

    Var(f)=D/(2M)+M⁻¹Σ_v deg(v)|g_v−μ|² ≤ (1/2+1/γ)D/M.

If all degrees are at least three this proves `γ_Q≥1/(2+4/γ)`. If bivalent sites occur, assume there is a branch vertex and every maximal chain of bivalent sites has at most `K` **edges between its incident branch vertices**. The two branch ends may coincide. On each chain `z₀=u,…,z_l=w`, select an arbitrary end `u`. Write `h_i⁺,h_i⁻` for `f` at the two orientations of edge `z_(i−1)z_i`. The sum of the interior `E_v` is `Σ_{i<l,±}|h_i^±−h_(i+1)^±|²`. Since each interior `g_v` is the least-squares local mean, telescoping to `g_u` gives

    Σ_int D_v ≤ 2Σ_{i,±}|h_i^±−g_u|²
              ≤ 2K²(Σ_±|h_1^±−g_u|² + Σ_int E_v).

The initial arc entries form disjoint subsets of the respective branch `D_u` as the chains vary. Thus `D≤(2+4K²)Σ_v E_v` and one may take

    γ_Q ≥ 1/[(4+8K²)(1/2+1/γ)].

### Few bivalent sites control nonreal eigenvalues

Suppose the stationary tail mass `p` of bivalent vertices is at most `1/16`. Normalize a nonreal eigenvector by `||f||=1`, put `s=1−|λ|` and `l=1−|λ|²`. The total squared variation within outgoing degree-at-least-three blocks is at most `4l/3` because each nonconstant component there loses a fraction at least `3/4` of its squared norm under `T`. The identity `⟨f,Tf⟩=0` gives

    1 = Σ_v (1+1/(deg(v)−1)) Var_out(v) ≤ 2l+2||1_biv f||²,

where each `Var_out` includes its normalized arc weight. Also `P|f|≥|Pf|=|λ||f|`, so `γ_Q Var(|f|)≤s`. As `mean |f|≤1`,

    ||1_biv f|| ≤ √p+√(s/γ_Q).

If `s≤γ_Q/32`, this upper bound is at most `1/4+1/√32`; its square is less than `0.183`. The preceding lower bound is at least `(1−4s)/2≥3/8`, since `γ_Q≤2`. Thus all nonreal eigenvalues have modulus at most `1−γ_Q/32`. At even powers the trace is at least `1−M exp(−Lγ_Q/32)`.

### Uniform entry bounds

In all cases `||((I+P)/2)f||²≤(1−γ_Q/2)||f||²` for centered `f`. Use the central binomial term of `((I+P)/2)^(2k)` and nonnegativity of every entry to get

    P^k(a,b) ≤ 2√k [1/M + exp(−k γ_Q/2)]     (k≥1).

This remains valid near bipartiteness. In the special case of minimum degree at least three there is a constant upper prefactor at a possibly later time. The scalar inequality `(1−t)²≤3(1−t²)` on `[−1/2,1]` gives `||P h−J h||²≤3(||h||²−||P h||²)`. By `J²=I`,

    ||f−P² f||² ≤ 6(||f||²−||P² f||²).

For nonnegative `f`, `v=(f+Pf)/2` has `||v||²≥||f||²/4`, and `||v−μ||≤||(I−P)v||/γ_Q=||f−P²f||/(2γ_Q)`. Therefore

    ||P² f||² ≤ (1−γ_Q²/6)||f||²+(4γ_Q²/6)μ².

Iterating from a state indicator gives `||P^k 1_b||²≤5/M²` when `k=2⌈6 log(M)/γ_Q²⌉` or later. The same holds for `P*` by reversal. Cauchy–Schwarz in the middle of a walk then gives `P^(2k)(a,b)≤5/M`; later times inherit this bound by stochasticity.

### Girth and physical simplicity

If girth is `g`, fix `R=⌊(g−1)/2⌋`. From a specified arc there is at most one nonbacktracking `R`-step continuation to a prescribed final vertex, since otherwise two distinct paths of length `R` give a circuit of length at most `2R<g`. Its weight is at most `2^(−R)` at minimum degree three. In a bivalent-chain core as above any `R` consecutive choices include at least `⌊R/K⌋` branch vertices; the corresponding bound is `2^(−⌊R/K⌋)`. Longer continuations satisfy the same estimate by conditioning on their last `R` steps. A nonbacktracking path returning to its initial head in fewer than `R` steps is impossible by girth, even when it has a tail at the seam.

Suppose entries `P^k≤b/M` for `L/2≤k≤L`. The trace mass of closed cyclic walks with a repeated head at a specified pair of times is at most `b 2^(−⌊R/K⌋)`: rotate to use the shorter gap `k≤L/2`, sum `P^k(e,f)P^(L−k)(f,e)` over all starting arcs `e` and arcs `f` with the same head as `e`, and apply the suffix bound above. Sum over at most `L(L−1)/2` choices of the pair. For a specified undirected edge, trace mass using it is at most `2Lb/M` by a union bound on the two orientations and cyclic invariance. Positive trace left after these subtractions produces a genuine simple cycle of length exactly `L`. The positive support consists of physically closed nonbacktracking arc walks; distinct heads are precisely distinct vertices around the cycle.

For a bounded-degree vertex expander with vertex expansion `h`, ordinary conductance is at least `h/Δ`, where `Δ` is the maximum degree: the smaller side by cardinality has at least `min(vol S,vol complement)/Δ` vertices. The usual Cheeger inequality gives a positive upper gap. In general core extraction must establish an actual profile and bound the bivalent chain length before applying these estimates. These are mathematical arguments, with no Lean replay asserted.
