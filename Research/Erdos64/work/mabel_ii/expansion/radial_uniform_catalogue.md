# A bounded catalogue for every serial word of bounded mean order

1 January 2027 UTC. This removes the detour-divergence input in [the serial neighborhood argument](serial_neighborhood.md#4-the-whole-long-portion-of-a-thin-corridor-uses-a-fixed-catalogue) for fixed linear thinness. A bounded positive density of bounded constituents actually controls **every** constituent in that string. The proof treats exact equality of adjusted price ratios by keeping both short fringes of a menu. No smaller witness at any unstated comparison order is used.

## 1. Finite local word

Call a body a finite simple dyadic-free 2-connected graph with two designated bivalent ports and every other vertex of degree at least three. Use its actual integer menu T of simple terminal lengths **plus one**. Write
\[
                    a=\min T,\qquad b=\max T,\qquad v=|V(B)|.
\]
Thus \(d=a-1,\ p=b-1\) are its ordinary minimum and maximum lengths. Let g be the largest gap of T, taken as 1 for a singleton. The following is a theorem about lists of actual bodies, without any global order cutoff.

Take a nonempty word of k bodies and an integer \(0\le z\le k-1\). Require these conditions only.

1. Each observed T contains a pair of consecutive prices. The maximum p of each observed body obeys \(p\le C_0 v^{1-\delta}\) for fixed \(C_0>0,\delta>0\). In fact any fixed bound \(p\le f(v)=o(v)\) suffices.
2. \(z\le\min_i d_i\).
3. A trade is forbidden if it replaces a nonempty sublist by a nonempty list of bodies, the **sum of the new orders** is strictly below the removed sum, the new word has at least \(\max(2,z+1)\) entries, and the **total adjusted sumset of the new word** is a subset of the old total adjusted sumset. The inserted bodies need only meet the definition in the first paragraph. Importantly this condition requires testing only actual finite graphs of strictly smaller total cost. It does not forbid a trade when it would use restorations that the word cannot afford.

Every genuine private serial chain of [the descent proof, §1](radial_uniform_serial.md#1-whose-minimality-is-used) at either order minimum gives such a word, after freezing its possible outer leads. Here z counts its identifications. The price bound uses [the uniform all-scale theorem](radial_uniform_all.md#1-statement-and-order-convention) on each original individual block of order \(v<N\), with just two original low sites and one longest path. The unit test also uses its own strict order. The reallocation argument gives condition 2. For condition 3 keep exactly z identifications, in any positions, and ordinary unit edges at all other joins. There are enough remaining positions. The actual passing sumsets subtract the same \(1+z\), and the orders subtract the same z. All interior stars are full. The two outer contacts still receive two incidences and no direct edge between them is created since two blocks remain. New internal cycles are in individual bodies. Every crossing cycle uses a single through route and an exterior return. The sumset inclusion realizes its price in the old string with the identical outside portion. This would give a strictly smaller witness in the actual minimum class. An inserted body never needs its own one-defect comparison.

For each integer \(B\ge1\) let \(m_B\) be the number of original entries of order at most B. There is a fixed finite \(K_B\), depending only on B and the price bound in condition 1, such that for **each** entry i
\[
              \boxed{\quad v_i\le K_B
              \quad\text{or}\quad m_B\le K_B(a_i+g_i).\quad}     \tag{1}
\]
In particular every fixed A gives a fixed \(L_A\) such that
\[
             \boxed{\qquad \sum_i v_i\le Ak
                       \quad\Longrightarrow\quad \max_i v_i\le L_A .\qquad} \tag{2}
\]
No hypothesis caps the menu gaps or assumes that an observed ratio minimizes a global functional. The constants are unevaluated, and the proof of the finite dictionary below is not an algorithm for certifying emptiness of its classes.

## 2. A retained type protects exactly the short fringes

Fix a body P of order at most B occurring m times. We use the same P only to simplify notation. Agreement of its actual menu and order would suffice. Denote its adjusted menu by T, its parameters by \(a,b,v\), and its slope by \(\theta=b/a\). Write \(w=b-a\ge1\). Take
\[
                              C=w^2+1 .
\]
For \(m\ge w\), \(mT\) contains the integer interval \([ma+C,mb-C]\), allowing the interval to be empty. Indeed w unit choices supply an interval of width w, with endpoint losses at most \(w^2\), then the minimum and maximum choices of each other copy extend it without a gap.

For another entry i write \(T_i,a_i,b_i,v_i,g_i\) for its data. If
\[
                      m\ge C+w,\qquad m w\ge 2C+g_i,           \tag{3}
\]
then \(mT+T_i\) contains the entire interval
\[
                   [ma+a_i+C,\ mb+b_i-C].                     \tag{4}
\]
Translate the preceding interval by all true prices of i. The gap bound in (3) makes consecutive translates overlap. Also, for **any** \(m'\ge m\), every lower-end offset below C in \(m'T\) already occurs at the lower end of \(mT\). At most C copies can have used a positive integer increment there. The upper-end assertion with decrements holds in the same way. We use the offsets themselves, without postulating that they contain all small integers.

## 3. A finite dictionary for nonnegative surplus

For a body X put
\[
              h_X=a b_X-b a_X .
\]
First allow **all** bodies from the definition with \(h_X\ge0\). Assign each a finite signature consisting of

* \(a_X\bmod a\) and \(h_X\bmod (a C)\),
* the actual offsets \((T_X-a_X)\cap[0,C-1]\) and \((b_X-T_X)\cap[0,C-1]\).

At each nonempty signature take the coordinatewise minimal pairs \((a_X,h_X)\) and fix one representative Q per minimal pair. There are finitely many. In fact after sorting different first coordinates of minimal pairs increasingly the second coordinates must strictly decrease in nonnegative integers. Each observed pair dominates a minimal pair, by descending the coordinate sum. This dictionary is fixed solely by P and the class of finite physical two-ended graphs, with no N in its definition. Alternatively the same construction uses the union of the actual tokens in any specified collection of words, since every such token is a legal donor whenever the trade fits.

For an entry i of nonnegative surplus take the indicated Q with its signature and \(a_Q\le a_i,\ h_Q\le h_i\). Put
\[
              l=(a_i-a_Q)/a,\qquad
              \Delta=(h_i-h_Q)/a .
\]
Then l is a nonnegative integer, and \(\Delta\) is zero or is at least C. Replace i by one Q and l fresh copies of P. The adjusted minimum is unchanged and the adjusted maximum decreases by precisely \(\Delta\). Keep the m old copies of P for checking the sumset. We claim
\[
                        (m+l)T+T_Q\ \subseteq\ mT+T_i           \tag{5}
\]
whenever (3) holds.

The whole central range is covered by (4). Below it the new contribution from Q has lower-end offset less than C, hence occurs in \(T_i\) by equality of signatures. The offsets from the \(m+l\) copies of P use at most C of the old m copies. This gives the same total. Above (4) the only possible case is \(\Delta=0\). Now use the upper offsets of precisely those two signatures and the upper-end assertion of §2. This proves (5) even when both endpoints agree and either edge of the original sumset has genuine holes.

The inserted order is at most
\[
                    v_Q+(v/a)a_i .
\]
It is strictly below \(v_i\) when \(v_i\) is sufficiently large in terms of the finite dictionary and condition 1. Indeed \(a_i\le p_i+1=o(v_i)\) uniformly. The m original copies remain, \(z\le a-1\), and m can be required at least \(a+2\). Thus the trade is forbidden by condition 3. This excludes every sufficiently large nonnegative-surplus i with (3) and enough copies. The argument neither charges a large family of identical i's nor requires a known bound on all graphs of ratio close to \(\theta\).

## 4. Negative surplus

If a body of \(h_X<0\) exists, fix any one such Q for this P, of slope \(\theta'=b_Q/a_Q<\theta\). This is **one** finite graph chosen from the actual two-pole donor class. If none exists, there is no observed index in this case. Equivalently one may choose any one negative token from the union of the words under consideration. This is an existence argument about a finite object. Its use inside another word is always conditional on the strict order decrease below.

For a large index i take
\[
 h=\max\left(w,\
       \left\lceil\frac{(\theta'-1)a_i+(\theta'+1)C+\theta'a_Q}
                           {(\theta-\theta')a}\right\rceil\right),
             \qquad l=\left\lceil\frac{a_i+ha+C}{a_Q}\right\rceil.
\]
Remove i and h copies of P. Insert l copies of Q. Every new adjusted price belongs to
\[
       [l a_Q,l b_Q]\ \subseteq\
                 [a_i+ha+C,\ a_i+hb-C]\ \subseteq\ T_i+hT .
\]
The upper comparison uses \(l b_Q\le\theta'(a_i+ha+C+a_Q)\). The old i is used **only at its minimum** for the lift, so no spacing assumption on \(T_i\) enters. Both h and l are \(O_{P,Q}(1+a_i)\). The inserted order \(l v_Q=O_{P,Q}(1+a_i)\) is less than \(v_i\) for \(v_i\) sufficiently large, even before counting the removed P copies. When \(m\ge h+a+2\) the trade is therefore forbidden. This calculation applies even to a positive-surplus i whenever the chosen lower-ratio donor exists.

## 5. Uniformity and mean order

Through order B there are finitely many possible marked graph types P. Choose one most frequent among the \(m_B\) entries. For \(v_i>B\) none of those entries is i. There are at least \(m_B/F_B\) copies, where \(F_B\) is the number of possible types, enlarged to at least one. Conditions (3), \(m\ge a+2\), and \(m\ge h+a+2\) in §4 when needed, are all fulfilled at \(m\ge C_P(a_i+g_i)\) for a fixed \(C_P\). The order thresholds of §§3–4 are fixed for each P. Taking maxima over this finite list proves (1).

In particular these constants were obtained on abstract words subject to conditions 1–3. The donor lists do not impose a global absence of smaller witnesses on an arbitrarily large denied sequence. For any actual word only comparisons **within its payable order** were ever needed. Neither a universal low-ratio price cutoff nor a decision whether the ordinary minimum is finite enters (1).

For (2) take \(B=\lceil2A\rceil\), so \(m_B\ge k/2\). Every index has \(a_i+g_i\le 2p_i+1\le 2C_0(Ak)^{1-\delta}+1\) under the displayed power input, reducing \(\delta\) to at most one as necessary. For large k the second alternative of (1) fails uniformly in i. For bounded k use \(v_i\le Ak\). With the more general input \(f\) use \(\max_{t\le Ak} f(t)=o(k)\). This proves (2).

## 6. A full bounded word in each linear thin ball

Use the actual minimum and [the delayed construction](radial_uniform_activation.md#2-delay-at-one-arbitrary-root) with \(s=0\). It gives \(O_A(1)\) chains with summed minimum travel \(\Omega(R)\), as checked in [the minimality application](radial_uniform_serial.md#5-application-to-one-thin-ball). One chain therefore has minimum \(\Omega_A(R)\) at order \(O_A(R)\). Every nonbridge term satisfies the individual strict comparison and all private stars there are real.

For the k nonbridge terms \(\sum v_i\ll_A R\) by the block sum. Since \(d_i\le C_0 v_i^{1-\delta}\) and there are at most \(k+1\) bridge costs, the chain minimum is at most
\[
                   k+1+C_0 k^\delta\big(\sum_i v_i\big)^{1-\delta}.
\]
Thus \(k\gtrsim_A R\). Equation (2) applies with a fixed mean-order bound. In particular **the whole chain** has a fixed individual order cap depending on A and the stated uniform inputs. The [reallocation and strict gain tests](radial_uniform_serial.md) then remove only \(O_A(1)\) identifications and \(O_A(1)\) terms admitting their indicated changes. At least one genuine consecutive portion has \(\Omega_A(R)\) bounded ordinary terms, all joined by single edges, all satisfying the near-power obstructions at both ports. The finite supporting-line comparison of [string trade](../../astra63/string_trade.md) may also be used on this bounded catalogue.

This argument is additional to the common-return bill. It gives a fixed cap at fixed linear thinness and does not itself exclude a long run of one unmodifiable type. For a growing thinness multiplier, (1) still applies to every observed bounded catalogue, but the mean-order step in (2) no longer gives a fixed cap.

## 7. A necessary exterior gap at an arbitrary private body

A further consequence need not have any serial reservoir outside the body. Fix just one genuine ordinary donor P of adjusted ratio \(\theta=b/a\). Take an actual private body i at either order minimum, of order \(v_i<N\), with the open part avoiding the possible defect and both ports supplied by bivalent contacts. Assume
\[
                            b_i/a_i\ge\theta.
\]
There is a fixed threshold on \(v_i\), depending on P and the uniform price bound, above which the following is necessary. Some actual exterior return of price y and some dyadic D have
\[
             d_i<D-y<p_i,\qquad D-y\notin T_i-1,               \tag{6}
\]
and y lies in **no** interval of true exterior return prices of width at least \(g_i-1\). In particular an individually large body of at least the donor slope cannot have a full price interval, even at exact equality of slopes. This test concerns exterior paths avoiding both the open sites and all edges of i. There is no assertion that all exteriors are sparse.

Use the dictionary of §3 even with no old copies of P. Replace i by its Q and l copies of P, with one unit edge per join and no outer leads inside the replacement. The adjusted minimum is the same and the maximum is no larger. The order is strictly smaller as proved there. This single substitution is simple. If there is only one new body, a possible edge between its two ports occurs only at minimum one. Since the old minimum is identical, the original graph would already have this edge in i and the exterior cannot have a duplicate.

Minimality forces a dyadic, necessarily crossing the new string once and using some actual exterior return y. The new price \(D-y\) is in the old hull and cannot be an actual old price. This proves (6), since both extrema were actual. If \(y\in[l,u]\) for an exterior integer interval of width at least \(g_i-1\), its translates by all old prices cover \([l+d_i,u+p_i]\) without an integer gap. In particular a real old cycle realizes D, impossible.

This conclusion includes a direct finite test on the **other** passages of a witnessing return. If it independently traverses at least \(g_i-1\) sections whose current prices can each be changed up or down by one, preserving the chosen exterior connection in arbitrary combinations, then the available exterior interval through y already has the prohibited width. It would not suffice for these sections merely to have unit pairs elsewhere in their menus. This extends the gap test to ratios arbitrarily close to the chosen donor slope without demanding a central margin.

## 8. Controls and the need for the signature

Equality of both extremes alone is insufficient in the retained-copy comparison. In adjusted arithmetic let \(T=\{2,3,5\}\), \(T'=\{2,4,5\}\). Both \(12T\) and \(11T+T'\) have extrema 24 and 60. The latter contains 59, which the former misses. The upper fringe check of §3 excludes this operation. This is an arithmetic example, without a claim that these precise menus are physical.

Run `python -B radial_uniform_catalogue_check.py` with assertions for [the finite controls](radial_uniform_catalogue_check.py) and [their receipt](radial_uniform_catalogue_check.txt). These compare exact sumsets, including the equal-ratio and genuine-hole cases, and check the lower-slope construction with rational arithmetic.
