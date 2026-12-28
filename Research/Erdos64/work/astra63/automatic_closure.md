# A finite closing predicate with unbounded exceptional prices

## Purpose and inputs

This is a sufficient certificate for the unrestricted statement, conditional on an actual partial-region certificate and the earlier graph inputs. In the candidate certificate the possible hidden prices need **no uniform maximum**, and the exceptional lower prices themselves may run through arbitrarily large dyadic scales. Verification at chosen data is finite. An accepting instance for the entire graph class has not been produced.

Use the physical body and slot presentations of [realized grammar](realized_grammar.md) and the same comparison with the one-defect minimum N. An admissible body has order strictly below N, two bivalent ends, every other vertex at least cubic, and is simple, 2-connected and dyadic-free. Its charged spectrum is \(X=1+L\), with L all simple terminal lengths. As in [pair closure](pair_closure.md), first choose rational \(J\ge1,\delta>0\) and verify an actual **partial** round giving \(B\ge4\) at these data. This must exclude each simple logical graph on \(n\ge B\) sites with at most \(3n/B\) marks, the required exterior-neighbor condition, and an actual passing expansion strictly below N with the physical stars off the marks. The forward extraction of [regional rounds](regional_rounds.md) with \(B=60r^5\) at its verified scale r gives precisely the needed scope. An all-passing whole-body cutoff alone is insufficient.

No bounded-skeleton search or universal numerical bound on the size of a representative alphabet is an input to the predicate below. The candidate supplies a finite **description**, not a list of all feasible body spectra.

## What a label means

A label certifies a finite nonempty lower set U of integers at least two with \(U\subseteq X\). The stored set is not asserted to contain every realized price. There are two kinds.

* Each ordinary label has a fixed U and a certified constant upper bound \(m\le H\) on the **actual** charged maximum. For the proposed finite ordinary alphabet require that every nonempty word satisfies
  \[
     1+\sum H_i\le J\quad\hbox{or}\quad
      E(1+\sum U_i)\ge\delta(1+\sum H_i).                            \tag{1}
  \]
  Here E is the maximum upper minus twice lower over complete integer intervals in the set. This ensures that every slot containing only ordinary letters really passes, including at all identifications. A bare edge passes separately.
* Each exceptional label comes from one of finitely many formulas \(U_\alpha(\mathbf t;x)\) with a parameter domain \(D_\alpha(\mathbf t)\). Both predicates are specified in first-order arithmetic on the nonnegative integers with addition, order and the predicate for powers of two. Require for every allowed parameter that the indicated set of x is nonempty, finite and contained in \([2,\infty)\). There is no bound on its size, the parameters or the true charged maximum. For **any** allowed choices, including repetitions, require
  \[
   E(U_1+U_2)\ge352B+J-1,\qquad E(U_1+U_2+U_3)\ge2B+J-1.              \tag{2}
  \]

No unconstructed set is used to replace a physical graph. One may overestimate the family of allowable labels without proving each realizable. When the proof assigns a label to a particular graph, the stated inclusion and, for an ordinary label, the actual upper bound must have been established.

Optionally supply a finite list of **real seed bodies**, with all edges, two terminals and a particular valid label for each, checked literally. We permit a series chain of these bodies to replace a new output. Whether a proposed formal label is itself physically realized is unimportant except for each such replacement. Use the true spectra and actual orders of these seed graphs, never just their certified lower sets. There need not be any supplied seeds at all.

## Why only one exceptional occurrence is needed

Consider an admissible expansion of one opened skeleton with all children labelled, so a real edge is bare or has a chain of such labelled bodies. A body occurrence inside such a chain is one letter. All labels of different occurrences may be chosen separately. The proof of [pair closure](pair_closure.md) uses only (1) and the first inequality of (2) at the charged **lower** sets, plus the ordinary upper condition to license physical slots after deletion. Thus the skeleton has at most \(2B\) sites. To recall the proof, mark edges by parity of their exceptional letter counts. A balanced circuit C with a positive number q of exceptional occurrences has \(176Bq<|C|\). The signed cover charges all such incidences except possibly on two series edges. Deleting the affected slots and marking the endpoints gives the partial contradiction for \(n>2B\). The untouched ordinary slots carry their actual physical upper bounds.

If a logical circuit has two or more exceptional occurrences, group them into pairs and at most one triple. The ordinary letters together contribute an interval of excess at least \(1-J\) before the slot shifts, by (1). The exceptional groups contribute at least \(2B+J-1\) in total by (2). The actual net shift costs at most the number of circuit edges, at most \(2B\). The result is an interval of physical cycle lengths with nonnegative excess, impossible. Any two different edges of a 2-connected opened rigid skeleton lie on a common simple circuit. The same is true of the two dipole alternatives. Every edge lies on a circuit. Hence **at most one exceptional letter occurs anywhere in a parent**, even if one asks to put many such letters on the same edge.

For the same reason any top word of at least two exceptional letters closes to a dyadic when the outer leads are ordinary. Its net shift is at most one. Thus the two finite verifications below need at most one exceptional parameter tuple per candidate. This is what prevents any unbounded product of counts and variable prices.

## The finite verification

Check every simple 3-connected skeleton of order at most \(2B\) opened at a designated edge and the two-alternative dipole. Use the actual degree and interface rules of [realized grammar](realized_grammar.md). There are finitely many templates, terminal routes and circuits. At each edge choose a bare unit or a word of labels, with ordinary exterior joins or exterior identifications independently, and at most one exceptional occurrence in the entire template. An occurrence is a copy, not a repeated use of the same physical interior. A word with k letters allows j internal identifications, \(0\le j\le k-1\). Let z be j plus the number of exterior identifications.

The guaranteed price sets of a slot and its contribution to a lower bound on the physical order, excluding exterior anchors, are
\[
         A^-=1-z+\sum U_i,\qquad a^-=\sum\max U_i-z.                 \tag{3}
\]
For a bare edge take \(A^-=\{1\},a^-=0\). Indeed a letter's order is at least its charged maximum. With no exceptional occurrence the true slot maximum is at most \(p^+=1-z+\sum H_i\), with \(p^+=1\) at bare edges. Distinguish the two exterior flags for the actual degrees. The two marker ends or dipole ends must each receive exactly two incidences and each other anchor at least three. A nonempty slot contributes one incidence at an ordinary exterior lead and two at an identification. Bare slots contribute one at each end. A repeated literal unit edge certified by the lower sets is impossible. There is no inference of absence of a unit price from its absence in a lower set.

For each candidate, eliminate it if any circuit sum of the guaranteed prices contains a dyadic. Otherwise form
\[
       U_{\rm out}=1+\bigcup_{P}\sum_{e\in P} A_e^-,
             \qquad n^-=n+\sum_e a_e^-                                 \tag{4}
\]
over all simple terminal routes P. When there is no exceptional occurrence put \(m^+=1+\max_P\sum_{e\in P}p_e^+\). Require at least one of these certificates:

1. The output contains an allowed exceptional lower set.
2. There is no exceptional input and the output contains an ordinary lower set whose H is at least \(m^+\).
3. A nonempty series word of the real seed bodies has charged **actual** menu contained in \(U_{\rm out}\) and order at most \(n^-\). If the exact seed menus are \(X_i\), their orders \(n_i\), and j internal joins identify sites, these two quantities for the word are
   \[
                        \sum X_i-j,\qquad \sum n_i-j .               \tag{5}
   \]
   No additional exterior leads are added in (5). Its two ends are bivalent in this chain.

A chain in item 3 need not be itself 2-connected. It replaces one body occurring as a term in a larger series word. A successful certificate concerns every **candidate transition**, including possible false positives arising from overestimated label classes.

For the genuine root check every nonempty word with at most one exceptional occurrence and every internal identification count j. Require
\[
                         (1-j+\sum U_i)\cap\mathcal D\ne\varnothing ,
                 \qquad\mathcal D=\{4,8,16,\ldots\}.                   \tag{6}
\]
For the no-defect branch check the actual cubic candidates through order B for a dyadic. Equivalently, use the all-bare opened cubic transitions of those sizes, with exact circuit tests and the price of the restored edge. A surviving one is a genuine negative output. A numerical failure in (1), (2), (4) or (6) alone is **inconclusive**.

## A finite automaton implementation suffices

The quantifiers over all numerical choices above do not require an a priori price window.

* A repeated sum of \(n_i\) copies of a **fixed finite** set \(U_i\) is described with nonnegative occurrence counts \(b_{ix}\) for \(x\in U_i\), with \(\sum_x b_{ix}=n_i\) and value \(\sum_x x b_{ix}\). The coefficients x are constants. The same formula handles exact seed menus in (5). Orders and flags are linear in these counts. Permuting a word or moving its internal identifications while retaining their total changes none of these tests.
* An exceptional set is used once per candidate in (3)–(4), with one price variable from its defining formula whenever a traversal uses it. Different tests use different variables, preserving independence. The pair and triple tests in (2) use two or three separate parameter tuples. A maximum of a finite set, interval containment, a power hit and set inclusion are all first-order formulas. Rational inequalities can be cleared by fixed positive denominators. One tests finiteness by boundedness with a quantified upper bound. No product of two variables is used.
* For clarity, read binary digits least significant first in parallel columns, allowing arbitrary trailing zero columns. A linear equation can be checked by a finite carry automaton: start with the signed constant, add the coefficients of the currently active bits, reject at an odd result, and divide by two. Accept at carry zero. For a nonnegative inequality instead round the division down, including for negative values, and accept at nonnegative final carry. At every step carries are bounded by the absolute constant plus the sum of absolute coefficients plus one. For \(\mathcal D\) require exactly one bit, outside the two least significant positions.
* Boolean operations use product and complement. To existentially discard a variable, allow either hidden bit at each step, and at the end also allow arbitrarily many further steps with **only zeros on the retained coordinates**. The new accepting states are computed by finite backwards reachability through those steps, followed by the usual subset construction. This last padding operation matters when a witness has more bits than every free entry. Universal quantification uses complement. Thus even the nested quantifiers over parameters, prices and possible replacement words give finite tests.

This is a decision argument for a **specified** finite system of formulas with the above scope. It is not an assertion that a suitable finite family must exist.

## Soundness of the closing step

Suppose a positive certificate has been obtained, and a least one-defect graph exists. Its no-bivalent branch was already covered at order B by the all-bare partial test on deletion of a vertex, as in [realized grammar](realized_grammar.md). In the genuine case delete q and take the actual block chain. On the finite decomposition trees of its ordinary blocks prove the following by height:

> Each original body can be replaced by a series of labelled real bodies with no greater order and through-menu contained in its own.

Install the child representatives in their original slots. Flatten each series inside the original chain, keeping the original interfaces on either side. All internal stars are full and the two outer contacts have their original multiplicities. The original parent terminal degrees remain two. The resulting parent has no greater physical order, in particular it is strictly below N. Every new crossing cycle lifts on the same old logical circuit by independently selecting one old subpath at each changed occurrence. Internal cycles of representative chains are safe by construction. The terminal route comparison gives menu inclusion. Simplicity persists, since any new direct terminal edge requires a price-one path in the old occurrence. The usual bypass argument gives 2-connectivity, since each expanded logical edge is on a circuit and deleting a site of one chain leaves every surviving portion joined to a surviving end.

Apply the order and single-exception argument to this installed parent. The label transition is among the tested ones and cannot have been eliminated by the guaranteed circuit test. In the first two certificate cases the actual installed parent itself receives the label. Its unseen spectrum is left unchanged, and it has the requisite upper bound if ordinary. In the third case the seed chain has order bounded by the installed parent's order and its actual menu lies in the actual parent's through menu by (4)–(5). Each constituent used now has order below N, even if the supplied graph was not compared with N in advance. This finishes the induction.

At q use the resulting top word with the old identifications. Its actual prices are contained in the original q-cycle menu. Two or more exceptional occurrences force a dyadic by (2), and fewer force one by (6). This is the contradiction.

An exceptional label was used only for lower witnesses, and for the physical regional comparison its **entire slot was omitted**. A mere finite upper estimate on selected prices of an unbounded physical slot would not have justified keeping it as an ordinary slot. The proof does not use a purported counterexample assembled from unsupported numerical labels.

## A nonempty control at unbounded scales

The following demonstrates the arithmetic interface on a **restricted** family. It does not assert a regional bound or coverage of all rigid atoms. Use no ordinary labels and take the following charged exceptional sets, at independent dyadic parameters \(t\ge4096\):
\[
\begin{aligned}
 W_t&=[t-2,2t-9]\cup[2t+1,4t-9],\\
 U_0(t)&=\{3\}\cup W_t,\\
 U_1(t)&=\{3,4,6,7\}\cup(W_t+3),\\
 U_2(t)&=\{3\}\cup[t+2,2t-1]\cup[2t+1,4t-5].
\end{aligned}
\]
Each fails even nonnegative interval excess after the outside shift by one. Nevertheless any pair at t,u contains \([t+u+4,4(t+u)-18]\) in its sum, and any triple at total scale T contains \([T+6,4T-27]\). These estimates clear (2), for example at the illustrative \(J=1,B=4\), and the scale floor may be raised as a function of any larger chosen parameters.

Consider all dipoles and all openings of the complete graph on four sites, taking the U labels as possible initial bodies. These templates have at most four slots on a circuit. The preceding estimates eliminate two exceptional terms on one circuit, however many further exceptional terms occur on it, by grouping in pairs and triples. Thus only one exceptional occurrence can survive. The full table of actual power hits on the indicated submenus is
\[
\begin{array}{c|rrrr}
 & U_i+1 & U_i+2 & U_i+3 & U_i+4\\ \hline
 i=0 &1&1&0&0\\
 i=1 &1&1&0&1\\
 i=2 &1&1&1&1
\end{array}
\]
where a zero merely means the lower set gives no contradiction at that shift.

An all-bare dipole is not simple and an all-bare four-site opening has a square. A dipole with one nonbare term closes at \(U_i+2\). On the four-site opening the nonbare term must be on one of the four edges incident with a terminal or the square remains. An identification at that terminal is forbidden by the exact degree requirement. With an identification at the other end there is a triangle of cost \(U_i+2\). With both ordinary leads the tests are \(U_i+3,U_i+4\), leaving only \(U_0\). Its charged terminal set contains
\[
             \{3,4\}\cup(U_0+3)\cup(U_0+4)\supseteq U_1 .
\]
The next such substitution is therefore excluded. All root words pass by the same argument and the first column. This verifies a restricted closure for any initial real bodies carrying these labels, with no upper-price assumption. A numerical label by itself supplies no such initial body.

There are genuine simple two-terminal graphs with the \(U_2\) price pattern if one relaxes the full-star requirement. Take a path s,a,t of length two. In parallel with each of its two edges add a length-t path and put a triangle along each of \(t-3\) of its edges, leaving its first two and last edges plain. Each detour gives all prices from t to \(2t-3\). The two independent choices give \(U_2(t)\) exactly before adding a last ear. This ear, of length \(10t\), joins the first interior sites of the detours measured from s and t respectively. It makes the graph 2-connected. The two old blocks meet at a, and the ear joins their interiors even after deleting a. Deleting any other site preserves connectivity by the old cycles and the two-sided ear. Old cycles have length three or lie in \([t+1,2t-2]\). Any cycle using the ear has length at least \(10t\) and below \(16t\) by the order, so no dyadic occurs. The same order bound places the additional charged terminal prices in \([10t,16t)\), leaving singleton interval excess negative. The many extra bivalents matter. This is a physical check of the pricing mechanism only.

The Python files price_dfa.py and check_price_dfa.py use exact finite-state operations on **all** parameters in the three labels, including unrelated scales on the two sides. They check the table, output containment, empty singleton excess, lower envelopes for pairs and triples, and a quantified witness needing more bits than the displayed numbers. There are also 900 arithmetic cross-checks on variable word counts. A literal graph at the smaller scale eight tests the last construction. The independent parity control classifies 43,712 signed openings of 3-connected graphs on four and five sites by zero, one or two exceptional edge coordinates. It does not reprove the weighted signed-cover theorem. No claim is made that these tests verify an actual regional or unrestricted certificate.
