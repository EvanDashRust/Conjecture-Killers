# Expansion up to the exponent furnished by disjoint paths

2 January 2027 UTC. This uses [the long chain with one deleted vertex](radial_long_chain.md) inside [the majority proof](expander_terminal_majority.md). The geometric radius for a single private opening is much smaller than the initial cycle price in the signed calculation. The new arithmetic needs only a path cutoff there. We no longer use a moment bound on the order of a link or a local budget of order \(b^{2+\xi}\) at its terminal maximum b.

## 1. A lower requirement on paths and the upper rate

Use X simple, 2-connected, dyadic-free on \(m\le2N\) sites with z below degree three and numerical one-defect comparison strictly below N. Assume [the terminal-majority inputs](expander_terminal_majority.md#1-the-concentration-alternative) for geometry, price stabilization, activation and the final concentration step. Either final local comparison in §§6–7 there works. For signed price extraction use instead the inputs enumerated in [the chain proof](radial_long_chain.md#1-chain-statement), including its arithmetic and service dependencies.

Let h grow and \(z=O(h)\). Assume a set of h actual terminals has [the retention property](expander_terminal_majority.md#1-the-concentration-alternative) with fixed \(C\ge1\), so after any deletion of \(j\le h/(10C)\) vertices there is a component retaining at least \(h-Cj\) terminals. Suppose \(m=h^{O(1)}\). For \(R>0\) let \(P_R(X)\) be the largest number of disjoint simple paths in X having at least R vertices each. If at some fixed \(0<\sigma<1\)
\[
                  P_{\lceil h^{1-\sigma}\rceil}(X)
                                      \le h^{1-\sigma},           \tag{1}
\]
then a deletion of \(o(h)\) sites leaves the majority in a component of order \(O(h)\) containing \(\Omega(h)\) of the original z low sites. Thus failure of concentration requires disjoint long paths at every such scale. The actual low count is made **before** the deletions.

For a fixed \(0<\delta<1\) satisfying [the uniform path estimate](radial_uniform_all.md#1-statement-and-order-convention), put \(p=1/(1-\delta)\). In particular the written exponent there, reduced if necessary to at most \(1/4\), is eligible. The same concentration conclusion holds whenever
\[
                    m=O(h^q),\qquad 1<q<1+p .                   \tag{2}
\]
Indeed a family of h disjoint paths has total order at most \(O(m^{1-\delta}h^\delta)\). Use the bound on any smaller list if there are fewer. At \(R=\lceil h^{1-\sigma}\rceil\) this gives
\[
                 \min(P_R(X),h)\ll h^{1-(1+p-q)(1-\delta)+\sigma}.
\]
Choose \(2\sigma<(1+p-q)(1-\delta)\) for (1). The dependence on the actual p is the reason to use the path estimate **before** lowering its exponent for any other purpose.

Consequently, with the block and full-star inputs of §6, the physical outside expansion at either minimum satisfies
\[
                 \boxed{\alpha(X)=o(m^{-a})\quad
                 \text{for every fixed }a<\frac{p}{1+p}
                                              =\frac1{2-\delta}.} \tag{3}
\]
The same upper exponent with an extra \(O(z/m)\) term is available at arbitrary damage. These are fixed-exponent results with unevaluated constants. They do not prove a uniform lower bound on expansion in the original minimum. No assertion at the endpoint \(p/(1+p)\) is intended.

## 2. Two different costs in a trial

We prove the concentration claim under (1). Fix an irrational
\[
           0<\theta<\min(10^{-6},\sigma/4000),\qquad
           r_0=\lceil h^{1-1000\theta}\rceil,\quad
           r_1=\lceil h^{1-30\theta}\rceil,\quad
           L=\lceil\log_2(2m)\rceil .
\]
Then \(P_{r_0}(X)\le h^{1-\sigma}\). Every later witness in an induced subgraph of X counts at this same host. The following choices replace the parameters of [the protected trials](expander_terminal_majority.md#4-preserving-the-two-contacts), with upward rounding.
\[
 \begin{aligned}
    R&=r_1L^{22},& M_0&=r_1 h^{5\theta}L^{29},&
                    M_1&=r_1 h^{5\theta}L^{31},\\
    f&=h/L^9,& K&=h/L^{12},&
                    k_i&=h/L^{16+4i}\quad (0\le i\le3).
 \end{aligned}
\]
Run the [majority geometry](expander_terminal_majority.md#2-geometry-with-terminal-weights) measuring terminal weights, including the two-round skeleton, the \(\gtrsim h\) bag size, retention through suppressions and anchor inheritance under further deletion. All these use only the deletion rule. Work after explicit deletion on the majority itself. Only the explicit list has incidences to this component from outside it.

Use [gate-slab cleaning](expander_gate_slabs.md#4-a-cleaned-graph) at \(r_0\), including private openings, hanging groups and the additional cuts for private orders above \(N/10\). Cleaning uses the **actual paths** of (1) and charges \(O(P_{r_0}(X)+1)\) deletions even over nested operations. For the order exceptions the lost regions are disjoint and total at most \(2N\). Each excluded private part is outside the new majority once its one or two contacts are deleted, by the \(o(h)\) bound on its terminal weight. Accordingly

* every feasible unrestricted-pairing demand of rank at most 12, including the allowed suppressions, costs \(O(r_0L)\),
* every simple path in the open part of any one private link or group has fewer than \(r_0\) vertices,
* a simple path in a whole link, including its two poles, has length at most \(3r_0+4\), by splitting at the poles. This holds for arbitrary ends.

In particular every private fold at one link uses at most \(N/10+3<N\) sites at large h. No hypothesis that that opening has order \(O(r_0)\) is available.

Use the ordinary price cutoff R for [simultaneous stabilization](stable_palette.md). There are \(O(L^2)\) restarts with a trial budget f, giving \(O(h/L^7)\) explicit sites in total. The common ordinary modulus H at the stabilized state E and in its trials is bounded by \(O(r_0)\) using any cleaned restriction, by the doubled-price tests. The required cleaned restriction exists by (1). The cyclic prices propagated from E are signed sums of \(O(L)\) current offers. We include fresh exterior-label offers by [the station test](theta_prices.md), with its ordinary alternative when the label is inside E. A previously occupied exterior label outside E will be treated as unavailable regardless of whether its activation was used.

The [buffer proof](expander_terminal_majority.md#4-preserving-the-two-contacts) now applies with the same endpoint distribution \(O(1/h)\) per terminal, and losses \(O(h/L^7)\) in any one majority. Indeed \(M_1=o(k_3)\) and \(P_{r_0}(X)=o(k_3/L^{100})\). Thus the short hits in each prefix test, the law and the L samples per exit still have the indicated bounds. The sampled tails avoid a specified passage, with probability cost controlled by its **length** \(O(r_0)\) and the buffer ranks. They need not avoid its whole opening. An individual step including the two alternatives costs \(O(RL)\) ordinary sites, and an auxiliary joining path or reset costs \(o(R)\). This uses \(m=h^{O(1)}\) for the logarithms and the union bound. The simultaneous exits are the actual disjoint paths in the sublist argument of that proof, with the same eligibility of initial, ordinary and optional demands.

## 3. The signed requests

Take **every** fixed interval
\[
       [A,B]=[h^x,h^y],\qquad x\ge\theta/2,\quad
                  y=x+\theta/2<1-30\theta,
\]
at the finite list of exponents used below. In the current trial allow \(|Y|\le h^{5\theta}\) occupied exterior labels outside E. We claim that a signed sum of \(O(L)\) current offers lies in \([A,B]\), allowing the same preliminary cleaning and returned cuts as in [the projection proof](expander_promote.md#3-restarting-at-the-right-layer). These operations change the trial before the arithmetic selection. They do not require physical use of the alternative passages considered during a comparison.

Suppose no such request is available. Allow the fixed coefficient of L to cover the \(1000L\) short-cycle tests in [the growing-cycle argument](expander_growing_cycle.md#1-weighted-graph-and-target), the two-station differences, and at least eight doubled individual price tests. Short-cycle lengths in a current cleaned root use three ordinary offers each. The station tests involving earlier stabilized prices cost \(O(L)\) each, and we only use a bounded number of those at once. The short theta tests show that every link minimum in the cleaned root is either below \(A/2\) or above \(B/2\). In a link of the latter type, called heavy, twice every actual transit price is a signed expression in a bounded number of ordinary offers. This uses a theta through that actual option and the same two short returns. All options in one opening have cost \(O(r_0)\) by §2.

At the cleaned root mark heavy links exceptional if they have an otherwise usable omitted label confined to that opening, or at least \(d_e/\sqrt B\) original open low sites at the true minimum price \(d_e>B/2\). The eligible labels here exclude Y. The exceptions cost \(O(h/L^7+z/\sqrt B)=o(h)\) by [the individual charge](theta_prices.md#4-many-signed-prices-from-a-single-link-or-sparse-losses). There is no implicit boundary. On every other heavy link keep the reduced opening of that proof on one shortest passage. The retained exterior incidences are actual edges to Y. In detail, discard all open components off the passage seeing usable omitted labels and retain just the connected region of the passage, restoring actual edges to Y at nonpoles. A lost interior star away from the already deficient sites can cost a position only on the passage. Each such position is reached and two reached positions cannot have doubled separation in \([A,B]\) by the station test. There are
\[
                   O((1+d_e/B)(1+A))=o(d_e)
\]
of them. All the new low counts before deleting Y are \(o(d_e)\) uniformly, including the two poles. The minimum is unchanged. Every through transit in this reduction is an actual option on the original cleaned link.

Apply [the promoted projections](expander_promote.md#2-geometry-inside-a-comparison) with h in place of the scale variable, using terminal retention as in [the terminal version](expander_terminal_majority.md#3-short-paths-without-a-volume-based-expansion-hypothesis). Here are the parameter checks.

* Use \(r_1\) for the **initial cycle** and the allowable geometric bounds. At each cleaned comparison the actual path bounds \(O(r_0L)\) and \(O(r_0)\) of §2 are smaller. A skeleton cycle with \(\Omega(h)\) edges exists by terminal retention. It exceeds \(r_1 L^2\). The middle-length argument starts the growth at \([r_1L^2,10r_1L^2]\). The short closures and all individual price comparisons in the growth cost at most \(r_1 L^{10}<R\). They can be lifted back by the successive physical subdivisions. No arithmetic test is invoked on the eventual long cycle.
* The light-class exception is ruled out by \(A=o(h)\) and the skeleton bag lower bound, just as in [the treewidth check](expander_promote.md#2-geometry-inside-a-comparison). Large y requires no \(A^2\) condition. The window proof uses \(B/A=h^{\theta/2}\), which beats its fixed log losses. The growth iteration needs only a polynomial upper bound on order, and the shrinking estimate for unsuccessful heavy links is \(O(h^{-\theta/2}L^8)\) times the earlier exception count. A fixed depth suffices. Before the earlier arming step, neither calculation uses \(y\le2/3\).
* As in the same promotion proof, return an overspending child's cuts to the parent and refresh its exceptions. Explicitly removed nonanchors can cost at most the two poles of their own earlier opening in the projection. Every removed component outside the explicit list is absent from the new majority with no further boundary. The search has nested retained components, so all the actual cleaning costs including promoted returns at one request are \(O_\theta(P_{r_0}(X)+1)\). The exceptional poles used **only inside** the bounded-depth comparisons may cost \(o(h)\), using terminal retention at that cost. They do not enter the subsequent physical trial list.

This produces a simple cycle in the cleaned root with heavy price at least a fixed multiple of \(r_1L^2\), light price negligible in comparison, and all heavy edges nonexceptional. The assertion is about the final refreshed root. Use its real minimum prices to measure these bills. Omit one heavy link of price \(O(r_0)\) and keep the remaining cyclic order as a chain. Its summed heavy minimum bill D still satisfies \(D\gtrsim r_1 L^2\). Its fixed portions are the light transits of total price \(o(D)\). Its variable pieces \(F_i\) are the reduced heavy openings just measured. They meet only at successive poles by the simplicity of the skeleton cycle. In particular the auxiliary steps through the labels Y can be used in the arithmetic comparison without any simultaneous use of the current physical switches.

## 4. The contradiction on that chain

Take \(T=3r_0+4,\ \kappa=\theta/4,\ \eta=\theta/4\) in [the actual-label chain test](radial_long_chain.md#6-a-real-set-of-deleted-labels). Its scale conditions hold since
\[
 \begin{split}
       a_i=d_e>B/2&\ge h^\kappa ,\\
       D/((1+|Y|)T)&\gtrsim h^{965\theta}L^2 .
 \end{split}
\]
The order and low-site conditions are exactly those of §§2–3 and \(|Y|\le h^{5\theta}<N\). Use no edges between the labels. The whole graph before folding is a real subgraph of X. In the notation of that test put \(q_i=|3K_i-K_i|-1\) at the maximum price \(b_i\). The difference between any two members of \(3K_i-K_i\) is a signed sum of at most eight actual transit prices, by cancelling the common \(2b_i\). Thus twice its absolute value cannot lie in \([A,B]\). In a range of length \(4b_i\) this gives
\[
                q_i\ll(1+b_i/B)(1+A)
                    \ll b_i h^{-\theta/2}\le b_i^{1-\eta}
\]
eventually, by dividing into intervals of length \(B/2\) and using \(b_i\le T<h\). This contradicts the chain test, proving all the requested scales.

In particular no power cap from the order of an individual rung, or uniform assumption of a one-apex passage margin, was made. The order use in (1) is entirely separate from the order bound \(m=h^{O(1)}\) for the logarithms and the arithmetic comparison.

## 5. Activation with a growing initial step

Start \(y_1=\theta,\ x_i=y_i-\theta/2\) and iterate \(y_{i+1}=x_i+\theta\), stopping at the first \(x_i+\theta>1-30\theta\). The choice of irrational \(\theta\) avoids equality, so every request used satisfies §3. At the last scale \(R/h^{x_i}=o(h^\theta)\). The number of scales is fixed.

Use [adaptive signed extraction](expander_signed_scale.md#1-an-adaptive-batch) at each request, costing \(O(L^2)\) actual activations per effective binary switch. For the initial positive switch bound take \(s=\lceil h^\theta\rceil\), using the **first scale itself**. In particular no slowly diverging lower price is needed in §4. Apply [the actual-offset argument](expander_activation.md#2-a-protected-small-grid) with this s. To spell out the cost when s grows, if \(b_1=h^\theta\) is the first upper bound then
\[
                 J=\lceil100s b_1\rceil,\qquad
                 s(J+s)=O(h^{3\theta}).
\]
This supplies the initial progression with step \(j\le s\) and a baseline divisible by j, by retaining the actual offsets of both alternatives. At a later scale the next upper bound divided by the current lower bound is \(O(h^\theta)\), including the last jump to R. The zero-sum groups of size at most \(j^2\) cost \(O(h^{3\theta})\) effective switches per scale. At most j further ordinary switches restore the subgroup of multiples of H modulo j. These computations use the proved gcd H on the cleaned graph, and the internal alternative is available at every additional exterior visit.

The actual count is \(O_\theta(h^{3\theta}L^2)\), including any preliminary \(O(L)\) optional visits. The list of unavailable exterior labels outside E remains below \(h^{5\theta}\) since each such step uses at most one new label. Ordinary reservations cost
\[
         O_\theta(h^{3\theta}L^2 R L)=o(M_0).
\]
The total extra cleaning even if paid separately at every such step is \(O_\theta(h^{3\theta}L^2 (1+h^{1-\sigma}))=o(f)\). The buffer and working budgets fit as in §2. The final correction ranges and representative costs of order \(O(s^2R)\) are \(o(M_0)\). Hence [completion and the stop](expander_beyond_half.md#7-activation-and-stop) apply with the present \(M_0,M_1\). The unrestricted no-switch extension uses joins and resets, with no further per-step gate cleaning. It reserves only \(O(M_1)=o(K)\) actual sites. The terminal version of these steps is [the protected exit argument](expander_terminal_majority.md#4-preserving-the-two-contacts).

As in the original argument the preliminary dyadic range uses no optional visits and requires no odd factor of H as an assumption. The ratio \(M_1/M_0=L^2\) gives the nontrivial odd part, and for bounded H eventually supplies any requested fixed number of consecutive dyadic exponents. In the later test do the optional phase **before** this arithmetic activation. In the stopping certificate its previous-label count is still at most H. The larger exterior count in §§3–4 is used only to prove signed requests after actual reservations.

## 6. Concentration, actual expansion and boundary size

We have now checked all substitutions in [terminal majority §6](expander_terminal_majority.md#6-an-induced-terminal-core-instead-of-an-assumed-volume). To recall the transfer, at large H the stopping proof deletes exceptional anchors and both ends of a maximal matching of charged links. The private transit and arm cutoff \(O(r_0)=o(h)\) makes the remaining path cost \(o(h)\), so the bag lower bound forces \(\Omega(h)\) matched links. Each costs \(\Omega(H)\) real losses, contradicting \(z=O(h)\) on any unbounded-H subsequence. For bounded H use the actual closing queries and the residue exclusion in that same proof. They cost \(O(r_0)\) at the reserved openings. The few rich groups are removed at their one or two poles and the subsequent majority is still taken by real terminal count. The remaining label and batch test at fixed H gives an \(O(h)\)-site majority component containing \(\Omega(h)\) of the initial z by the stated full-star partition. This uses the actual new component order, \(o(h)\) removed sites, and \(m\le2N\). No bound \(m=O(h^{2+\eta})\) remains in that step. This proves the concentration claim of §1.

Here is the expansion consequence including the original order guards. Allow X now to be an arbitrary simple dyadic-free graph of order \(m\le2N\), with \(z=o(m)\) low sites and a block of order at least \(\lambda m\) for fixed \(\lambda>0\). For any fixed \(0<a<1/(2-\delta)\), \(c>0\), on a growing sequence
\[
             \boxed{\alpha(X)\ge c m^{-a}
                  \quad\Longrightarrow\quad
                           z/(\alpha(X)m)\ \longrightarrow\ \infty .}    \tag{4}
\]
Suppose to the contrary the ratio is bounded on a subsequence. The [finite upper estimate](expander_finite.md#1-the-finite-result) gives \(\alpha=\alpha(X)\to0\). Use [mass terminal selection](mass_terminals.md#2-lift-through-an-actual-block) on X with that block as the pool and \(h=\lfloor\lambda\alpha m/16\rfloor\). Inside the block there are at most \(z+4=O(h)\) low sites. For \(j\le h/10\) deletions of block sites, one component in the block retains \(h-j\) of the selected terminals and loses at most \((1+1/\alpha)j\) sites of the block. No extra expansion premise on that component is needed.

We have \(m\ll h^{1/(1-a)}\) with \(1/(1-a)<1+p\), so (2) applies in that block. After its indicated \(o(h)\)-site deletion, its majority component must have order \(O(h)\). But the same component has order \(\lambda m-o(m)\) or greater, whereas \(h=o(m)\). This proves (4). It also proves the following extra lower requirement at the actual measured scale, without (2). Whenever \(m=h^{O(1)}\), \(h=o(m)\), the defect ratio is bounded and the large block is present, (1) must fail at every fixed \(\sigma\in(0,1)\) eventually. The disjoint paths are inside the large physical block. The argument applies for example when the expansion lower bound is any fixed power \(cm^{-a}\), \(a<1\), with \(h=\lfloor\lambda\alpha m/16\rfloor\).

For arbitrary X at all orders with \(z=o(m)\), any sequence at the expansion threshold in (4) with \(z=o(\alpha m)\) already has a block of order \(m-o(m)\). This is the [one-joint test](mass_terminals.md#4-a-remaining-obstruction-at-the-actual-scale), using \(1/\alpha=o(m)\). Thus (3) follows for bounded z. The same reasoning by contradiction gives
\[
                    \alpha(X)\ll_a z/m+m^{-a}
\]
for every X of order at least two under the guard and without a large-block hypothesis. Indeed a violation by unbounded factors would have \(z=o(\alpha m)=o(m)\) and meet (4). At the ordinary minimum n use \(n\le2N-1\), and at the one-defect minimum use its own order N. For a minimum with a cutvertex this last graph-wide estimate still applies without further loss convention.

With the [mark-dependent partition](mass_terminals.md#3-opposing-lower-criteria) use any fixed \(0<a<1/(2-\delta)\) in place of A there. The only modified step is the large-block exclusion (4). The same split and potential yield
\[
             |Y|+\sum_i |A_i|
                  \ll_\epsilon m s^{-a}+z(m/s)^\epsilon
\]
for its full-star groups through size s and \(0<\epsilon<\min(a,1/2)\). When \(a\) is small one may first apply a larger allowed exponent above \(1/2\). To use the same potential at \(a>1/2\), the coarse case still needs only \(\epsilon/2<1/3\), and in the other case \(1/t\ge m^{-a}/2,\ z_{\rm node}=O(m/t)\) for a node of order m as there. In particular [the almost-full lower selection](full_mass_lower.md#6-both-powers-strictly-on-opposite-sides-of-the-square-root) works for every \(a\) in this open range above \(1/2\). Its size gap in (1) there, \(J-1=(1-a)/(a-\gamma)\), can approach \(1/p=1-\delta\). This improves the interval of possible sizes. It leaves room for all selected blocks to have a vanishing fraction of their upper size cap.

## 7. Inputs and limitations

The route from (1) to concentration needs no quotient-rank iteration. The geometric inputs for the trials are the same as in [the earlier transfer](expander_terminal_majority.md), using [the long-chain argument](radial_long_chain.md) at the point where the earlier transfer used a moment-apex comparison. The additional assumption for (2) and the resulting exponents is the disjoint-path power bound at the original 2-connected host. None of the exponents derived here is a power on the order of an arbitrary one-vertex puncture measured without paying for its losses. The compact-support test against expander subgraphs in the ambient minimum can be added separately under the rank inputs.

Run `python -B radial_path_rate_check.py` with NetworkX for [the finite controls](radial_path_rate_check.py) and [receipt](radial_path_rate_check.txt). They include 300 physical alternating paths, 19,904 gain identities, 3,264 independent end accesses, 7,800 actual single-cycle sums, the paired-offer collision tests, signed-list bounds and 900 rational exponent choices. These control geometry and arithmetic on fixtures independently of the dyadic-free and degree hypotheses used for the asymptotic comparisons.
