# A physical descent inside long failed arms, excluding repeated fans

30 December 2026 UTC. This is a written application of [width descent without an apex](hereditary_width.md) and [long fans](fan_failures.md). One output excludes a repeated fan **anywhere** in each new body, including fans far from the terminals. The arm interiors of such an internal fan must be private in that body. There is no corresponding prohibition on extra incidences of its string sites or its apex.

## 1. Statements and definitions

Use the [one-defect order comparison](terminal_comparison.md), ordinary blocks, terminal chains, true \(p,d\), longest integer interval width w and greatest excess E as in [width descent](hereditary_width.md). A chain is marked if its whole menu contains no \([a,2a-1]\), with \(a\ge1\). For any raw menu put
\[
       \nu(Y)=\max\big(\{l\ge1:[l,2l+1]\subseteq L(Y)\}\cup\{0\}\big).
\]
Raw V means \(\nu(Y)>0\). The stronger three-unit requirement is not used here.

A fan is a string of consecutive sites and a common extra apex z, with one arm to z at every string site, as in [long fans §1](fan_failures.md#1-statement). The arms are private off z and disjoint from the string except at their bases, connected with full internal stars in the arm. A direct edge is allowed. The whole tested graph is simple, dyadic-free and strictly below N. A fan **private in X** additionally has no X incidence leaving an arm's open interior except to its two ends. Its string may have chords or any other outside contacts. The caps on prices in this note are on true maxima, not on the numbers of vertices used in their supports.

Fix \(0<\delta\le1/8\). All constants in the statements below may depend on \(\delta\). They need not be numerically known.

**A. Original fan with comparable prices.** Suppose there are m positions with \(m\to\infty\) and all prices at most \(m/\delta\). At least \(m/20\) positions eventually have marked arms with maximum \(>m/64\) and with the following additional property. Within each such arm is a marked chain of maximum \(a\ge c m\), with both exterior leads and all intermediate joins unit, containing a family of actual raw blocks B such that
\[
 \begin{split}
       \sum_B p_B&\ge c a,\qquad p_B\ge c m/\log_2(2m),\\
               w(B)+d(B)&=o(p_B),\qquad
        \sum_{\text{all blocks } Y\text{ in the chain}}\nu(Y)=o(a).
 \end{split}                                                      \tag{1}
\]
Each retained B has **no private fan with at least \(\delta p_B\) sites**. In particular even a fan in the middle of the body would qualify. Moreover there is no such two-terminal test consisting of two disjoint strings of at least \(\delta p_B\) sites each with complete fans, joined to the two terminals and to each other at their apices by fixed disjoint approaches, with all these supports private except at the prescribed meetings. That second exclusion does not need the extra ambient privacy of the arms, or any smallness of the three fixed approach costs.

The B from the different positions are all vertex-disjoint. The sum of their maxima is \(\Omega_\delta(m^2)\). The top comparable-price requirement can instead be a bound \(o(m)\) on the number of occupied dyadic classes of marked arm maxima \(>m/64\). In that case (1) holds with m replaced there by the individual original arm maximum, and the number of positions and quadratic lower bound are unchanged.

**B. Arbitrary low-excess arm.** Let A be any true chain with \(P=p(A)\to\infty,\ E(A)^+=o(P)\), including any sequence of marked arms. Neither an exterior apex nor a price bound relative to some fan is required. There is a chain of maximum \(a\ge cP\) with a family of actual raw blocks B of total maximum at least \(ca\), each of maximum at least \(cP/\log_2(2P)\), and each with **no private fan of \(\delta p_B\) sites**. One may choose the family vertex-disjoint. Each has \(d(B)+E(B)^+=o(p_B)\). For fixed \(\epsilon>0\), allowing the constants to depend on it, one may impose
\[
    \sum_{\text{all blocks } Y\text{ in the chain}}\nu(Y)
                                  <\epsilon a                  \tag{2}
\]
unless the following alternative holds. The chain is A and has a block of maximum at least \(cP\) with no such private fan and with a V interval starting at a fixed positive fraction of its maximum. When A is a marked arm with both leads and all joins unit, the alternative can instead require a block with maximum at least \(cP\) **failing V** and with no such private fan. The chain obtained is marked in this last setting. In every instance of (2) the retained family still has total maximum at least \(ca\) after allowing a change in c.

Each marked output chain, with its two leads and all joins unit, has an actual ordinary V failure. This alone does not locate that particular failure at the price of (1). At a raw output the missing recursive hypothesis is stated geometrically. We do not assert that the same apex is inherited.

## 2. Two consequences of a repeated hub

Here X is an ordinary body with genuine terminals s,t, of maximum b. Let z have k arms from **distinct** bases, private in X, with disjoint open interiors and meeting one another only at z. Their interiors have full degrees. No terminal belongs to an open interior since it is bivalent. If \(k\ge4\), z is not a terminal.

There are two disjoint paths in \(X-z\) from \(\{s,t\}\) to two distinct bases. Indeed \(X-z\) is connected. If not, the two-set form of Menger's theorem gives a single site h separating all surviving bases from both surviving terminals. This form allows a trivial path at a shared site and a cut at a terminal or base. Keep the components of \(X-\{z,h\}\) not containing either terminal. Restore z and h with edges to this union, omitting the possible edge \(zh\). Every vertex of the union is full. All but at most one arm miss h, including their bases. Those arms give at least three distinct incidences at z into the union, by the separating property. If h is isolated drop it. If h is a leaf prune it, leaving at most its neighbor deficient. In every case we have a nonempty one-defect graph strictly below N, impossible. Neither of the two paths need enter any arm interior, since in \(X-z\) the only way back from it is through its own base.

Consequently the following tests imply conditions 1 and 2 of [width descent](hereditary_width.md#1-the-conclusion), respectively, with \(\alpha=\delta/256\).

1. Suppose there are \(k\ge\delta b\) such arms with bases on a simple path R avoiding z and all their open interiors. Not all sites of R need be bases. Each arm has an actual power price \(Q_i\), allowing one and two. Indeed for a direct edge use one. For other chains rearrange the unit joins, if needed, as in [two-lead redistribution](two_lead_spread.md#which-arms-require-the-charge). With two exterior leads close the ordinary pole by a new bivalent, strictly below N since the two leaves were removed. With one lead add the pole edge if absent and use the actual edge if present. With zero leads use a direct edge or common neighbor if available, and otherwise merge the poles. The last comparison has full other vertices and a full merged pole, and any forced dyadic opens between the original poles. These comparisons need only the single chain and its two ends. Each power is used as an actual arm option in the original placement.

   Trim R from the first to the last base. Take the two disjoint approaches just proved and cut each at its first hit of this trimmed R. Write those hits \(x<y\) in string coordinates, exchanging s,t for this calculation if needed. Keep the right access and the arm at the last base, reached by going right from y. From x one can use any arm at an index \(i<y\), going in the appropriate direction from x. Alternatively keep the left access going all the way to the first base. From y one can use any arm at \(i>x\). These paths are simple because the two truncated approaches miss R internally and miss all arms. The two lists cover every base. Splitting each at its moving hand's starting position gives a list of at least \(k/4\) options using a fixed direction. Their prices differ by the values \(Q_i+i\) or \(Q_i-i\), all distinct. A collision would close the corresponding two arms and intervening subpath at twice the larger power, at least four. Thus \(|L(X)|\ge k/4\).

2. Suppose at least four such arms have maximum at least \(\alpha b\). Apply the disjoint-approach conclusion to just those four. They give an actual terminal route with two independent chain menus meeting at z. All choices are simultaneous, regardless of the cost of the two approaches. If all four are marked with both leads and all joins unit, this establishes also the restricted condition 2.

A private fan of \(k\ge\delta b\) sites has both properties at large b. The second uses [the long-fan theorem](fan_failures.md) to obtain at least \(3k/40\) marked arms of maximum \(>k/64\) and the true two-lead form. For two complete fans on separate terminal approaches in statement A, use the assumed disjoint traversal directly. The same power images on the first string give condition 1 by fixing a position in the second. Choosing one of the marked long arms from each string gives the restricted condition 2. With the same apex the passage enters and leaves that site just once.

## 3. How a neighbor forces small width

For every chain represented inside a fan the individual [slot estimate](short_route_agreement.md#1-the-cost-of-a-circuit-union) gives
\[
                        E(A)\ge c_0 d-\xi p-C_\xi
                                                               \tag{3}
\]
with \(c_0>0\), for every fixed \(\xi>0\). The individual estimate has no embedding hypothesis. To recall its proof, use \(E(Y)\ge1+c_1d_Y-\xi p_Y\) on large blocks by [the arbitrary-ratio surplus](bounded_ratio_surplus.md#a-form-for-arbitrary-ratios) after first decreasing the tolerance. On the smaller blocks add the menus together, with constant endpoint loss by [the explicit sum lemma](route_trim.md#an-explicit-interval-loss). Their combined excess is at least \(\sum(1+c_2 d_Y)-O_\xi(1)\) by the [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition). Pay the at most \(r+1\) units of a chain with r blocks and use \(d\le1+2\sum d_Y\). This proves (3).

For any marked arm at growing price p, \(d=o(p)\) by (3). Its internal gaps are \(o(p)\) by [vanishing gaps](vanishing_gaps.md) on the connected chain, with at most two low sites. For two marked positions i and j of maxima in a common class \([D,2D)\), D growing, suppose
\[
                         p_i\le p_j,\qquad |i-j|=o(D).
\]
Then \(w(A_i)=o(p_i)\). Indeed for a true interval of width w and lower end l in the first arm we have \(l\le p_i-w\). Let g be the largest consecutive gap in the second menu, or zero if none. If \(w+1\ge g\), overlapping translates give a physical cycle interval with endpoints \(l+d_j+|i-j|\) and \(l+w+p_j+|i-j|\). Since its excess is at most minus three,
\[
                     2w\le p_i-p_j+2d_j+|i-j|-3 .
\]
Otherwise \(w<g\). This proves the assertion, including cases in which the actual near-doubling interval in the first menu, if present, starts far above its minimum. Only two arms are used together.

Now take the \(3m/40\) or more marked arms with maximum \(>m/64\) supplied by [long fans](fan_failures.md). Let r be the number of occupied dyadic price classes there. In the comparable case \(r=O_\delta(1)\), otherwise assume \(r=o(m)\) as in A. Cut the string into windows of \(\lceil\sqrt{rm}\rceil\) positions, with the last window possibly shorter. In each window and class keep aside just one largest maximum as the closing arm. At most \(O(\sqrt{rm}+r)=o(m)\) positions are set aside. Every other chosen position satisfies the preceding small-width conclusion, uniformly since its class lower end exceeds \(m/128\). This leaves at least \(m/20\) positions eventually.

Apply [width descent](hereditary_width.md#1-the-conclusion) to every one of these arms at its own maximum, with \(\alpha=\delta/256\). Use the restricted second condition there, demanding the two chains be marked arms with both leads and all joins unit. The original arm also has these properties. The first or second output and (2) there give (1) here, including the sum over all V-passing blocks by \(\nu(Y)\le w(Y)\). Section 2 proves both exclusions. Every chain encountered lies inside the starting arm. Two terminal arms of an internal fan meet only at their necessary joint, and all further substitutions are on the genuine through menus. Interior blocks of the output chain miss its exterior ends. In different starting arms they are therefore disjoint even if those arms use a common apex. We may reuse a closing arm in the separate comparisons. This proves A.

## 4. Serial transfer without a pre-existing apex

Consider A of B. By (3), \(d=o(P)\). Its serial formula gives
\[
 u+\sum_Y d_Y=o(P),\qquad
             \sum_Y E(Y)^+\le E(A)+d=o(P) .                     \tag{4}
\]
For the second inequality add the best intervals of the positive terms and all remaining terms at minimum. Thus on any single raw term of price at least a fixed positive fraction of P, both d and positive excess are sublinear in that price.

Put \(\alpha=\delta/256\), \(k=\lceil32/\alpha\rceil\) and \(\beta=2^{-16}\alpha\epsilon\), decreasing \(\epsilon\) first to at most \(1/8\) when necessary. If a raw block Y with \(p_Y\ge\beta P\) has the private fan in question, take that fan as the initial one in A. Its m sites satisfy \(\delta p_Y\le m\le2p_Y+1\), and every arm there costs at most \(2p_Y\) at maximum. Indeed every arm and the string between the extreme arms lie, separately, on physical simple cycles. Any cycle in Y has length at most \(2p_Y\), by two disjoint approaches from its genuine terminals and use of either arc. Use statement A with parameter \(\delta/2\). The absence of fans at that smaller threshold also excludes a fan at the threshold \(\delta\). The resulting maximum scale is \(\Omega_{\delta,\epsilon}(P)\) and even (1) holds. In this case there are \(\Omega_{\delta,\epsilon}(P)\) disjoint sets of such blocks with total maxima \(\Omega_{\delta,\epsilon}(P^2)\).

In all remaining cases take the output chain to be A itself. By the choice just made no block of price \(\ge\beta P\) has a private fan as specified. There is enough mass on blocks of price at least \(cP/\log_2(2P)\) without that fan. We include the argument because the small-width premise need not hold on A in this step.

* Very small terms of price at most \(D_0=\lfloor2^{-46}P/\ell(P)\rfloor\), with \(\ell\) as in [width descent](hereditary_width.md#2-two-additive-inputs), have summed maximum at most \(P/128+o(P)\). Use [the explicit endpoint loss](route_trim.md#an-explicit-interval-loss) on these terms and fix the rest at minima. Twice the loss plus \(E(A)+2d\) bounds this sum.
* The remaining terms with a private fan as specified have \(p_Y<\beta P\) and \(|L(Y)|-1\ge\alpha p_Y\) by §2. If their maximum sum is at least \(P/8\), group them exactly as in [the finite test](hereditary_width.md#3-the-finite-test-on-a-width-bound) with \(D=\lceil\beta P\rceil\). There are k complete groups each of summed maximum at most \(2D\). Their sum has an interval of width at least \(2D\). Add all the other terms in this list at both extremes by overlap. Fix other parts of A at minima. This gives \(E(A)\ge P/8-4kD-2d\), contradicting (4).

Consequently the remaining terms without that private fan have summed maximum at least \(3P/4\). By (4) discard terms of ratio \((d_Y+E(Y)^+)/p_Y\) above a sufficiently slowly vanishing threshold at a loss of \(o(P)\) in maxima. Alternating serial positions if needed gives the vertex-disjoint assertion.

Finally suppose \(\sum\nu(Y)\ge\epsilon P\). If A is marked, add all the V intervals of greatest start. Their combined width is at least \(\epsilon P\). Unless some V failure has maximum at least \(\epsilon P\), absorb all remaining extrema by overlap. Each absorbed term contributes at least one unit of excess by the charged margin. After the at most \(r+1\) true unit joins and leads, the result has excess at least minus one, impossible. Thus in the marked case a genuine raw V failure of price at least \(\epsilon P\) exists and has no private fan as specified.

Even without the mark, the total \(\nu\) on terms of price less than \(U=\epsilon P/16\) is below \(\epsilon P/2\) eventually. Otherwise reserve these small terms until their total \(\nu\) first reaches U, using terms with positive \(\nu\) only. Less than \(2U\) of the \(\nu\) total is consumed. Add all remaining terms of price less than U by overlap, and fix all other terms at minimum. This yields
\[
                       E(A)\ge\epsilon P/2-2U-2d ,
\]
contrary to (4). Thus some term of price at least U has \(\nu(Y)\ge\epsilon^2P/32\), since there are at most \(16/\epsilon\) such terms. It too has no private fan at the stated threshold. This proves both versions of B.

## 5. Limits

The first test used in §2 works also for sparse arms on one path, and the four expensive arms for the second test need not be on that path, or even at the same hub as the first test. In a width output, one of the two tests must fail. A V failure does not by itself have small width, which is why §4 has a separate transfer using the full cost of a fan inside a block. The repeated geometry would have provided a real simultaneous crossing and enough price density. The retained non-fan bodies may have neither. We have not proved a numerical bound on a single minimum. No formal verification of the dependencies is claimed.

[Finite controls](check_hereditary_width.py) and [receipt](check_hereditary_width.txt) check the dyadic class and packet thresholds, two-arm width inequality, sparse marked-string access positions and power images. The displayed test prices belong only to the numerical width calculation. They are not thresholds for the asymptotic fan argument.
