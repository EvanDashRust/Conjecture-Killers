# Paying only the volume in a crossing strip

2 January 2027 UTC. The [one-sided cut profile](expander_terminal_scars.md#1-a-local-cut-profile) extends to two-sided strips of any integer 1-Lipschitz height. It needs neither ball volume behind the strip, connected banks, nor small maximum degree. Its application to a robust terminal list yields a lower bound in each annulus, even if all of those terminals are among the inherited marks.

## 1. A capacity estimate with two moving cuts

Use the hypotheses and symbols \(K,v,z,\delta,p\) of [the cut estimate](expander_terminal_scars.md#1-a-local-cut-profile). Let f be any integer-valued function on the genuine vertices of K changing by at most one along each edge. For integers \(a<b\) write
\[
     W=\{a\le f\le b\},\quad R=b-a,\quad m=|W|,\qquad
     s=\max(3,\lfloor R/(100\ln(2R))\rfloor).
\]
Let e count the sites of W below degree three in K or with disconnected incident classes at the cycle threshold s, as defined there. Let c be the maximum number of vertex-disjoint paths from \(f\le a\) to \(f\ge b\), allowing both endpoint sets in a minimum cut. Then
\[
      \boxed{\displaystyle
        c\ll {m\over R^p}+{m^{1-\delta} e^\delta\over R},
          \qquad
          {R^p c^p\over(c+e)^{p-1}}\ll m .}                    \tag{1}
\]
At c zero read the second expression as zero. Thus across any family of **disjoint W**, with possibly different functions and radii, the second charges sum to \(O(v)\). A bound on the multiplicity of some chosen long paths outside the strips is neither needed nor asserted.

Take c positive. All paths can be trimmed to stay in W by using a last visit at a before the first visit at b. The same holds for every subinterval of levels, and a cut in its closed strip separating the two exact end levels also cuts the corresponding half spaces in K. Write \(c(I)\) for the capacity of any subinterval I. It is nondecreasing under passing to a smaller interval.

Take a current \([u,w]\subseteq[a,b]\) with length \(l=w-u\ge100(s+1)\) and integer \(j=\lfloor l/3\rfloor\). Let \(D_1,D_2\) be minimum cuts within the strips of \([u,u+j]\) and \([w-j,w]\), and let t be the larger of the two capacities. Delete both cuts. Take all sites reachable in K from the surviving middle levels \(u+j\le f\le w-j\), restore both cuts, and induce F. Its order is at most m, since the reached set cannot leave \([u,w]\), and all middle levels are present. Its low count is at most \(e+2t\), because every noncut site retains its whole K star.

From each of \(c([u,w])\) disjoint crossing paths take a portion between \(u+j+s\) and \(w-j-s\) within those levels. It has length at least \(l/4\). Delete the exceptional sites from the portions, discard segments with fewer than two steps, and charge the remaining paths to their actual nonbridge blocks in F. Indeed at every internal site of a remaining path the requisite turn linkage by cycles through price s is present in F by the level margins. There are at most \(e+c([u,w])\) paths, and at most \(3e+c([u,w])\) discarded edges. Using the [uniform path bound](radial_uniform_all.md#1-statement-and-order-convention) in F as in the one-sided estimate gives
\[
                      c([u,w])l\ll m^{1-\delta}(t+e)^\delta .  \tag{2}
\]
Here \(t\ge1\) and \(t+e\le 2m\), so both the original order term and discarded edges are included.

Start at \([a,b]\) and always pass to the end third of greater capacity. If its first capacity t is at most e then (2) already gives the second term of (1). Otherwise all subsequent capacities are above e. For \(k=\lceil\log_{1/\delta}\ln(2R)\rceil\) iterations, at step i the current length is \(\lfloor R/3^i\rfloor\), and the initial s is still usable. Indeed
\[
             3^k\le3(\ln(2R))^{\ln(3)/\ln(4)}=o(\ln(2R)),
\]
so all lengths exceed \(100(s+1)\) eventually. Iterating (2) gives
\[
                {c\over m}\ll
                    \prod_{i<k}(C3^i/R)^{\delta^i}\ll R^{-p}
\]
by the same finite geometric product as in [the original argument](physical_terminal_growth.md#3-successive-inner-cuts). Bounded R uses \(c\le m\). Inverting either charge in the first inequality of (1) gives the second since \(p\delta=p-1\).

## 2. Interior payment on long routes of a volume witness

Take \(t=1/\min(1,\alpha(K)),\ k=v/t,\ h=\max(1,\lfloor k/16\rfloor)\), and let Y be the [volume-retaining terminals](expander_terminal_scars.md#2-applying-actual-volume-retention), using one arbitrary site for bounded k if needed. Let \(A\subseteq Y\) be any sublist and choose any f as in §1. If at least l members of A are on \(f\le a\) and at least \(t l\) genuine sites are on \(f>b\), then \(c\gtrsim l\). Indeed if a minimum cut D misses that bound it costs below \(l/3\) and below \(h/3\). The retained component meets the low side at a surviving terminal yet cannot reach the far side, whereas its volume loss is at most \((1+t)|D|\). For \(k<16\), when a nonempty far side exists it suffices to use \(c\ge1\). More generally the lower bound is
\[
                c\gtrsim \min\big(|Y\cap\{f\le a\}|,
                                          |\{f>b\}|/t\big).
\]
Consequently if \(l_i\) do not exceed these minima on disjoint strips with their respective functions,
\[
                \sum_i {R_i^p l_i^p\over(l_i+e_i)^{p-1}}
                                         \ll v .                \tag{3}
\]
The coefficient in (3) is uniform. It directly uses the local counts without a multiplicity loss when a boundary site meets many disjoint components. All quantities are measured in K.

In particular with f distance to Y, for **every** annulus \([a,a+R]\) missing at least a fixed fraction of v beyond it,
\[
           |\{a\le d_K(Y,x)\le a+R\}|
                       \gtrsim k R^p\quad\text{if }e=O(k).      \tag{4}
\]
This is an order estimate on the actual annulus alone. At every retained [nested child](nested_lower.md#1-physical-statement-and-the-returned-alternative), the criterion \(e=O(k)\) holds simultaneously at all \(R\ge t^\rho\) with fixed \(\rho>0\), or at the quantitative cutoff of [the scar calculation](expander_terminal_scars.md#4-application-in-every-large-selected-block-including-all-its-damaged-sites). This includes the full \(O(k)\) old damage and does not require any positive distance of Y from it.

## 3. An endpoint moment with exceptional heights exposed

Use K with \(z\ll k,\ z\le\sqrt v\) as in the lower application. Let \(r_0\) be any sufficiently large integer at which the [local turn bound](physical_terminal_growth.md#4-paying-the-exceptional-set-once) gives \(|E_{r_0}|\ll k\), and assume \(r_0\le C t^{1/p}\). For example take \(r_0=\lceil t^\rho\rceil\) with \(0<\rho<1/p\) at large t. The exceptional sets are nonincreasing with R, by monotonicity of the generator threshold. Write \(E=E_{r_0}\). For any integer 1-Lipschitz height f, let u be an integer median in K. Then
\[
 \boxed{\displaystyle
     \sum_{x\in K}\big|f(x)-u\big|^p
        \ll v t + t\sum_{y\in E}\big|f(y)-u\big|^p .}           \tag{5}
\]
The rightmost sum is needed only where the tail occupies fewer than a fixed multiple of t sites per exceptional vertex. Equivalently one can use the sharper strip calculation below with the actual local \(e_i\) rather than E. When \(|E|=O(1)\) the second term is unnecessary. With \(z=O(1)\) the latter condition holds at \(r_0\asymp t^{1/p}\) whenever \(t\gtrsim v^\rho\) at fixed \(\rho>0\), by taking the rank exponent sufficiently large. The same bounds hold for a **nonnegative** height f with \(u=0\) if f is zero on a volume-retaining Y from §2.

To prove this use positive strips \([u+R_i,u+2R_i]\) at \(R_i=2^i r_0,\ i\ge0\), and separately those for \(-f\) about \(-u\), omitting the latter for the nonnegative version. Denote the positive tail size by \(V_i=|\{f>u+2R_i\}|\). Every cut across the strip has order at least \(c_0 V_i/t\). For a median, all \(v/2\) or more sites at heights at most u lie strictly below the cut and the high tail lies strictly above. Apply expansion to the smaller of the separated unions of components. In the terminal version apply §2 and \(h\gtrsim k\).

If \(c_i>0\) and \(e_i\le c_i\), (1) gives \(R_i^p V_i\ll t m_i\) with actual strip size \(m_i\). At \(e_i>c_i\), use \(R_i^p V_i\ll t e_i R_i^p\). For \(c_i=0\) the tail is empty. Sum and use that each site occurs in at most two strips per side, and exceptional sites in a strip have \(|f-u|\ge R_i\). The omitted inner band contributes at most \(v(2r_0)^p\). This proves (5) by dyadic summation. For bounded e every positive capacity absorbs its whole strip's exceptional term. More generally the proof gives a rightmost charge summing only over indices with \(c_i<e_i\).

For example, after adjoining E to Y one has the genuine estimate
\[
               \sum_{x\in K}d_K(x,Y\cup E)^p\ll v t .
\]
At bounded e the original Y suffices. For any height f, apply (5) to the distances of \((f-u)_+\) from the set of values attained by \((f-u)_+\) on E together with zero, and to the reflected version. Both functions have median zero and vanish on E. This gives \(\sum_x d_{\mathbb Z}(f(x),\{u\}\cup f(E))^p\ll vt\).

[Finite controls](expander_terminal_slab_checks.py) test 24 two-sided cuts with 1,151 restored stars, and 13,482 exact product comparisons. [Receipt](expander_terminal_slab_checks.txt). The fixtures test the finite geometry and arithmetic only.
