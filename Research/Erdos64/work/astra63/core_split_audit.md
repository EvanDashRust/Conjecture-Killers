# Counting the cost of a minimal obstructing cut

Suppose every remaining record supplies a tripod on three distinct off-P labels as in [all scale cleaning](all_scale_cleaning.md), of bounded diameter. Use the shadow graph of these triples, counting records separately. The following split needs no codegree bound. Work with multiplicity \(O(L^j)\) per dyadic scale at a label as in that note. Set \(K_0=100\), \(C_0\ge e\), \(\ell_x=\ln(C_0x)\), \(\phi(x)=K_0+x/\ell_x^4\).

Recursively peel sites of record degree below 400, removing their incident records. This deletes fewer than 400 records per deleted site. On a remaining node of n vertices, seek a nonempty set S of size \(x\le n/2\) with external vertex boundary Y of size \(y\le\phi(x)\). If one exists take minimum x. Use **all** records meeting S for the following test. Each has all three labels in \(S\cup Y\). Their number is at least \(400x/3>x+y\).

Delete one such record. Let J be the shadow of the *remaining touching records*, keeping all S sites. If \(A,B\subseteq S\) are nonempty with J distance greater than two, write \(Z=S\setminus(A\cup B)\). There is no common Y neighbor of A and B in J. All original shadow edges incident to S were included in the touching family. Each set's external neighborhood can increase by at most three sites on restoring the missing record. By minimality
\[
             \phi(|A|)+\phi(|B|) < 2|Z|+y+6 .
\]
For \(a=\min(|A|,|B|)\le x/2\), subtracting \(\phi(x)\) on the left leaves at least
\(K_0+4a\ln 2/\ell_x^5-|Z|/\ell_x^4\), by comparing \(r\mapsto r^{-4}\) at \(\ell_a,\ell_x\).

Hence
\[
                  (2+\ell_x^{-4})|Z| \ge K_0-6+4a\ln 2/\ell_x^5.
\]
Take A to be a ball in J from a site of S intersected with S, and B the part of S outside the ball two steps later. Until the latter ball contains more than half of S, \(a=|A|\). Thus every such starting point sees over half of S within \(O(\ell_x^6)\) steps, so S has J diameter \(O(\ell_x^6)\). If \(x=1\) the diameter assertion holds trivially.

Take the deleted record R of maximum D. Choose \(d_0\in S\) on R. All remaining touching records are reached from \(d_0\), since every one meets S. Omit any isolated Y sites left by deletion. The shortest-tree argument of [all scale cleaning](all_scale_cleaning.md) applies on the reached labels without needing the other labels of R to be reachable. In particular the other labels may have been isolated. The same count leaves an unused record because the original number of touching records exceeds \(x+y\).

Choose the witness exponent \(K_{\rm clean}>H\) with \(6(j+1)/K_{\rm clean}<1/2\). It follows that
\(L(D_R)=O(\ell_x^{6/K_{\rm clean}})\).
The per-label multiplicity **across these scales** is \(O(L(D_R)^{j+1})=O(\ell_x^{1/2})\). Delete crossing records at cost \(O(y\ell_x^{1/2})\) and split the remaining system on S and its complement. Charge uniformly to S at rate
\[
                 O(K_0\ell_x^{1/2}/x+\ell_x^{-7/2}).
\]
A given vertex is charged only along a sequence of sizes decreasing by at least a factor two, so the total split cost is \(O(n)\) on the initial n vertices.

If no such S exists, removing any one triple decreases every boundary by at most three. Every ball grows by a factor at least \(1+\ell_n^{-4}\) until it has over half the sites. The same shortest-tree argument now gives \(L(D_{\max})=O(\ell_n^{5/K_{\rm clean}})\) and maximum record degree \(O(\ell_n^{1/2})\). The min-degree condition challenges any comparison using the shadow degree only if it has been imposed as shadow degree without accounting for repeated records at peeling. Using record degree throughout avoids that issue. No regularity, balance of the two recursive children, or prescribed residual expansion factor after several edge deletions is claimed.
