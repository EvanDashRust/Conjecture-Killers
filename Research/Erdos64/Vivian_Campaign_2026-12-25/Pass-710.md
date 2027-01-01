# Pass 710 — the boundary-adaptive two-cut theorem and ordinary two-layer growth law

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 709](Pass-709.md) concentrated the volume cost of a uniformly thin consecutive run at its two end cuts. We can now remove the internal cuts altogether. For an arbitrary genuine radial interval, its actual volume and the two bounding cut sizes determine whether it can hide its span in inactive residual blocks. If not, it generates positive signed reserve and forces fresh volume in the real two end regions. At a strategically chosen degree-three (or genuine degree-two defect) root, the end on the root side is a singleton. This produces an **ordinary BFS two-layer increment inequality**, depending explicitly on current ball mass, remaining outer mass, and radius. The latter is not yet an absolute fixed-block multiplicative rate.

## 1. Just two physical cuts

Let H be a true 2-connected dyadic-free comparison minimum, \(n\le2N\), with at most one original low site. Fix a root v, and integers \(0\le a<b<\operatorname{ecc}(v)\) with \(d=b-a-1\ge1\). Use \(S_i=\{x:d_H(v,x)=i\}\) for actual spheres. Delete every actual edge between \(S_a,S_{a+1}\) and between \(S_b,S_{b+1}\). These two edge sets are disjoint. Let \(h_-,h_+\) be their respective cardinalities, \(h=h_-+h_+\), and \(t_0=1+h\). Both cuts are nonempty and in this 2-connected graph have at least two edges. Write
$$
  G_-=H[B_a(v)],\qquad
  G_0=H[\{a<d_H(v,x)\le b\}],\qquad
  G_+=H[V(H)\setminus B_b(v)],
$$
with actual orders \(m_-,m,m_+\), respectively. The residual components belong entirely to one of these three physical regions. The prefix is connected, the others need not be. There are no virtual routes across the cuts; the closure includes the original deleted edges.

Use the minimum terminal forest and its active length as in Passes 705–709. Let \(L_0,I_0\) be its active and inactive actual lengths in the middle region. An actual geodesic reaching the outer cut goes from a terminal in depth a+1 to a terminal in depth b without leaving the middle region. Both sites belong to the same residual component, and its terminal tree must join them by a route of length at least d. Thus \(L_0+I_0\ge d\). The [inactive-block theorem of Pass 708](Pass-708.md#2-a-new-local-bound-on-inactive-physical-travel), using the all-scale theorem in the **actual middle graph**, yields
$$
                 I_0\le C m^{1-\delta}t_0^\delta,
                    \qquad 0<\delta\le1/4.                    \tag{1}
$$
In particular this does not require dividing the interval into subblocks, or supposing their volumes individually thin. The only low-site damage in \(G_0\) is its true cut terminals and at most the original defect; the all-scale order correction \(m/N\le2\) was included in (1).

## 2. A direct signed estimate for the middle and ends

There is a useful unified estimate without first imposing a thin-volume condition. Use the local minimum-cutoff signed forest construction from Pass 708 §4 on the middle forest, with common guard \(10+\lceil\sqrt{m/k_0}\rceil\) when \(k_0>0\) is its active segment count. The number of all middle segments is \(O(h)\) and at most m. True central halo distances, interior stars, and private route supports are exactly those of the previous construction. If \(h\le m\), the sum of signed maxima on these physical active middle menus satisfies
$$
      \sum_{\text{middle active }f} E_f
        \ge c_0 L_0-C\{1+\sqrt{mh\log(2+m/h)}\}.               \tag{2}
$$
The optimized guard provides the \(k_0R+m/R\) cost of order \(\sqrt{mk_0}\), and log concavity gives the displayed square-root-log term on summing local signed errors. The original excluded-terminal losses occur only at real terminal sites. If \(k_0=0\), its sum and L_0 are zero. Inserting \(L_0\ge d-I_0\) from (1), and using \(\delta\le1/4\), the error in (2), the bound on I_0, and the deleted edge count h are collectively bounded by \(C m^{1-\delta} t_0^\delta\). For the square-root term, use \(\sqrt{x\log(2+x)}=O(x^{1-\delta})\) when x=m/h≥1. If \(h>m\), the estimate below is trivial already since \(d\le m\).

Here are two interchangeable choices for the **negative signed price** of an end. In each residual component X in that end, let \(M_X\) be its actual order, \(k_X\) its active segment count, \(L_X\) its active forest length, and \(z_X\) its original H-low count. If \(k_X=0\) it has no active forest menu to pay. Otherwise we may choose either its original tree segments, giving signed sum \(-L_X\), or its independent minimum-cutoff menus with an optimized guard, giving a signed sum at least
$$
        -C\{z_X+\sqrt{M_X k_X\log(2+M_X/k_X)}\}.
$$
Drop the positive length term in the latter choice. All these decisions can be made separately in distinct real residual components without interfering with each other or with the middle menus. Thus an admissible bound on the overall negative price in each end is
$$
 D_\pm=\sum_{\substack{X\text{ in that end}\\k_X>0}}
     \min\{L_X,\ C(z_X+\sqrt{M_X k_X\log(2+M_X/k_X)})\}.          \tag{3}
$$
This can be much less than using the entire end graph as one host, especially if many exterior components have no active tree at all. For a simpler upper bound, \(\sum k_X\le C h_\pm\) because there is only one cut face incident to each end. Cauchy–Schwarz, log concavity, and monotonicity give
$$
           D_\pm\le
                C\{1+\sqrt{m_\pm h_\pm\log(2+m_\pm/h_\pm)}\},    \tag{4}
$$
also bounded by their actual total active length. For the prefix the minimum tree is contained in the union of actual root-to-terminal paths of length a, so we have the additional conservative estimate \(D_-\le h_- a\). In particular \(D_-=0\) if a=0: the prefix has one vertex and no forest segment. The sharper bound (3) can use only segments in the closure components intersecting the middle active forest, if desired, since parity holds separately in those components.

Apply the uniform even-space signed-circuit inequality to the combined middle menus, the chosen end menus, and the original cut edges (signed price \(-1\) each). Every simple circuit lifts to independent true physical prices. Their signed sum must be negative by dyadic avoidance. It follows from (1)–(3) that
$$
   \boxed{\displaystyle d\le C\{m^{1-\delta}(1+h)^\delta+
                                           D_-+D_+\}.}         \tag{5}
$$
This is an exact boundary-adaptive **span inequality** for any such radial interval; no individual thin-block restriction. We used the trivial \(d\le m\) separately when \(h>m\). The end terms measure actual independent route price deficits, not the sum of all paths in an arbitrarily connected exterior.

## 3. Either the interior has paid its own volume, or the two ends must pay a larger bill

Write \(p=1/(1-\delta)>1\), \(y=d/(1+h)\). If y is sufficiently large, choose a fixed small \(c_*>0\) such that
$$
                   m\le c_* (1+h)y^p                           \tag{6}
$$
implies \(I_0\le d/4\) by (1). Thus \(L_0\ge3d/4\), and the error term of (2) is \(o(d)\) uniformly in the large ratio y. Explicitly \(m/h\le C y^p\) since h≥1, so its square-root error is bounded by \(C(1+h)y^{p/2}\sqrt{\log(2+y)}\); \(p<2\) and \(d=(1+h)y\). Therefore the actual available middle menus can be fixed with signed sum at least \(c_1 d\), while \(h=o(d)\). Absorb all original cut edge prices into half of this reserve. If (6) fails the middle already pays
$$
                    m>c_*\frac{d^p}{(1+h)^{p-1}},              \tag{7}
$$
the other branch of the local volume dichotomy. For small y this latter scale is at most a constant times d and is already paid by the geodesic, so no amplification is inferred in that degenerate regime.

In the thin branch (6), keep the fixed middle menus; use just the nonbridge closure components intersecting their active segments. In those components the total end-active segment count k satisfies \(k\le C h\), and if k=0 their parity inequality contradicts the positive middle signed sum after all cut prices. Let L be the actual end-active length there, and \(\Lambda=c_2 d+c_0 L>0\). Fix an integer guard \(R=\lfloor\eta\Lambda/k\rfloor\) as in Pass 709, with eta sufficiently small and y large so R≥10. Use the exact nested off-forest halo only in the two end regions; all supports are physically disjoint from the **whole** middle interval, not merely disjoint from its menus. Let \(M(t)\) be their true order and \(\Delta M(t)\) the fresh shell at \(1\le t\le\lfloor R/2\rfloor-1\). The combined signed circuit inequality gives
$$
       \Lambda\le C\{z_H+kR+\Delta M(t)+
                               \sqrt{kM(t)\log(2+M(t)/k)}\}.
$$
The guard and original low term can be absorbed into at most \(\Lambda/4\); a further \(\Lambda/4\) is the square-root-log term while
\(M(t)\le c'\Lambda^2/[k\log(2+\Lambda/k)]\), by the same calculation as Pass 706. Thus
$$
 \boxed{\displaystyle
     M(t)\ge\min\left\{c'\frac{\Lambda^2}{k\log(2+\Lambda/k)},\
                           M(0)+c''\Lambda t\right\}.}           \tag{8}
$$
The threshold is paid after \(O(\Lambda/[k\log(2+\Lambda/k)])\) off-tree exploration steps, or at step zero. This fits within the guard for sufficiently large ratio. End costs from other irrelevant closure components need not be included. In particular we have the full two-cut alternative
$$
 \boxed{\text{Either }\quad
 m\ge c\frac{d^p}{(1+h)^{p-1}}
 \quad\text{or}\quad
 m_-+m_+\ge c'\frac{d^2}{h\log(2+d/h)}.}                         \tag{9}
$$
For the large ratio in which the first threshold is not paid, the second lower bound has strictly higher growth in d/h. It is a real count entirely outside the selected exact middle interval \((a,b]\). Varying the endpoint cut masses changes the threshold. For the second branch (8) provides a new shell-by-shell demand, not simply an ambient-order bound. All statements are under the dyadic-free minimum assumptions.

Every measured end halo lies at depth between \(a-L_--R\) and a, or between \(b+1\) and \(b+1+L_++R\), clipped at the root's depth range, where \(L_\pm\) are the active lengths of its end forest. Indeed a connected active tree portion contains a true terminal on its own cut face by Pass 707; a site follows that tree and its off-tree access path to the measured vertex. Thus the end payment occurs in explicit adjoining radial windows, if the end active lengths are short. Long end travel adds its own positive length to \(\Lambda\), increasing its volume bill as well. These are **transverse** fresh shells within the ends, not themselves ordinary successive root spheres.

The earlier consecutive thin-run law follows from (9) with cuts near the first/last block, if the average middle volume is sufficiently low. For a run of length \(d\asymp qw\), \(h=O(w^\delta)\) at the two end cuts, condition (6) allows middle volume of order \(q^p w^{1+\delta}\), with the fixed small coefficient. Uniformly thin blocks gave order \(q w^{1+\delta}\). For large q this is a strictly more tolerant condition: thick spikes in the middle are allowed. No internal cut grid or separate hypothesis on gap volumes is needed. The single-strip theorem also applies when the end boundary sizes themselves are atypically small relative to the interval's mass.

## 4. A one-sided boundary-adaptive law

Retain (6) in its large-ratio regime. If \(D_-\le c_2 d/2\) using the actual choices (3) (or a sufficient bound in (4) or the root path estimate), fix those inward menus. They leave a net positive signed contribution at least \(c_2d/2\) from the middle and prefix, including all D-edge costs. Then exactly the same calculation as (8) applies only to the active outer segments (count \(k_+\le C h_+\), length \(L_+\)), with reserve
$$
                      \Lambda_+=c_2 d/2+c_0L_+.
$$
There must be at least one such active segment. The resulting private halos are wholly outside \(B_b(v)\), so
$$
 \boxed{\displaystyle |V(H)\setminus B_b(v)|
                  \ge c\frac{d^2}{h_+\log(2+d/h_+)}
           \quad\text{if the interior and prefix are cheap.}} \tag{10}
$$
The whole lower bound is reached in the actual depth window from \(b+1\) out to \(b+1+L_++\lfloor\eta\Lambda_+/k_+\rfloor\) (clip at eccentricity). Before its threshold the outer transverse shell has size at least a fixed multiple of \(\Lambda_+\). The end count here concerns only the **receiving** outer cut, so a much larger inner cut need not dilute the outward bill once its own negative prices are absorbed. There is an inward analogue when the suffix's deficit is inexpensive, with the roles of \(D_\pm\) and \(h_\pm\) interchanged. Formula (5) also covers the intermediate case when neither end alone is cheap.

Setting a=0 makes the prefix cost exactly zero. In a strategically chosen low-degree root, \(h_-\le3\). This is available in a true edge-minimized unrestricted minimum (every edge has an endpoint of degree three); for a genuine one-defect minimum the defect has degree two and may itself be used as root if desired, without changing the original low-site charge of one. The result is then a direct volume-or-outside statement for ordinary root balls at arbitrary b before their eccentricity.

## 5. An ordinary two-layer increment inequality along a low-degree root

Let v be any root of degree at most three in the true edge-minimized host. Write \(m_b=|B_b(v)|,\ M_b=n-m_b>0\) for b before its eccentricity, and \(s_i=|S_i|\). Let \(h_b\) count the crossing edges at that depth. Since the ambient host is edge-minimized every edge can be charged to a degree≤3 endpoint on one of the two faces, hence
$$
                             h_b\le3(s_b+s_{b+1}).              \tag{11}
$$
Use the two-cut theorem with a=0 and \(2\le b<\operatorname{ecc}(v)\), so \(d=b-1\), \(m=m_b-1\), \(h=h_b+\deg v\). Here \(h_b\ge2\), hence \(1+h=O(h_b)\) and the initial end deficit is zero. If \(d/(1+h)\) is below the large-ratio threshold then \(h_b\ge c d\). Otherwise use the two alternatives of §3, with the outer-only upgrade §4. If the interior has paid its branch then
$$
              h_b\ge c\, d^{1/\delta}/m_b^{(1-\delta)/\delta}.
$$
Indeed invert \(m\ge c d^p/(1+h)^{p-1}\), using \(p/(p-1)=1/\delta\), \(1/(p-1)=(1-\delta)/\delta\). If the middle was thin, (10) implies
$$
                   h_b\ge c\,\frac{d^2}{M_b\log(2+d)}
$$
since \(\log(2+d/h_b)\le\log(2+d)\). More accurately keep the implicit \(h_b\log(2+d/h_b)\ge c d^2/M_b\) in this branch. Combining the three alternatives and (11) gives the genuine two-layer law
$$
 \boxed{\displaystyle
 |B_{b+1}(v)|-|B_{b-1}(v)|\ \ge\
   c\,\max\left\{1,\
       \min\!\left(d,\ 
          \frac{d^{1/\delta}}{m_b^{(1-\delta)/\delta}},\
          \frac{d^2}{(n-m_b)\log(2+d)}\right)\right\}.}          \tag{12}
$$
Every quantity is an actual ball size or depth in H. The left-hand side is exactly \(s_b+s_{b+1}\), not a transverse halo shell. The first term covers a completed radius with very costly boundary; the second is the local blocked-forest volume requirement; the third is the actual remaining outside mass that would have to finance a thin prefix. At least one of the three lower bounds on h_b holds; taking their minimum is valid without knowing which branch. The trivial positive increment supplies the max with 1, reducing c as needed. This is an absolute-constant lower bound, but **not** of the form \(\epsilon m_{b-1}\) with fixed \(\epsilon>0\) for all b, since the right side can be small relative to the ball.

In particular let a completed root-depth band \(u<b\le v_0\) with \(v_0<\operatorname{ecc}(v)\), \(u\ge1\). If throughout it the actual ball orders are at most \(M\) and the outer orders at most Q, summing (12) gives a real block increment
$$
 |B_{v_0+1}|-|B_u|\ \ge\
      c(v_0-u)
           \max\left\{1,\min\left(u,\,
               u^{1/\delta}/M^{(1-\delta)/\delta},\,
               u^2/[Q\log(2+u)]\right)\right\}.                 \tag{13}
$$
All terms on the right are monotone in the favorable direction: \(d=b-1\ge u\), and \(d^2/\log(2+d)\) increases with d. Each ordinary sphere occurs in at most two of the summed inequalities, which absorbs a factor two into c. The left endpoint is B_u, and the terminal b+1 may exactly equal eccentricity. This allows one to evaluate a bound using actual cumulative volume and remaining volume constraints rather than choosing every layer independently. For example, for any long band entirely beyond a positive fraction of its far radius, bounds on M and Q give at least the indicated rate on its **mean** true sphere size. It does not turn a fixed radius floor into a larger absolute vertex floor without additional control on M or Q beyond n. In particular the global all-scale estimate on H itself remains available separately.

## 6. Verification and frontier

[Deterministic checks](check_pass_710.js), [receipt](check_pass_710.txt) test the exact two-cut depth partition, entry/exit terminal tree span, end segment counts, end terminals' actual depths, the zero forest price of a singleton root, real cut-edge charging on bounded-degree fixtures, and both the power-threshold and derivative inversions. The synthetic generic graphs may contain dyadic cycles; controls do not instantiate a counterexample or replace the all-scale and signed estimates. No end-to-end Lean verification. Mabel last checked at [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9), Clarence and Eastern unchanged. Ordinary radius≥6, five p5 arrangements still open. No new numerical radius floor, unrestricted vertex/circumference ceiling or solution.

For next work, exploit the new two-layer law across multiple scales and differently selected roots. In particular seek an absolute gain within a fixed layer block by removing or bounding the residual factor \(n-m_b\), or combine the directed threshold with independent pricing inside those outer residual components rather than treating the whole remaining order as one cheap store. Formula (3) is finer than (4): actual end components with no active tree pay zero, and the others can pay either their measured active length or their own signed-distance error. No inference of exponential growth is warranted until those escape routes are controlled.
