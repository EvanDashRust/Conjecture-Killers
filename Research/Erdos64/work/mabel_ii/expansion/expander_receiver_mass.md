# More than linear total degree at the large receivers

2 January 2027 UTC. The [internal fan](expander_local_reuse.md#1-input-and-statement) survives removing an arbitrary small list of actual sites if their combined exposure cost is at most a fixed multiple of the width. This rules out paying its entire conclusion with even a large fixed multiple of the width in degree.

## 1. Removing the whole upper tail

Use the short balanced demand hypothesis there with parameters \(h,L,c,k\), physical subgraph G and \(b=O(h)\) sites missing original X incidences. Then for some **fixed** \(c_2>0\),
\[
                  \boxed{\quad
           \frac1h\sum_{\deg_G v\ge c_2 h/L^3}\deg_G v
                          \longrightarrow\infty .
                           \quad}                               \tag{1}
\]
The statement holds along any growing sequence with the indicated inputs. In fact take \(c_2\) smaller than the coefficient for the same internal fan with matching lower bound \(c h/2\) and the same k.

Here the fan coefficient can be taken independent of the fixed upper bound on \(b/h\). Indeed the construction uses a matching of at least \(c h/4\) after current exclusions. The endpoint graph and its geometric constants then depend only on this demand and the fixed exponents. The choice of \(c_1\) at the [selection of matching links](expander_local_reuse.md#2-a-stage-and-its-possible-charges) uses only these constants, and the served fraction and optional batch thresholds depend only on the indicated fixed inputs and k. The bound on \(b/h\) is used in [the final budget induction](expander_local_reuse.md#6-releasing-a-barrier-on-a-later-payment) to ensure that the accumulated new losses are \(o(h)\) and that all stages cannot pay. How large h must be may depend on this fixed bound.
If (1) fails, let Y be the displayed upper tail with \(\sum_{v\in Y}\deg_Gv\le C h\) on a subsequence for fixed C. Then \(|Y|\le C L^3/c_2=o(h)\). Delete all edges incident to Y, leaving the sites as isolated names even when in A. In this new real subgraph \(G'\) of X the number of missing-star sites is at most
\[
                         b+|Y|+\sum_{v\in Y}\deg_G v=O(h).
\]
Every previous balanced linkage in G loses at most \(|Y|\) paths. Thus \(G'\) satisfies the same hypotheses at \(c h/2\), without requiring that it be induced or connected. The internal fan gives one site of degree strictly above \(c_2h/L^3\) in \(G'\), impossible. This proves (1). It does not assert that every incident edge counted in that formula itself belongs to an activated arm.

## 2. At a width witness

Hence in [the local width consequence](expander_local_reuse.md#7-local-width-consequence) at \(w=1+\operatorname{tw}(G)\ge n^\beta\), \(b=O(w)\), \(0<\lambda<1/2\), the high marginal-cost alternative or (1) must hold, replacing h by w and decreasing \(c_2\) by a fixed factor. In particular on that proof's inputs one has
\[
                  \sum_{\deg_G v\ge w^\tau}\deg_G v
                              =\omega(w)\qquad(0<\tau<1/6).
\]
For this last assertion take \(3\tau<\lambda<1/2\); the high-cost case supplies even \(w^{1+\lambda-o(1)}\) such incidences. At independent high sites in X each charged G-neighbor has X-degree at most three, so at least one third as many **different physical sites in G** are incident to the charge. All but possibly the one original low site are cubic. The use of the high-cost branch can be replaced by any higher threshold established there.
