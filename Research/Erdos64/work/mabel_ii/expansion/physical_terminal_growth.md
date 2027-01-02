# The full disjoint-path power in physical neighborhoods of a lower witness

2 January 2027 UTC. This is a lower bound for **actual vertex volume at every radius** around robust terminals, including disconnected lists, not an expansion estimate on an auxiliary graph. We apply Menger repeatedly from increasing inner radii to **the same outer layer**. Each new minimum cut becomes the entire possible new damage list in the next path bound, which recovers the disjoint-path exponent without a logarithmic loss. A sparse set of physical sites pays for failures simultaneously at all smaller hosts.

## 1. Statement

Work in a simple 2-connected dyadic-free X of order \(n\le2N\) under the strict numerical one-defect comparison below N. Let z count its sites below degree three. Use the [guarded disjoint-path theorem](radial_uniform_all.md#1-statement-and-order-convention) at some fixed \(0<\delta\le1/4\), and put
\[
                             p=1/(1-\delta).
\]
For the width step use [the terminal concentration result at that power](radial_path_rate.md#1-a-lower-requirement-on-paths-and-the-upper-rate), including its extra inputs. We separate the generator hypothesis in §4.

Let Y consist of h actual robust terminals in X. Thus at fixed \(C\ge1\), after deleting any \(j\le h/(10C)\) sites one component retains at least \(h-Cj\) terminals. Every sublist obeys the same condition at its own size. Let \(B_R(Y)\) be the **union** of the closed X balls of radius R, \(m=|B_R(Y)|\). Fix \(0<\epsilon<1\).
For an integer \(R\ge1\) put \(s=\max(3,\lfloor R/(100\ln(2R))\rfloor)\). Let \(E_R\) be the following set of **original** sites. Include all z low sites. At each vertex put its incident edges into classes by joining two whenever a simple cycle of length at most s uses both, and taking transitive closure at the vertex. Include every vertex having more than one class. A bound on the number of neighboring incidences of a marked site is never required.

Uniformly on
\[
                         1\le R\le h^{1-\epsilon}
\]
we have the lower bound
\[
            \boxed{\displaystyle
               \frac{|B_R(Y)|}{R^p} + |B_R(Y)\cap E_R|
                           \ \gtrsim_{\epsilon,C}\ h.}           \tag{1}
\]
The sites of \(E_R\) may be omitted from the second term when all the tested stars have connected lists of turns at the stated price and full degree. With the [rank inputs](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), at any scale \(R\ge n^\eta\) for fixed \(\eta>0\) and bounded z the second term is \(O(1)\), at least for sufficiently large n. The same holds for \(R\ge\exp(C'\ln^{3/4}(3n))\) on the stronger quantitative inputs. In particular every robust polynomial-size terminal set in a minimum has at least
\[
                         \Omega_{\epsilon,C}
                         (h^{\,1+(1-\epsilon)p})
\]
sites in its \(h^{1-\epsilon}\)-neighborhood, rounding down. The statement holds also in each actual minimum lobe. Section 5 gives a simultaneous distinct allocation and §6 localizes the conclusion to a paid closure.

## 2. A cheap cut gives a lower witness

For any fixed \(q\in(1,1+p)\), an induced region F of size \(m'=O(h^q)\) with \(o(h)\) actual low sites has bag size \(1+\operatorname{tw}(F)=o(h)\). Otherwise use [the terminal construction](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals) in a block attaining the width. Its low count is at most that of F plus four by the [single-joint argument](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound). With \(\Omega(h)\) robust terminals and \(m'=O(h^q)\) the [concentration implication](radial_path_rate.md#1-a-lower-requirement-on-paths-and-the-upper-rate) puts \(\Omega(h)\) lows there, impossible.

Suppose (1) fails by an unbounded factor. Then \(R,h\to\infty\), since \(m\ge h\) and \(R\le h^{1-\epsilon}\). We have
\[
               m=o(h R^p),\qquad |B_R(Y)\cap E_R|=o(h).
\]
Take \(q=1+(1-\epsilon/2)p\). Ask for disjoint paths from Y to the exact outer layer at distance R, allowing the removal of endpoints. If the maximum is \(o(h)\), take a cut D of that order by Menger. The set U of vertices reached from \(Y-D\) in \(X-D\) is inside the open R-neighborhood. Its actual exterior is contained in D. The induced closure F has size at most m and \(o(h)\) low sites, since every U site has its X incidences and all original lows there were counted in (1).
Any tree decomposition of F has a bag separating the remaining terminals into components each of weight at most half, by taking a centroid after assigning each remaining terminal to one bag containing it. The small width conclusion gives a bag of order \(o(h)\). Delete that bag and D **in X**. Surviving terminals cannot escape U and thus no component retains over \(h/2\), a contradiction. Consequently the number of disjoint paths in this first request is \(\gtrsim h\), using a subsequence if necessary. This is the only use of terminal concentration in (1).

## 3. Successive inner cuts

Write \(B_i\) for the closed neighborhood of Y of radius i in X and \(S_R\) for its exact R layer. For \(i<R\), let \(c(i)\) count a largest family of disjoint paths in X from \(B_i\) to \(S_R\). Thus \(c(i)\) is nondecreasing, \(c(0)\gtrsim h\), and \(c(i)\le m\).

For \(i<j<R\), choose a minimum separating set from \(B_j\) to \(S_R\) allowing the endpoints. One can take the cut inside \(B_R\), with **no cut sites strictly inside** \(B_j\). In fact replacing the starting set by the exact j layer leaves the cut problem unchanged. Every relevant path can be trimmed from its last j site through its first following R site, so we can restrict to the closed annulus. Write \(D_j\) for this cut of order \(c(j)\).

Retain everything reachable from \(B_j-D_j\) after deleting \(D_j\), and restore \(D_j\), taking the induced graph F. It lies in \(B_R\), contains all of \(B_j\), and all its sites outside \(D_j\) have their full X stars. Its low count is at most
\[
                          c(j)+|B_R\cap E_R|=O(c(j)).
\]
From \(c(i)\) disjoint paths keep only their portions through first arrival at level \(j-s\), assuming \(j-i\ge2s+4\). Discard each path whose portion hits \(E_R\). The number discarded is at most \(|B_R\cap E_R|=o(h)\), so at least \(c(i)/2\) remain. They retain at least \((j-i)/2\) edges each.

Each portion is in one actual nonbridge block of F. Indeed at each internal vertex its two successive incidences are linked by a chain of turns on simple X cycles of length at most s **at that vertex**. Each such cycle lies in \(B_j\). Consecutive cycles share an edge, hence are in one block of F. Successive internal vertices use the common intervening path edge, so the block is the same throughout. No claim is needed that the paths share a block with one another. Apply the path estimate in F with its internal low count. Since \(m/N\le2\) and \(c(i)\le c(j)\), we obtain
\[
                c(i)(j-i)\ll m^{1-\delta} c(j)^\delta .          \tag{2}
\]

Take \(k=\lceil\log_{1/\delta}\ln(2R)\rceil\), and let \(i_0=0\) with increments \(i_{a+1}-i_a=\lfloor R/2^{a+2}\rfloor\) for \(0\le a<k\). Then \(i_k\le R/2\), and all increments exceed \(2s+4\) eventually since \(2^k\le2\sqrt{\ln(2R)}\). Iterating (2) gives
\[
      \frac{c(0)}m\le
           \left(\frac{c(i_k)}m\right)^{\delta^k}
           \prod_{a=0}^{k-1}(C_1 2^{a+3}/R)^{\delta^a}
                     \ll R^{-p}.
\]
Here \(\sum_{a<k}\delta^a=p(1-\delta^k)\), \(R^{p\delta^k}\le e^p\), and \(\sum(a+3)\delta^a\) is bounded. This contradicts \(c(0)\gtrsim h,\ m=o(hR^p)\). The proof uses no bounded-degree premise or estimate on the number of times a cut vertex is an endpoint at different radii.

## 4. Paying the exceptional set once

At any site with multiple classes take the parity of the incidences in one class. It vanishes on the short span and is nonzero in X by connecting two neighbors in \(X-x\) at the tested site x. Any representative surjecting onto the quotient therefore uses at least one **cyclic edge** at that site. In particular if the s-short span is complete, only original lows remain exceptional.

At bounded z the rank input of [§1](#1-statement) gives zero codimension at the indicated thresholds by integrality, increasing coefficients to allow the logarithmic change from R to s. For the quantitative assertion use [the forward-spacing rate](expander_forward_spacing.md#5-a-quantitative-consequence). More generally for \(z\le\sqrt n\) the same fixed inputs give
\[
             |E_R|\ll 1+z+n\exp(-c_2\ln^{4/3}(2R)).             \tag{3}
\]
To check this, take the minimum connected representative of the quotient with rank \(j=\tau_s\). In the rank step of [the single rate](restart_rate.md#5-a-quarter-step-and-the-local-form) one has at the last iteration, with \(l=\lfloor c_3(\ln s)^{1/3}\rfloor\) as power parameter, \(D=\lfloor s^{1-1/(100l)}\rfloor\),
\[
          j\ll l\ln(2s)z/s+n s^{-l},\qquad
             M_{\rm cyc}\ll jD+F(D).
\]
In that calculation \(F(D)\ll1+z+n\exp(-c_4\ln^{4/3}(2s))\) by (7) at \(q=l-1/4\) with the reduced threshold of forward spacing, since \(\ln D\sim\ln s\) and the coefficient loss is \(\exp(O(l\ln l))\). Also \(l\ln(2s)D/s=O(1)\). This proves (3), allowing bounded R by increasing the coefficient. The local rank estimate and the path estimate have separate inputs. With just the fixed-Q local route the same reasoning at a fixed sufficiently large rank power gives \(O_Q(1+z+nR^{-Q})\) for every fixed Q by [the free-scale support estimate](expander_intrinsic_opening.md#1-the-edge-count-in-a-damaged-block).

For disjoint R-neighborhoods the exceptional costs therefore sum **once**. In a single graph there is no need for the neighborhoods to form a partition or for their center sets to have connected union.

## 5. Simultaneous allocation inside each neighborhood

In X as above fix one robust Y. There is an assignment at radius R giving at least \(c_5 R^p\) distinct sites to each of all but
\[
                    O_{\epsilon,C}\big(R^{1/(1-\epsilon)}
                             +|E_R\cap B_R(Y)|\big)
\]
terminals, for sufficiently large R. All assigned sets are disjoint and each lies in its **own** terminal's ball. Indeed choose an inclusion-maximal bad sublist J with \(|B_R(J)|<c_5 R^p |J|\), using the empty set if none exists. By (1) applied to J the displayed expression bounds its size, taking \(c_5\) small. For every sublist of the remaining terminals the number of sites of its union outside \(B_R(J)\) is at least \(c_5 R^p\) times its size, by adjoining J. Use Hall's theorem with \(\lfloor c_5 R^p\rfloor\) copies per terminal, decreasing the constant for rounding.

## 6. The actual exposed blocks

Apply this in a 2-connected minimum or in one true minimum lobe X. Let K be any induced block of order v, with B a set containing every vertex of K missing an X incidence. Take Y robust in K. It is robust in X as well, by restricting a deletion to K. Write
\[
        F=Y\setminus B_R^K(B),\qquad
        U=B_R^K(Y)\setminus B .
\]
Every X path of price at most R starting in F stays in \(K-B\), by its first possible exit. Thus \(B_R^X(F)\subseteq U\). Applying (1) to F or using its small size gives
\[
          |Y\setminus B_R^K(B)|\ll
           R^{1/(1-\epsilon)}+|U|/R^p+|U\cap E_R|.              \tag{4}
\]
For the [nested lower blocks](nested_lower.md#1-physical-statement-and-the-returned-alternative) choose the actual marks of each child as B. The sets U at incomparable children are physically disjoint. Thus in the sum of (4) across such blocks the last two terms cost
\[
                 O\big(n/R^p+1+n\exp(-c_2\ln^{4/3}(2R))\big)
\]
under (3), with all inherited marks retained. There is still a first term per block. At \(h=\lfloor\alpha(K)v/16\rfloor\) growing, a list Y is furnished by [the terminal selection](mass_terminals.md#2-lift-through-an-actual-block). The statement remains useful with the actual size of U rather than v on the right.
For a version even when a terminal itself loses incidences see [the cut profile with all marks retained](expander_terminal_scars.md). The conclusion is a lower **volume** test. At polynomial h and \(R=\lfloor h^{1-\epsilon}\rfloor\) it forces an exponent \(1+(1-\epsilon)p\) of h within that physical radius. It does not imply an outside vertex expansion inequality. Even replacing U by the whole block in the favorable branch \(h\asymp |F|\), and using a slightly smaller radius to make the first term negligible, recovers only the limiting scale \(v\gtrsim h^{1+p-o(1)}\) at bounded ambient losses. The [size gap](full_mass_lower.md#6-both-powers-strictly-on-opposite-sides-of-the-square-root) for extracting an induced region therefore remains \((1-a)/(a-\gamma)\), approaching \(1-\delta\) with the path-rate input. A specific remaining obstruction is concentration of terminal mass inside the R-neighborhood of the exposed sites, where several physical groups can spend the same ambient vertices. Neither Hall's conclusion nor the many disjoint paths to a layer implies a matching to different boundary vertices.

## 7. Controls

[The finite checks](physical_terminal_check.py) and [receipt](physical_terminal_check.txt) test the nested cuts, their restored stars and block membership, the simultaneous allocation and the bounded loss at the end of the product. They exercise actual small graphs without presupposing the asymptotic graph hypotheses.
