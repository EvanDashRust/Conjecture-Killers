# Reductions in the physical grammar

Use the notation of [realized grammar](realized_grammar.md). In particular N is the minimum order allowing one bivalent, a body for induction has order strictly below N, and a constructed menu has a stored physical realization. Write
\[
       A=c+\sum_{i=1}^k L_i,\qquad c=k+1-z,\qquad
       a=\sum_i n_i-z
\]
for a nonbare slot, its number of ordinary joins and its open order. Use \(p(A)=\max A\) and \(E(A)=\max_{[l,u]\subseteq A}(u-2l)\), over nonempty integer intervals, including singletons. Bare edges have menu \(\{1\}\). All slots in a parent have different private open vertices and positive terminal contacts.

## Terminal multiplicities do not constrain dominance

To replace a slot in an admissible parent by a real slot it suffices to have a nonempty through-menu subset and no greater open order. **No upper bound on either new contact count is required.** In particular an ordinary outer lead may become an identification.

At an internal anchor of the parent at least three logical edges remain incident to it and each contributes at least one. At either parent terminal the original two incidences came from two logical directions with one contact each. The new value is at least two. If the degree of either terminal increases, the new parent has at most one bivalent, hence is itself a contradiction at order below N. To see that this comparison is licensed, note that a new direct unit edge requires the old unit price. Thus simplicity persists, including a dipole. Every new cycle outside an individual child projects to the same logical circuit as an old cycle, using the old slots at exactly the new prices. Internal cycles are safe by construction. No used anchor is identified with a different anchor. The new parent therefore has no dyadic and no increased order. This proves the impossibility even in a dipole.

If neither parent terminal degree increases, both stay bivalent. All anchor and bypass checks in [realized grammar](realized_grammar.md) then give a body, with terminal menu contained in the old one. This removes an artificial restriction on replacements while retaining the original contact tests on generated **parent bodies**.

## Decrease can precede the interval test

Allow a replacement still failing the interval test provided
\[
                  a'\le a,\qquad A'\subseteq A,\qquad
                  (a',|A'|)<_{\rm lex}(a,|A|).
\]
It can be any word of the real catalogue, including the bare option. Reapply the test. Strict decrease terminates. Equal price sets with fewer open vertices are useful when a more economical generator exposes a further reduction. Keep enough reconstruction data to run the test on each relevant generator.

There is a version allowing a replacement made of **arbitrary** physically realized bodies, with no interval or catalogue restriction on these new children. In this version perform the main induction by original physical body order n, since every proper child has smaller order. Normalize all its initial child lists to the catalogue by that induction. Whenever a failing slot is strictly decreased by an outside word, the new parent is either impossible by the terminal argument above or remains a body of order at most n with the same logical template. Every new child is of order strictly less than n. For a rigid skeleton at least two other anchors are omitted, and for a dipole the two outer leads must still be ordinary. Therefore normalize the replacement children by the smaller-order induction. Their menus and orders cannot increase. The lexicographic decrease in the slot survives this normalization.

The same argument permits a replacement by a passing word made of outside bodies if the decrease is strict. If its menu shrinks on normalization, its interval may be destroyed. The reduction must be rechecked in the normalized catalogue, which still has the strictly smaller pair. A merely passing same-pair word already in the catalogue requires no such step.

For a word of open order a the outside search is finite. All new bodies have order at most \(a+2\), the number of terms is at most \(\max A\), and degree, simplicity, internal avoidance, through menus and total open order are tested on the actual witnesses. There is no assumed synthetic menu. Versions using arbitrary two-root pieces can first restrict to the ordinary series or bare-edge template. In an actual smaller-than-N parent with a connected replacement, off-chain material would by itself give a one-defect comparison, and nonbridge blocks of the remaining chain have the two bivalent ports by ordinary block minimality. Restricting to actual body words avoids needing this extra decomposition.

A stricter shortcut at an actual minimum is worth distinguishing. A proper drop of **open order** by the above replacement is already impossible for any actual slot. Substitute into the whole one-defect graph, where the two parent terminals can only gain degree and the internal anchors remain full. The original defect is external to the affected body. Cycles lift using the old price whenever they use the new two-root piece. This would give a smaller one-defect graph. With equal open orders, a drop of total edge count is likewise impossible under the edge tie-break. A strict reduction of the menu alone does not give the latter contradiction. For it use the terminating substitution argument.


## A direct reduction paid by identifications

For each \(i\) put \(d_i=\min L_i\). If \(z\ge d_i+1\), delete child i and choose \(c'=c+d_i\) ordinary joins on the remaining word. There are now k positions and \(c'\le k\). Its number of identifications is \(z'=z-d_i-1\). The new menu fixes the old ith choice at \(d_i\) and is a proper subset, since the previous child had a unit step. The change in open order is
\[
                        -n_i+d_i+1<0
\]
because \(n_i\ge1+\max L_i>d_i+1\). If this was the only term, then necessarily \(z=2,d_i=1\). Take a bare edge. This is the same menu and order calculation. In particular every actual occurrence satisfies
\[
                             z\le\min_i d_i .
\]
In a dipole or at a parent port, an increased contact count would give the immediate smaller contradiction above. If only one end is prescribed ordinary and enough ordinary joins remain, it may also be left ordinary by direct choice.

More generally a nonempty subset I of terms can be dropped when \(\sum_{i\in I}(d_i+1)\le z\). Use ordinary join count \(c+\sum_{i\in I}d_i\). Every dropped term saves at least one vertex. If no term remains, the only possible case is the bare replacement already described. No deletion is inferred from a formal arithmetic shift without these real interfaces.

## A large-excess exception that needs no slope test on the catalogue

For this extension use an actual regional certificate at the original \(J,\delta\), with its **partial** forward implication at s as in Pass 329, and \(B=60s^5\). The two all-passing consequences of B alone would not justify the deletion of exceptional slots here. The same argument applies with a different B if the certificate excludes sparse damage \(d\le3n/B\) at every tested order \(n\ge B\).

One may declare any slot with \(E(A)\ge4JB\) **finished**, even if \(p(A)>J\) and \(E(A)<\delta p(A)\). No replacement is needed for such a slot. This does not assert that it satisfies the original interval condition. Use the ordinary passing or descent checks on all other open slots.

Indeed at the induction stage every slot is now passing or so finished. Take the latter nonpassing slots as exceptions. On every logical circuit C choose the large-excess intervals on its exceptions, the promised intervals on its other large passing slots, and fixed maxima on its small passing slots. The physical lower price is at least three. Hence the summed excess must be negative and
\[
                  \sum_{e\in C\ {\rm exceptional}} E(A_e)
                         \le J|C|.
\]
Every slot lies on a circuit. Consequently at skeleton order \(n\le2B\) no exception can occur. If the skeleton is rigid and \(n>2B\), it is 2-degenerate on opening since a logical 3-core would restore a forbidden physical witness below N. Apply the uniform even-set bound to the exceptional charges to get
\[
                      4JB\,t\le J|E_{\rm real}|\le 2Jn
\]
for t exceptional slots. Delete the entire exceptional slots, retaining their anchors. Mark their ends and the ends of the absent marker, padding to three. The number of marks is
\[
                   d\le3+2t\le3+n/B<3n/B=n/(20s^5).
\]
The unmarked logical sites retain their full original stars. Every nonempty set off the marks has at least three distinct exterior neighbors, since the complement includes the padded marks and the original skeleton is simple 3-connected. All remaining slots pass, the real circuit test is inherited, and physical order is still strictly below N. The regional certificate gives a contradiction. Thus all actually encountered slots after normalization pass, the skeleton bound B and both original price caps are unchanged, and no new transition catalogue is needed.

This removes the condition \(\gamma_{\mathcal C}>\delta\) from **finiteness of the coverage predicate**. Let \(D=\max_{\mathcal C}m\) when the catalogue is nonempty. Set
\[
                 k_0=1+\left\lceil\max\{4JB,D^2+2D+2\}\right\rceil .
\]
For \(k\ge k_0\) reserve D terms and their unit pairs. Their sum contains an interval of width D and excess at least \(-D^2\). Append all remaining terms by extrema, paying at least two each by the additive filter. The final translation \(1-z\) loses at most one. Thus
\[
                     E(A)\ge2(k-D)-D^2-1\ge k>4JB.
\]
All these long words are automatically finished. With ordinary outer leads the same argument supplies a dyadic since their minimum physical price is at least three. It suffices to run the two coverage tests only on words with \(k<k_0\). A shorter bound obtained by any other valid test at the same parameters can also be used. The finite catalogue and the individual open reductions can still fail to close. This is not a proof that a passing choice of data exists.
