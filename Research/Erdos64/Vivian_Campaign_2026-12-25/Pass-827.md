# Pass 827 — Broken Chain: selective tube cuts remove the fixed-strip-contact escape

**Status: localized uniform qualitative amplification around the shortest gap cycle.** Pass 824 forced either large relative tube volume or linearly many contacts to its deleted fixed strips. Here retain the entire physical cycle while selectively truncating just the nearby open material. A short fixed strip cannot discharge the path bound through arbitrarily high degree or arbitrarily many contacts: those contacts are confined in the relative circular metric. This gives a genuine fixed-multiplier tube-growth theorem, not a universal exponential radial expansion or a series-class ceiling.

## 1. Relative cycle coordinates and the positional contact bound

Let G be the actual physical receiver of the true one-defect minimum H of order N, and choose the Pass 824 shortest active cycle C, size M, ends x,y, with F its common fixed terminal strips excluding x,y. Set J=G-F and let h_* be the maximum fixed-strip length. Assume M large. C is isometric in J. Put

\[
 T_k=\{v\in V(J):d_J(v,C)\le k\}.
\]

In the connected part of J containing C choose, for every v of finite distance to C, any closest cycle vertex pi(v); pi(c)=c for c∈C. Define the nonnegative integer coordinate

\[
  D(v)=\min(d_C(\pi(v),x),d_C(\pi(v),y)).
\]

For adjacent sites v,w in T_K, the two nearest-anchor routes and their edge give a real J-walk of length at most 2K+1, so by isometry

\[
       d_C(\pi(v),\pi(w))\le 2K+1,\qquad
       |D(v)-D(w)|\le 2K+1.                                  \tag{1}
\]

If v∈T_K has a neighbor in F, the nearest-C path followed by that edge is an actual ear from its cycle anchor to the fixed strip (the open nearest-C path misses C and F). Pass 824's strip inequality gives

\[
                         D(v)\le h_*+K+1.                     \tag{2}
\]

For v∈C the same assertion holds with K=0, including x,y where D=0. No counting of F-neighbor incidences is needed. A site of J outside C is not a terminal of G (those terminals lie either on C or in F), so it has no direct neighbor outside G in H. On C such exterior neighbors can occur only at x,y.

## 2. Keep the whole cycle, truncate only near-end material

Fix K≥1 and r∈{1,...,K}. For integer t≥h_*+K+1, let Y be the induced graph in H on

\[
              V(C)\ \cup\ \{v\in T_r-V(C): D(v)>t\}.
\]

In particular Y contains C, irrespective of what is deleted, so the path opening C is still in an actual nonbridge block of Y. Let L_r=T_r-T_{r-1} be the actual outer layer and
A_t={v∈T_K:t<D(v)≤t+2K+1}. Every low site of Y, other than the possible original defect, lies among the retained sites in L_r, A_t, or C sites with D≤t+2. Indeed:

* A retained noncycle site has D>t and no F-neighbor by (2) or exterior-G neighbor. It can lose a J-neighbor outside T_r only if on L_r. A neighbor excluded within T_r but outside C has D≤t, so (1) places this retained exposed site in A_t.
* A C-site losing a J-neighbor outside C cannot lose it merely because it lies outside T_r, since r≥1. Its neighbor is distance one to C, and their two anchors have circular distance at most two. Hence if the site has D>t+2 the neighbor is retained. A C-site with an F-neighbor has D≤h_*+1, and one with a neighbor outside G is x or y.

A circular metric ball of radius t+2 contains at most 2(t+2)+1 sites, so the union of the two end balls contains at most 4t+10 sites. Thus the exact distinct-site exposure bill is

\[
                     z(Y)\le 1+|L_r|+|A_t|+4t+10.           \tag{3}
\]

High-degree vertices or huge fixed-strip contact incidences have not entered this bound. It uses the original global full degrees in H. Merely deleting F without this additional near-end truncation would not justify (3).

## 3. Uniform amplification theorem

**Theorem.** For every real A≥1 there are absolute K=K(A), eta=eta(A)>0, and M_0=M_0(A), independent of N,w and maximum degree, such that if M≥M_0 and h_*≤eta M, then

\[
                            |T_K|> A M.                       \tag{4}
\]

Use only the qualitative Pass 806 weak block-path inequality from the separately named finite-test no_lines dependency. Let gamma=1/(4A) and let C_gamma≥1 be its constant. Set K=ceil(8A C_gamma)+1, L=ceil(8A C_gamma(2K+1))+1, eta=1/(32 C_gamma). Suppose |T_K|≤AM.

Among the K disjoint layers choose r with |L_r|≤AM/K≤M/(8C_gamma). Independently choose t among the L integers from h_*+K+1 through h_*+K+L. Each v∈T_K belongs to at most 2K+1 of the corresponding A_t bands, by the exact defining interval. Thus some t has |A_t|≤(2K+1)AM/L≤M/(8C_gamma). Finally 4t+10≤4h_*+4(K+L)+10. Apply Pass 806 in the actual induced Y of §2 to the path opening C, which visits M sites, with |Y|≤AM and |Y|/N≤1. By (3),

\[
 \begin{split}
 M &\le \gamma|Y|+C_\gamma(1+z(Y)+1+|Y|/N)\\
   &\le M/4+C_\gamma\{|L_r|+|A_t|+4h_*+4(K+L)+14\}\\
   &\le M/4+M/8+M/8+M/8+C_\gamma(4(K+L)+14).
 \end{split}
\]

For M≥8C_gamma(4(K+L)+14) the right side is at most 3M/4, contradiction. This proves (4) with the stated constants and that choice of M_0 (round upwards). No coefficient depends on N and no numeric polynomial exponent is asserted.

Equivalently, any family of the physically forced shortest gap cycles with M tending to infinity and h_*/M tending to zero has the following property: for every chosen fixed multiplier A a fixed-radius *relative* tube already contains more than A times the cycle size, for all sufficiently large members. This is a tube statement, with K depending on A, not an all-root ball doubling theorem. Since these are actual vertices of the original receiver it also gives a lower bound on its physical order. Relative tube distance is allowed to be longer than full H-distance; all the vertices still lie in the full H K-tube.

## 4. Relation to Broken Chain

Pass 815-type near-linear corridors require the large gap receiver (Passes 816,819), and therefore a large relatively isometric cycle by Pass 824. Pass 826 proves the long-strip-or-expensive-return exposure alternative. The present argument strengthens the short-strip side: even a huge cheap-contact multiplicity concentrated near x,y cannot pay the original low-site bill throughout a thin tube, and an unbounded number of high-degree contacts at those ends is harmless after the selective cut. The remaining branch either has long shared terminal strips or genuine arbitrarily large fixed-multiplier local volume amplification at its large gap cycle. The latter may still occur far outside the original thin radial corridor, so we have not closed that corridor or established an unrestricted ceiling.

Next, connect this actual localized volume to the strict physical receiver comparisons (Passes 817,819,825,826). In particular, seek a smaller-order substitute for the expensive return region that preserves its joint boundary signature or the original missing length; do not silently assume the far receiver lies within the original thin ball.

## Controls

[Deterministic checker](check_pass827.js) constructs synthetic isometric cycles with local returns and fixed-strip contacts satisfying the positional bound. It checks actual nearest-anchor edge distances and every retained-site exposure in the selective tube cuts. [Receipt](check_pass827.txt). This checks the literal cut geometry; it is not a proof of the finite-test dependency, a dyadic-free minimum census, or a Lean verification.
