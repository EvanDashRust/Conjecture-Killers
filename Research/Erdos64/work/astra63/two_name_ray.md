# A ray with two exit names per station

29 December 2026 UTC. Written argument using [finite station rigidity](finite_station.md) and genuine repeated label assignments. A one-sided ramp of rapidly increasing prices is excluded here by an additional four-link cycle through two actual outside labels. No simultaneous use of two routes through one label is assumed.

## Data

In an infinite logical tree take a ray with stations at positions \(x_i\) in logical steps, \(x_0=0\), \(1\le x_{i+1}-x_i\le t\). The edges are bare or have the usual chosen weak intervals. At each station there are two different label names, each accessible by its own arm off the ray with a chosen interval of signed cost at most \(t\), allowing singletons. Arms of one station can overlap arbitrarily. Require every inter-arm test between different stations, by their two arms and the intervening path, to miss all dyadics. Use independent choices on that test.

Assume infinitely many different activated label names are accessible through the tree as in [replica tours](replica_tours.md). Their passages from the bases offer positive variation with translated menus from a fixed finite list of gcd one or two. For any finite list of these names one can take distinct supporting blocks. Truncate the ray beyond their projections so the path from any of these names to any later station uses the ray from its new origin onward. Require the repeated finite patterns with these anchors and individual exits as in [moving label stations](moving_label_stations.md). In particular different projected links may use separate physical copies of the same finite pattern with exactly the same label names. Only finite simultaneous transfers are needed.

**Claim.** These data are impossible. It suffices to have a sufficiently large finite number of activated names depending only on \(t\) and the translated-menu list. The distances of their contacts to the initial part of the ray may be arbitrarily large but finite.

## The one-sided price bound

First choose four distinct fixed activated names, and start beyond their projections, using one station as the new origin. Write \(P_i\) for the cumulative chosen low on the ray from that origin and \(c\) for the low of one reference arm there. Each later station, at either of its available arms of low \(a_i\), has
\[
              c+P_i+a_i=D_i+e_i,\qquad
                1\le e_i<t+x_i/2,                            \tag{1}
\]
where \(D_i\) is the preceding power. This follows from the independent inter-arm interval with signed cost at most \(2t+x_i\).

For \(i<j\) choose station names different from each other. Among the four fixed names choose two avoiding both station names. Alternate these two fixed names and these two station names on a four-cycle, using one fresh replica per link. From the two fixed names to the reference station hold the prices at fixed choices \(p,q\). Vary the ray and the far arms. The cycle has lower
\[
                  2(D_i+D_j)+2(p+q-2c+e_i+e_j)
\]
and signed cost at most \(2(p+q)+2(x_i+x_j)+4t\). Thus \(2(D_i+D_j)\) is within \(O(1+x_i+x_j)\) of a power, with a constant depending only on the finite initial data. If \(D_i\ne D_j\) its distance to any power is at least \(2\min(D_i,D_j)\). Consequently, for a fixed constant \(C\),
\[
          \min(D_i,D_j)> C(1+x_i+x_j)\quad\Longrightarrow\quad D_i=D_j .     \tag{2}
\]

We use the following elementary consequence of the four-position calculation. On a station interval of logical length \(m\to\infty\) whose total chosen step cost is \(O(m)\), some chosen arm has bounded low. The selection of an arm at each station is arbitrary. Partition into consecutive groups of \(10t+4\) stations. One group has bounded total step cost by averaging. Take its first two and last two positions. The two outer gaps have logical lengths at most \(t\), and the middle gap has logical length above \(10t\). In the four-power cancellation of [moving stations](moving_label_stations.md#finding-a-net-of-inexpensive-exits) the main term is twice the physical lower middle gap, and the errors cost at most \(t\) plus half a logical gap each. The difference is therefore positive and bounded. It is divisible by the smallest of the four powers, forcing a bounded arm.

Suppose \(P_i/x_i\to\infty\) on a subsequence. Compare its station to the next, choosing different names. Their powers in (1) are both at least \(P_i-O(t+x_i)\) and hence agree by (2), say at \(D\). The inter-arm low on this one step is
\[
              2D-2(c+P_i)+e_i+e_{i+1}<2D.
\]
It is at most \(D+3t/2\) by its signed cost, so \(P_i\ge D/2-O(1)\). Fix a sufficiently small \(\nu>0\) in terms of \(C\). At every later position \(x_j\le9\nu D\), choose a name different from the one at \(i\). Its power is at least \(P_i-t-x_j/2\ge D/3\) and thus equals \(D\) by (2).

On \([\nu D,2\nu D]\) the total step cost is \(O(D)\) by (1). Choose a bounded arm there by the preceding calculation. Thus \(P_j\ge D-c-O(1)\) at that station. At the first station \(k\) with \(x_k\ge8\nu D\), the low has grown by at least \(6\nu D\), exceeding the allowed error \(t+x_k/2\) at the common phase. This proves \(P_i=O(1+x_i)\).

All arm lows are also \(O(1+x_i)\). Otherwise take \(a_i/x_i\to\infty\) and bound \(P_j\le C_0(1+x_j)\) on the whole ray. Choose \(Q>10(C_0+1)\). Between \(Qx_i\) and \(2Qx_i\) take a bounded arm at \(j\) by the same averaging. Its inter-arm low from \(i\) is
\[
           D_i+P_j-2P_i+a_j-c+e_i .
\]
This is below \(2D_i\) but exceeds \(D_i+t+(x_j-x_i)/2\), impossible.

Finally apply [finite station rigidity](finite_station.md#statement) to a prefix ending just beyond \(2x_i\), using its actual logical gaps as the auxiliary lengths. The maximum-cost parameter there is \(O(1+x_i)\). Its endpoint loss is polylogarithmic in \(x_i\), whereas station \(i\) has linear clearance. Hence, eventually, step costs and both arms are bounded by \(A_t\) depending **only** on \(t\). Apply the test to arbitrary arm choices using the simultaneous linear bound just proved.

## Reflection with a fixed finite reserve

Put \(F=2A_t\). Take eight pairwise name-disjoint lists of activated anchors, each with at least four names and long enough for all even increments between \(E\) and \(E+4F\) by [the translated-menu reserve](repeated_leaf_groups.md#1-a-linear-number-of-different-label-sets). One may thin to a single translated menu to do so. Choose a fixed cyclic order for each list, with two distinct edges reserved for insertions. Pass to a station beyond their projections and beyond the start of the uniform price bounds, and measure cumulative lows from there.

For every integer \(s\ge1\) take the first station of cumulative low at least \(s\). Either of its names offers a total low from the new origin of \(q(s)\in[s,s+F]\), by the step and arm bounds. Call \(s\) safe for an anchor list if neither name belongs to the list. It is safe for at least six lists.

At two safe positions \(s,u\) for a common list choose two different station names. This is possible even if both name pairs coincide. Insert them separately on the two reserved edges. All anchor arms still occur twice and retain their reserve. The new baseline is
\[
                       C_{\rm list}+2q(s)+2q(u),
\]
where the constant includes routing the replaced links out to the new origin on both sides. It is even by the integer tree metric and independent of the positions. Every edge of this cyclic list uses its own replica. The same station or path need not serve two arms simultaneously.

Take a sufficiently large dyadic \(D\). By averaging on \(1,\ldots,D/2\) some list has at least three quarters of these positions safe. Write
\[
                 M=(D-C_{\rm list}-E-4F)/2 .
\]
The finitely many constants are independent of \(D\). For all sufficiently large \(D\) more than half the integers \(1,\ldots,M-1\) are safe for the same list. Reflection gives \(s,u\) safe with \(s+u=M\). The displayed baseline falls between \(D-E-4F\) and \(D-E\), and the available even increments attain \(D\). This proves the claim.

## Application

On a one-ended tree with finite hanging rooted subtrees, if all tree rays and downward paths have bounded total width, [terminal tree entropy](terminal_tree_entropy.md) supplies the mesh under the branching and unary hypotheses there. Every nonunary interior site of the ray has a side child. A bounded logical approach to a leaf joint permits two arms via two different leaf spokes, each of bounded signed cost, even when the chosen prices are unbounded. Three successive unary sites are forbidden. The argument in this note also works whenever such a mesh comes from another source. It places no direct restriction on rays with arbitrarily long stretches without nearby exits, or with no large enough finite set of activated names.
