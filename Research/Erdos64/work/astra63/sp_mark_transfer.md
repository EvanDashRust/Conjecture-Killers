# A finite-state pressure bound for series-parallel parts of arbitrary order

31 December 2026 UTC. A computer-assisted induction extending [the marked block transfer](marked_block_payment.md). This uses a **different** multiple-root correction. The single-root tests are identical. It also gives an explicit bound in terms of the rigid skeletons only. All lengths in masks are attainable separately; simultaneous uses are asserted only when the interfaces below guarantee disjointness.

## 1. Statement and revised charge

Keep B, the deleting set X, and \(h,t,b,A\) as in [the earlier statement](marked_block_payment.md#1-statement). Let K range over the ordinary nonbridge blocks of \(B-X\). Write
\[
             J(K)=\sum_{\text{rigid nodes }Q\text{ of }K}
                                      (2|E(Q)|+2) .             \tag{1}
\]
Use the usual reduced decomposition, with virtual edges counted in each skeleton that contains them. Thus \(J(K)=0\) on a series-parallel block. We will prove
\[
       t\le 2b+C h+\sum_K \min\{\xi(K),J(K)\},\qquad
       C=243\cdot57 A+64A(1+57A)+960A(1+13\cdot57A).             \tag{2}
\]
Here \(\xi(K)\) is the old block charge, zero on [the finite rows and small suppressed graphs](block_mark_strings.md). In particular at the unrestricted order license one can take \(A=2\). With just one site in X the term \(Ch\) can be dropped and \(\xi_0\) can replace \(\xi\). No degree or size restriction is imposed on series or parallel nodes, on the length of a strand, or on the number of bivalents.

For a symbol assignment on K with a nonempty root set R in [the multiple-root test](marked_block_payment.md#2-the-profile-of-one-nonbridge-block), let a be the maximum number of the following paths, disjoint **outside R**. Start at R, take at least one edge, miss R thereafter, and end at a site i with symbol mask \(D_i\). For some \(v\in D_i\) require the path length plus v to be in \(\mathcal H=\{1,3,7,15\}\). Different paths have different endpoints i. Any repetitions of the starting site are allowed. Replace the multiple-root term in the charge by the positive part of the maximum of
\[
                          w-16|R|-240a.                         \tag{3}
\]
Use \(\xi^\dagger\) for the maximum of this replacement and the unchanged \(\xi_0,\xi_1\). Since a is at least the number of directly marked bivalents next to R in the test, \(\xi^\dagger\le\xi\).

The proof of [the high-incidence estimate](marked_block_payment.md#4-several-payers-with-physical-disjointness) works with \(\xi^\dagger\) and the new C. The sole change is the last projection charging c in that proof. For each use of (3) keep a maximizing family, and at each distinct terminal symbol take its indicated actual continuation. As in the rooted induction the asserted mask is a subset of real costs into private attachments, or it specifies the actual direct mark. These continuations reach distinct physical marks; no two need the same attached arm. Append the mark's edge to X, obtaining lengths \(2,4,8,16\). Their interiors miss the roots and are disjoint, also between different tests: the special centers use only their nonretained corners and attached subtrees beyond the retained roots, and the separate arms at exceptional sites do not visit such interiors. At most \(4A(h+13|Z|)\) occur, with the same exceptional set \(Z,\ |Z|\le57Ah\), by four separate projections. This pays the factor 240 in (3). The other charge of 16 for arms admitting a power path, and the special-site, corridor and Z terms, remain unchanged. It suffices now to prove
\[
                               \xi^\dagger(K)\le J(K).            \tag{4}
\]

## 2. The network summaries

Root the [reduced decomposition](clean_strands.md#decomposition-and-clean-pieces) at an actual edge of K. Treat K as the parallel combination of that edge and its complement. A node opened at its parent edge is a two-terminal network with disjoint child interiors. Open series and parallel nodes can be formed using binary joins. Here and below any terminal of the whole block requested as root can be kept as one of the last two poles by choosing an incident edge. The rigid charges of (1) do not change on rerooting.

Use the fourteen symbols of [the previous table](marked_block_payment.md#2-the-profile-of-one-nonbridge-block). At each internal site of a two-terminal network, use the selected symbol when it has degree two and otherwise the neutral choice \(0,\varnothing\). Network poles have no symbols yet. Sum the scores and subtract the terms of (1) belonging to the network. There will be an additional subtraction for punctures in §6. We work with **upper bounds** on this adjusted score and **subsets** of the actual masks. It suffices to test the forbidden sums
\[
                  D_0=\{2,6,14\},\qquad H_0=\{1,3,7,15\}.
\]
The full block tests can also forbid 30 in the first set. All masks of the required ordinary output table have maximum at most 14.

For poles x,y the ordinary summary carries the following data, besides the score and two bits saying whether the respective pole degrees are one.

* P records through lengths from x to y up to sixteen.
* \(L,R'\) record lengths from x or y respectively to an internal symbol, **adding one of the entries of that symbol mask**. The primed letter here distinguishes a price set from the root set R in (3). Lower-case \(l,r\) denote these same records with the additional requirement of avoiding the opposite pole.
* Z records sums of one price from each pole, with different terminal symbols and disjoint paths in the network, including their endpoints.

Everything except P is truncated through fourteen. In the formulas below write \(R'\) simply as U. Use set addition with positive lengths, including the cost zero only at a direct mark. All masks are truncated as specified after each operation. A smaller mask never imposes a stronger rejection. In particular a represented price only requires one witness, and different entries are allowed to use incompatible witnesses.

An ordinary through state dominates another state if it has the same pole bits, at least as large a score, and subsets of all six masks. There is a state of score minus four with every mask empty for each set of bits. Thus lower scores can always be replaced by those states. The real-edge initializer has both bits set, cost score zero, \(P=\{1\}\), and all other masks empty.

## 3. Joins with ordinary poles

Below use \(+\) for sumsets, and let a forbidden test involving several displayed sets mean that **any one** meeting the forbidden set rejects the combination. At a series join \(A(x,z),B(z,y)\), select a symbol \((v,T)\) at z if both contributing degrees are one, and use the neutral choice otherwise. Reject
\[
          U_A+L_B,\quad T+(U_A\cup L_B)
                       \quad\text{against }D_0 .
\]
The branches meet only at z, so these are real symbol-to-symbol prices. Sum the two scores and v, retain the two exterior bits, and take
\[
\begin{aligned}
 P &= P_A+P_B,\\
 l &= L_A\cup(P_A+(T\cup l_B)),&
 L &= L_A\cup(P_A+(T\cup L_B)),\\
 r &= U_B\cup(P_B+(T\cup r_A)),&
 U &= U_B\cup(P_B+(T\cup U_A)),\\
 Z &= (Z_A+P_B)\cup(Z_B+P_A)
     \cup(L_A+r_B)\cup(l_A+U_B)\\
   &\hspace{2em}\cup\big(T+((l_A+P_B)\cup(r_B+P_A))\big).
\end{aligned}
\]
For Z the first two terms extend a disjoint pair over one more network. In the next two at least one side avoids z. In the last terms z is used as a symbol, so the other turn avoids it. Each construction gives simple paths disjoint also at the junction.

At a parallel join reject \(P_A+P_B\) against \(\{2,4,8,16\}\). A price two would require duplicate actual edges. Reject also
\[
       l_A+L_B,\quad L_A+l_B,\quad
       r_A+U_B,\quad U_A+r_B,\quad
       Z_A+P_B,\quad P_A+Z_B
                        \quad\text{against }D_0 .
\]
These are genuine joins of paths either through one named pole, avoiding an extra meeting at the other, or through a new transverse passage connecting the disjoint pair in the opposite branch. Sum the scores, clear both pole bits, and use unions for \(P,l,r\). Take
\[
\begin{aligned}
 L&=L_A\cup L_B\cup(P_A+r_B)\cup(P_B+r_A),\\
 U&=U_A\cup U_B\cup(P_A+l_B)\cup(P_B+l_A),\\
 Z&=Z_A\cup Z_B\cup(l_A+r_B)\cup(l_B+r_A).
\end{aligned}
\]
The two cross terms for Z use paths in opposite networks each missing the other's starting pole.

At the last parallel join, keep x as block root, and give y its symbol \((v,T)\) if both incoming y bits are set, otherwise the neutral choice. Reject \(U+T\) against \(D_0\), then require
\[
                         w+v\le\omega(L\cup(P+T)),                \tag{5}
\]
using w for the joined score. The check also works with directions reversed. The right side is monotone under enlarging the mask. Thus (5) proves the ordinary part of (4). All requirements here and in §§4 and 5 are verified by finite closure below.

## 4. One or two exceptional poles

An exceptional pole belongs to the root set R of a test omitting R in pair constraints. Until §5 assume a nonexceptional pole is clean. Impose the condition that no path from a root to an internal symbol, meeting no other root and avoiding the internal punctures introduced below, gives a price in \(H_0\). This is exactly available for the single exceptional test. In §6 we will impose it only on paths leaving their initial site and thereafter avoiding **all** punctures.

With x exceptional and y clean, retain the y bit and just \(P,r,w\). The mask r is measured from y avoiding x. In a series join \(A(x,z),B(z,y)\) with z clean, A has this type and B is ordinary. Use the junction rule as before. Reject
\[
       r_A+L_B,\quad T+(r_A\cup L_B) \quad\text{against }D_0,
       \qquad
       P_A+(L_B\cup T)\quad\text{against }H_0 .
\]
Every displayed pair comparison avoids x, and the last expression starts at x without returning. Use
\[
       P=P_A+P_B,\qquad
       r=U_B\cup(P_B+(r_A\cup T)),\qquad w=w_A+w_B+v .
\]
At a parallel join reject the same through-cycle sums as before, \(r_A+r_B\) against \(D_0\), and
\[
                    P_A+r_B,\quad P_B+r_A\quad\text{against }H_0 .
\]
Use unions for the masks, score sum and y bit zero. At the last parallel join give y the symbol \((v,T)\) by the same rule as in §3. Reject \(P+T\) against \(H_0\) and \(r+T\) against \(D_0\), then require
\[
                                 w+v\le0 .                       \tag{6}
\]
The initial edge and wildcard states for this one-exception table are the earlier ones with the discarded data omitted.

For two exceptional poles we only need a score bound zero. This is immediate for one actual edge and is preserved in parallel. At a series join with clean junction z use two one-exception states, orienting both toward z. Choose the junction symbol and reject
\[
\begin{aligned}
  r_A+r_B,\quad (r_A\cup r_B)+T
                       &\quad\text{against }D_0,\\
  P_A+r_B,\quad P_B+r_A,\quad(P_A\cup P_B)+T
                       &\quad\text{against }H_0 .
\end{aligned}
\]
The sum of the two scores and v is then at most zero. The paths in the first row avoid both roots, and each in the second row avoids the root opposite its start.

## 5. A root opposite a blocking site

A nonroot blocking site y still allows paths between symbols to pass through it. A path from a root that goes through y need no longer obey the prohibition in \(H_0\). When x is a root and y such a blocking site we need only a score bound of one. It is important here to weaken just the comparisons that use y.

Take the first layer of parallel branches, flattening any consecutive parallel joins and allowing a layer with just one branch. For each branch having a series join at a clean z use A of one-exception type, B of ordinary type as in §4. Retain the first pair test of §4. Replace the \(H_0\) test by
\[
                           P_A+(l_B\cup T).
\]
This test still avoids y after leaving x. Record \(P,r\) and score by the formulas of §4. Although some r paths start at y and others in the formula may use z, they always avoid x. The finite check gives the following stronger local facts for these branches.

* Every positive branch has score at most one.
* Every positive branch has \(1\in r\) and \(2\in P\).

Two such branches are impossible: the two unit r choices give a path of price two through y and miss all roots. Also the two P choices would close a square. Other branches consisting of an edge, a rigid opening or a join at a puncture have nonpositive adjusted scores as shown next. This proves the required bound regardless of the number of branches. For two nonroot poles, including any number that are blocking sites, use the ordinary state. The ordinary paths from a pole that are claimed to avoid the other pole continue to do so.

## 6. Closing the induction

For the multiple-root test fix a maximizing family in (3). Declare every site of R a puncture and also declare each site outside R on the chosen paths a blocking site and hence a puncture. There are at most \(15a\) blocking sites. Every path with a price in \(H_0\) starting at a root and with no puncture after its initial site would enlarge the family. This proves the conditional prohibition of §4, with the exception concerning a blocking terminal in §5. For the single exceptional test take the sole root itself as the only puncture, using its given prohibition. For the ordinary test there are no punctures and the intended block root is treated as ordinary.

For the multiple-root test subtract sixteen from the score at **each** internal puncture when it becomes internal. No internal puncture is introduced in either of the one-root tests, as the root remains an exterior pole throughout the joins where it occurs. The masks of all summaries use no internal puncture. We make no claim about excluded paths using such sites. This is enough even for the single-root output (5), since smaller masks only decrease the right side.

Here are the remaining steps of the induction.

* A series join at a puncture has two children each with adjusted score at most two, and the junction contributes at most one. Even after keeping this one the score is at most \(5-16\). Take an empty summary of score minus four with the correct pole bits where bits are used. In particular an exceptional pole opposite a blocking site in one of the **children** has already been covered by §5.
* A rigid opening at a skeleton Q has \(|E(Q)|-1\) through networks including its actual edges. Every interior skeleton site has degree at least three, hence contributes no positive score. The adjusted score after subtracting (1) is at most \(2(|E(Q)|-1)-(2|E(Q)|+2)=-4\). Use the empty summary with the actual bits. Any internal puncture cost there only helps. The networks used here intersect only at their skeleton sites, which carry their symbols or puncture charges once.
* At the final join choose a root x and an incident real edge xy. For the ordinary test use (5), and for the exceptional one-root test use (6). In the multiple-root test (6) works when y is clean. If y is a root use the two-exception score bound zero. If y is a blocking site use §5 and pay at most one more for its symbol. Upon including the final punctures and their debits the multiple-root adjusted score is nonpositive in all cases.

Ordinary, one-exception and two-exception cases at a nonpunctured junction use §§3–4. The forward assertions on masks are simultaneous with the score induction: all represented paths have interior away from punctures, and a parallel comparison across y requiring \(H_0\) was made only when y is clean. Thus every tested rejection is necessary in the actual parent graph. This proves (4) and hence (2), subject to the finite closure checks below.

## 7. Computational certificate

The [C checker](check_sp_mark.c) has no external library dependencies beyond compiler builtins for the trailing zero count at a nonzero argument. For instance use

~~~sh
cc -O3 check_sp_mark.c -o check_sp_mark
./check_sp_mark
~~~

The computation constructs two finite dominating families, then freezes each and checks closure over the entire retained family before using the bounds. Every seed must still be covered, and every allowed join of retained states must either have score at most minus four or be dominated by a retained state. All junction symbols allowed by the degree bits are tried. Replacing a child by a dominating state preserves all the bit conditions, can only remove rejected combinations, and increases or preserves the computed score while decreasing or preserving all output masks. Thus these checks suffice for induction. Skipped low scores are covered by the empty states. The low-score bound for omitting the ordinary terminal check uses that the final added symbol has score at most one and \(\omega\ge-2\). A score at most minus three before including that last symbol passes automatically.

In the implementation P is stored through sixteen and the other masks through fourteen. Bit i stands for i, and set addition shifts for each bit of the first argument. The forbidden-cycle filter additionally lists 32, outside the retained sum range. The comparison printed for the blocking case encodes the entries one, three and seven of r in place, and entries one, two, four and eight of P shifted up ten bits. The only positive row has code 1002 in hexadecimal, giving both required bits.

[Recorded run](check_sp_mark.txt) on the stated constants:

| test | size or maximum |
|---|---:|
| ordinary retained | 7,353 |
| ordinary ordered pairs | 54,066,609 |
| ordinary maximum score | 2 |
| one-exception retained | 183 |
| one-exception series pairs | 1,345,599 |
| one-exception parallel pairs | 33,489 |
| one-exception maximum score | 0 |
| two-exception admissible junction choices, up to exchange | 932 |
| two-exception maximum at a series join | −1 |
| positive choices at a clean junction with a blocking terminal | 1 |
| maximum score there | 1 |

This is a finite computer-assisted verification of the induction, not a proof-assistant certificate. In particular allowing arbitrary rigid skeletons in (2) still incurs the cost (1).

The [independent geometry check](check_sp_geometry.py) imports the table from [the earlier small control](check_mark_table.py) and uses the standard library. It checks the C alphabet and all 32,768 possible low masks for the output table. It then samples series and parallel joins with actual graph paths, including the disjoint witnesses used in Z, and tests the proposed forbidden comparisons against explicitly realized path prices. Here the data have no state compression or wildcard replacements. The [recorded sample](check_sp_geometry.txt) has 2,118 series joins, 1,868 parallel joins, 51,763 represented pair costs and 177,037 joined comparisons. This is an additional small check and does not re-run antichain closure independently.
