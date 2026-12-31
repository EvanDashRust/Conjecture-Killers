# A linear label payment in the logical-to-physical expansion transfer

31 December 2026 UTC. This strengthens [Vivian 601](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a8e66b4/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-601.md) using a matching at the restored labels and actual star volumes at all smaller cutoffs. The main inputs are her §2 separator proof and [the physical proportional deficit theorem](relative_expander_damage.md). The order comparison is with N, the one-defect minimum. All thresholds inherited from that theorem are unevaluated.

## 1. Result

Take any simple logical graph H of order n with vertex expansion \(\alpha\in(0,1]\) up to half its order. Use real anchors and full private physical slots as in Pass 601. In particular each nonbare slot is connected, every component of its open part attaches to both poles, and every open vertex has degree at least three in the slot. The expansion is simple, dyadic-free and has order at most N. A set E contains all low anchors. The logical graph has no extra marker. For an edge e write \(v_e\) for its **open order**, zero on a bare edge.

For integer \(j\ge0\) let
\[
          F_j=E\cup\{x:x\text{ is incident to some }e
                                        \text{ with }v_e>j\},
                      \qquad f_j=|F_j|.
\]
Write \(\gamma=1/1000\). For sufficiently large n and every integer \(B\ge0\) satisfying
\[
                    384(1+B)\le\alpha(n/2)^\gamma,                \tag{1}
\]
we have with \(c=10^{-9}\)
\[
 \boxed{\displaystyle
      (1+B) f_B\ \ge\ c\alpha\left(n+\sum_{j=0}^{B-1} f_j\right).}  \tag{2}
\]
In particular
\[
 f_B\ge c\alpha n (1+B)^{-1+c\alpha/2},\qquad
 n+2\sum_e\min(v_e,B)+B|E|\ \ge\ n(1+B)^{c\alpha/2}.             \tag{3}
\]
The first bound is on different logical sites. Large degree cannot replace them. With fixed expansion and fixed B the count is linear. Even if the numbers of occupied price ranges and the physical maximum prices are unrestricted, the volume count applies. It leaves an escape by many actual expensive sites or marked sites.

If every slot of terminal maximum at most P has open order at most B, the same lower bound on \(f_B\) holds for the number of marked or price-above-P incident sites, whenever (1) holds. The conversion must use a true order bound for the slot family.

## 2. Removing the boundary cost from the expansion rate

The following two elementary facts are independent of the physical model.

**Pruning.** Remove an arbitrary set F of \(f<\alpha n/100\) vertices of H. Repeatedly remove a nonempty set of at most half the current order with fewer than \(\alpha/4\) times its size in external neighbors remaining at that step. Let U be the additionally removed sites. The final induced J has expansion at least \(\alpha/4\),
\[
                  |U|\le4f/(3\alpha),\qquad
                         |N_H(U)\cap J|\le f/3.                 \tag{4}
\]
Indeed, after any stage the exterior of U in H has size at most \(w=f+\alpha |U|/4\). Until U exceeds \(n/2\) the estimate on its size follows by expansion. At a first crossing the new U would have size at most \(n/2+2f/(3\alpha)<0.51n\), since the last removed set has at most half the then remaining order. Thus \(w<0.14\alpha n\). The complement of U and its boundary has size greater than \(0.35n\) but below half, with outside neighbors only in that boundary. This contradicts expansion. Finally sum the successive new boundary costs excluding F to get the other inequality of (4).

**Restoration.** Take any inclusion-maximal matching between F and J in H. Write Y for its matched F sites and W for its matched J sites. Put back Y with every actual edge from Y to J and no other edges. Call the resulting graph M. Each site of Y has a distinct representative in J, so M has expansion at least \(\alpha/12\), independently of \(|Y|\).

Indeed take a set S of at most half the sites of M with w exterior neighbors. Let \(m_0=|J|,\ r=|S\cap J|\). If \(r\le m_0/2\) then \(w\ge\alpha r/4\), and every matched site in S from Y whose representative is outside S uses a different boundary site. Thus \(|S|\le 2r+w\). If \(r>m_0/2\), expansion on the sites of J outside both S and its boundary gives
\[
                         w\ge\frac{\alpha}{4+\alpha}(m_0-r).
\]
The complement of S has at most \(2(m_0-r)+w\) sites, by applying the same matching count on that side. Each Y site outside S whose representative is in S is itself one of the w sites. The complement is at least as large as S. These two estimates prove the claimed rate.

Crucially every J site adjacent to the omitted \(F-Y\) belongs to W. Thus one can pay at most f lost stars on this account, regardless of how many incident edges a removed label had. Maximality of the matching suffices.

## 3. Keeping the volume at lower cutoffs

If \(f=f_B\ge\alpha n/100\) then (2) holds from \(f_j\le n\). Otherwise apply §2 with \(F=F_B\), and let X be the real physical expansion of M, including every whole slot of M. No slot of M has open order above B because it has at least one end in J. Write \(m=|X|\), so \(m\ge |J|\ge n/2\).

All induced logical subsets A in M have at most \(3|A|\) internal edges. In fact any logical subgraph on fewer than n anchors has full expansion strictly below N, since it omits an actual anchor. A logical minimum degree of three would give a physical minimum degree of three in that subgraph by the private incidences and full interiors, contrary to comparison. Applying this to every subgraph gives 2-degeneracy on fewer than n sites. At n sites omit one site, then put it back at cost at most \(n-1\) edges. This avoids any logarithmic count of possible power prices.

Apply the physical separator argument of [Pass 601 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a8e66b4/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-601.md#2-expansion-through-private-physical-slots). Its parameter \(D=1+B+\Lambda\) can use \(\Lambda=3B\). Thus X has physical vertex expansion at least
\[
                     \xi=\frac{\alpha}{384(1+B)}
                       \ \ge\ (n/2)^{-\gamma}\ge m^{-\gamma}.
\]
The count of low sites in X is at most \(3f\). All open stars are full, Y costs at most f and the only J sites with lost stars are in
\(W\cup(N_H(U)\cap J)\), costing at most \(f+f/3\). Any originally low anchor was put in F. By the [relative deficit result](relative_expander_damage.md) applied to this actual graph at order at most N,
\[
                          3f>10^{-5}\xi m.                       \tag{5}
\]

We can count much more than the retained anchors. The set
\[
                      L=F\cup U\cup W\cup(N_H(U)\cap J)
\]
has size at most \(4f/\alpha\). Each site outside L retains every incident slot, at open order at most B. The number of indices \(0\le j<B\) with this site in \(F_j\) is its **largest incident open order**. Pay this using the corresponding retained physical open vertices. A slot can be charged at most twice. Hence
\[
                  n+\sum_{j<B} f_j\le 2m+4Bf/\alpha.
\]
Substitute (5) to obtain (2), since \(2304\cdot10^5+4<10^9\).

For \(S_B=n+\sum_{j<B} f_j\), the result applies at all smaller cutoffs and gives
\[
        S_B\ge n\prod_{k=1}^B(1+c\alpha/k)
             \ge n(1+B)^{c\alpha/2}.
\]
Use \(\log(1+x)\ge x/2\) for \(0\le x\le1\). Each mark contributes B to the sum and all other sites can be charged to their largest incident truncated slot, again at most twice per slot. This proves (3). In particular if \(\alpha\) is constant, B tends to infinity within (1) and \(B|E|=O(n)\), a linear amount of total physical volume no longer suffices.

## 4. Scope and checks

This is a physical volume restriction in the one-defect comparison. It does not bound the size or locate the poles of a single omitted slot. The logical expansion hypothesis still needs to be checked in any application. For clarity, if the measured expansion of J capped at one is q, the same proof gives a restored rate of at least \(q/(2+3q)\). One cannot blindly substitute \(q/3\) for this when q is large. The test includes such a failure. The theorem uses \(q=\alpha/4\le1/4\) as a lower bound, so its stated \(\alpha/12\) is valid. The [controls](check_matched_expansion_labels.py) and [receipt](check_matched_expansion_labels.txt) test the matching, the restored rates, the boundary charge and the lower-volume accounting on finite instances. They do not prove the expander input or supply a usable final order threshold.
