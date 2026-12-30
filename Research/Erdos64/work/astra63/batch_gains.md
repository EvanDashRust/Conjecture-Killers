# Large gain from distinct choices in short length intervals

30 December 2026 UTC. This replaces the induction on signed spectra of individual rungs in [the one-apex ladder](one_apex_count.md). It is enough to have the small difference gcd on each through menu. The count uses the *multiplicity of the two-rung gains*, measured on one true pair of rails. Neither through-menu cardinality nor any hypothesis on a raw interval enters.

## 1. An integer lemma

Use large integers L and \(D\ge L^{170}\). There are \(N\ge D/L^{16}\) independent choices with menus
\[
              0\in S_i\subseteq[-D,13D]\cap\mathbb Z,\qquad
              \gcd S_i\in\{1,2\}.
\]
Choose \(g_i\in S_i\cap[D/2,13D]\) at each place. Suppose each value g occurs at most \(D/L^{110}\) times in this distinguished list.

**Conclusion.** For some absolute c positive, the sum offers all even values in \([a,b]\), with a even, \(0\le a=o(ND)\) and \(b\ge c ND\). In fact the preliminary cost is \(O(D^2/L^{30})\). One can use only the first \(o(N)\) choices of an appropriate reordering to obtain width \(100D\), then extend it by increments from the other choices.

Set \(r=4\lceil L^{30}/4\rceil\). Use at most the first half of the places to form batches. Group by parity of g and by consecutive numerical bins of width \(D/r\). From each group extract disjoint batches of r **distinct** values, stopping when fewer than r different values remain. The total number left in this half is
\[
                         O(r^2 D/L^{110})=o(N)
\]
since there are \(O(r)\) groups and less than r values per residual group. Thus there are \(\Omega(N/r)\) batches.

At a batch select exactly \(r/2\) of its gains, setting the other positions to zero. These sums are even. Their diameter is at most \(D/2\), while their cardinality is at least \(r^2/4+1\). Indeed in the increasingly sorted list, go from the left half to the right half by moving one selected index at a time one step to the right into a vacancy. There are \(r^2/4\) moves and every one strictly increases the sum.

Attach an extra unused whole menu to each batch, using different positions of the second half. Each new sumset has difference gcd either one or two, since it includes a translate of this extra menu. Its diameter is at most \(15D\), all its elements are positive and its maximum is \(O(rD)\). Keep a majority difference gcd. Take
\[
                k=\lceil4096D/r^2\rceil
\]
of that kind. There are enough since \(Nr/D\ge r/L^{16}\to\infty\). We have used only \(k(r+1)=O(D/r)=o(N)\) positions. Translate each set to minimum zero and divide by the common gcd.

Apply [Lev, Corollary 1](https://arxiv.org/pdf/0806.4580#page=4) with \(\ell=16D,\ n=r^2/4\). Each normalized set lies in \([0,\ell]\), has at least n elements and difference gcd one, and \(k>2\lceil(\ell-1)/(n-2)\rceil\). The sum contains an interval of length at least \(k(n-1)>200D\). After undoing normalization there is an even progression of width at least \(100D\). For gcd two all untranslated batch sets were even since the extra menu contains zero. For gcd one take the even terms. The upper cost so far is \(O(krD)\).

Use the distinguished even gains and pairs of distinguished odd gains on all unused positions, dropping at most one position. Each addition offers zero and an even price of at most \(26D\), so the progression extends by that much. This gives the claimed lower and upper estimates. This construction needs just a single realization per position. Even when two batches use interleaved position sets, the choice intervals on the physical graph will be disjoint.

## 2. A ladder in either longitudinal direction

Take a ladder from the [embedded positive matching extraction](t3_positive_matching.md). Keep \(n\ge D/L^{12}\) rungs in a bin pair of a fixed bisection node. The left and right rails A and B are disjoint intervals each of length at most \(D/128\) on a real longest path P. Read A forward on P and B backward. In those directions the rungs are in the same order. The rung interiors lie in separate components off P. At each rung all fresh contacts on each rail are inside its own hull, the hulls mutually disjoint and ordered on each rail. We use the following actual data.

* A passage from A to B joins the first A contact to the last B contact, and a passage from B to A the first B contact to the last A contact in these directions. All passages are inside their own component and fresh feet, missing all other P sites. They may visit more than the selected two fresh feet.
* Each of these two menus lies in \([1,6D]\) and has difference gcd one or two. It has a **proper** choice of price at least \(D/2\), meeting P just at the indicated ends. The preceding bullet and these conclusions hold by [the extra-foot argument](t3_positive_matching.md#3-removing-the-extra-feet-from-a-congruence-test).
* For now suppose the first, middle and last rungs can each send an arm from its A hull to a common apex v at price at most \(10D\). Such an arm meets P just at that tip and stays in the named component before v. Only two arms will be used.

Two of these three tips have the same parity of A coordinate plus arm price. Between them take a consecutive gap of at least \(n/2-2\) other rungs avoiding the third reserve. Pair successive rungs of this gap. At each pair either keep A or turn from A to B at the first and back to A at the second, joining their B contacts along B. The unselected hulls and the parts of the selected hulls beyond or before the named contacts cause no collision. On both rails any additional contact used is in an interval **skipped** by the external portion of this passage. Thus the signed gains over the corresponding A segments, including the option zero, really are independent choices. This is the [physical two-rung substitution](apex_packet.md#a-simple-weave).

Each gain menu \(S_i\) lies in \([-D,13D]\) and has gcd one or two by fixing the second rung and varying the first. Use the two proper choices to designate \(g_i\). Its value lies in \([D/2,13D]\), since less than \(D/128+1\) edges of A are dropped. There are at least \(D/L^{16}\) pairs. If no gain occurs more than \(D/L^{110}\) times, §1 applies. The starting price including the two arms and the A rail is even and at most \(21D\). The resulting actual simple cycles through v contain an even progression from a positive lower endpoint to at least twice that endpoint. This forces a dyadic. Hence a dyadic-free ladder must have a distinguished gain of multiplicity **above** \(D/L^{110}\).

This step also works for a pair of end arms of summed cost \(o(nD)\) giving even baseline, with the required intervening gap. If the arms reach distinct labels, the conclusion is a power path between these labels. That case needs its own projection count. No cut through an internally used label is implicit.

## 3. High multiplicity pays directly

Use the [common depth of the extraction](positive_matching.md#binning-before-cutting-at-h), with the **original maximal bins** of \(D/128\) edges except at a final partial bin. The retained lists may have lost records but the bin membership is unchanged. In a fixed bisection node I write P coordinates of the left and right tips of a proper passage on rung i as \(x_i,y_i\). Write \(p_i\) for its price, \(s_i=y_i-x_i-p_i\) for the saving on P. Let \(K_I\) be the set of savings in this node including zero, using just the path and the components assigned there with their fresh incidences. For a designated detour using rungs i,j in order, as in [the distinct-gain formula](sparse_apex_gains.md#a-large-list-of-distinct-gains),
\[
                g_{ij}=2(y_i-x_j)-s_i-s_j .
\]
Here the B segment has length \(y_i-y_j\), while the deleted A segment has length \(x_j-x_i\). Both individual savings belong to \(K_I\).

With \(g_{ij}\) fixed in a list the \(s_i+s_j\) are distinct, since the right coordinates decrease and the left ones increase. Thus the high multiplicity gives more than \(D/L^{110}\) values in \(2K_I\). Each value is within \(13D\) of twice a right-minus-left separation in that bin pair.

A particular value can be so charged by only an absolute constant number of the original bin pairs at I. Indeed, in bin order the right coordinate ranges decrease and the left ranges increase, allowing equality of a bin. Between the first and last charged witnesses, each coordinate varies by at most \(13D\). At most \(O(1)\) maximal bins on either side meet this range, including possible final partial bins. There is only one original ladder per occupied bin pair.

Each list has at most D records and \(D/L^{110}\gg1\). Consequently all these high-multiplicity lists in I account for
\[
                           O(L^{110}(|2K_I|-1))
\]
records. The \(K_I\)'s add inside the true K at a fixed depth since distinct nodes have disjoint rails and use different private components. Thus \(\sum_I(|2K_I|-1)\le|2K|-1\). The total cost is \(O(L^{110}q)\) for \(q=|3K-K|-1\), much less than \(m/L^{15}\) in the contradiction regime of [the matching theorem](t3_positive_matching.md). There is **no** small-D versus large-D split.

[Local controls](check_batch_gains.py) with [receipt](check_batch_gains.txt) verify the fixed-cardinality sums, possible parity normalization and the monotonicity calculation on finite systems. The integer proof uses the indicated theorem of Lev. No signed sum has been implemented as multiple physical uses of one component.
