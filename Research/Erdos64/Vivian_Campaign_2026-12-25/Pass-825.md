# Pass 825 — Broken Chain: geodesic strip descent and a disjoint large-cycle bill

**Status: exact finite physical descent of any terminal-gap instance to a more rigid gap instance.** This strengthens the relatively isometric gap cycle of Pass 824 by minimizing its fixed strips as a secondary criterion. Either the two strips are geodesic in their respective compatible induced subgraphs, or there is another actual terminal-price gap in a strictly smaller graph disjoint from the previous cycle except at one site. The descent has two exact budgets: decreasing lower terminal price, and disjoint induced cycles in the original receiver. It does not eliminate the eventual compatible-geodesic case.

## 1. Choice and an exact upper size bound

Take a finite simple graph G, distinct s,t and adjacent attained terminal prices a<b, gap g=b-a. Choose an elementary crossing swap minimizing lexicographically (M,c), where M is the number of edges of its active cycle and c is the number of edges of its common fixed prefix and suffix. This is distinct both from Pass 823 (price difference first) and Pass 824 (only M first). Write U,V for the active tracks of lengths l<L, C=U union V, endpoints x,y, P for the common prefix including x, and S for the common suffix including y. Thus P, C, S intersect only at the two corresponding ends and

\[
 l+c\le a,\quad L+c\ge b,\quad L-l\ge g,\quad M=l+L.
\]

Pass 824 applies without any change. There is also a universal *upper* bound on M: take any actual path of price a and any actual path of price b. The first-divergence/first-rejoin reconfiguration procedure of Pass 823 uses only edges of these two original paths, because each step replaces a section by a section of the eventual target path. Some exchange crosses a,b, and its active cycle is a subset of their original edge union. Minimality of M therefore gives

\[
 \boxed{g+2\ \le M\le |E(P_a)\cup E(P_b)|\le a+b.}            \tag{1}
\]

No relative order of the common edges in the two initial paths is assumed. In particular this is a finite bound in terms of the gap endpoints, not in terms of the unknown witness order.

## 2. A short same-strip shortcut is impossible

Consider a real ear between two distinct sites of P, with open interior outside P,C,S, replacing a prefix segment of length h by a shorter ear of length r<h. (Reverse the argument for S.) Both old s-t paths can use it, reducing their full prices by delta=h-r. The lower price remains at most a. If the new upper price were still at least b, the new pair would have the identical active cycle C, smaller c, and cross the original gap, impossible. Thus the new upper price is at most a. Comparing the old upper path with its shortened version is an actual elementary crossing exchange, whose cycle length h+r must be at least M.

Consequently, writing p_+=c+L for the actual upper full price,

\[
 \boxed{h-r\ge p_+-a\ge g,\qquad h+r\ge M,\qquad
                     2h\ge M+p_+-a.}                         \tag{2}
\]

In particular no compatible shortening ear across a strip subsegment of length less than (M+g)/2 exists. This is a restriction on actual ears with their full interiors, not an assumption that the strip is itself globally geodesic.

For an ear from z in the open fixed prefix to w in the open fixed suffix, let h,k be their respective along-strip distances to x,y and r the real ear length with open interior outside P,C,S. The route using the prefix to z, the ear, and the suffix from w gives an elementary alternative to each old path. The two comparison cycles have lengths h+k+l+r and h+k+L+r. They could both be smaller than M only if h+k+r<l. One must cross the gap, so

\[
                        h+k+r\ge l.                           \tag{3}
\]

Combined with Pass 824's exact P-to-C and S-to-C distance bills, this identifies three literal strips with constrained mutual shortcuts.

## 3. Either both terminal strips are compatible geodesics or a strictly smaller gap instance exists

Define the compatible prefix graph

\[
 G_P=G-((V(C)\setminus\{x\})\cup V(S)).
\]

Its terminals are s,x and it contains the original P. Define the symmetric suffix graph G_S by deleting V(C) minus y and V(P). If a fixed strip is empty, its equal-terminal distance is zero and it cannot offer a shorter replacement; the descent below is used only for a nonempty strip.

Suppose P is not a shortest s-x path in G_P. Let P' be a shortest one, with length d<|E(P)| and saving delta. Append each of the two original active tracks and the original suffix to P'. Both are real simple s-t paths since the compatible graph excludes every other active or suffix vertex. The new lower full price is at most a; the new upper is either at most a or at least b. The latter is impossible by the second minimization coordinate c. Thus the new upper price is at most a.

Set T=L+|E(S)|, the exact fixed upper tail cost. Any simple s-x path in G_P extends through V and S to an actual simple original s-t path, paying exactly T. Hence the terminal price menu of G_P avoids the entire open translated gap (a-T,b-T). There is an attained price at most a-T (the new shortest prefix) and an attained price at least b-T (the old prefix, because old upper crosses). Let a' be the greatest attained price on the first side and b' the smallest attained price on the second side. Then a',b' are an actual adjacent pair in G_P and

\[
 g'=b'-a'\ge g,\qquad
 a'\le a-T\le a-L\le a-\lceil(M+g)/2\rceil.                    \tag{4}
\]

Every elementary crossing of this new gap extends by the same tail V,S to an original crossing of a,b with **identical actual active cycle length**. Its minimum crossing-cycle size M' is therefore at least M, irrespective of the different overshoot or dyadic scale. The new graph is strictly smaller: the deleted active cycle alone has M-1 vertices distinct from x. Moreover any new selected active cycle meets the old C at most at x. The suffix version follows by reversing the original terminal pair.

**Descent theorem.** Repeat the same lexicographic minimum choice in the smaller compatible subgraph whenever one of its fixed strips admits such a shortening. At every step:
* the actual gap size cannot decrease;
* the minimum actual active cycle length cannot decrease;
* the lower attained price strictly decreases by at least ceil((M+g)/2);
* at least M-1 actual vertices are discarded from the next induced graph.

Since the lower attained price is a nonnegative integer, this terminates, without any upper bound on G's order, in an induced subgraph and genuine adjacent-price gap of at least the original size, whose minimum active cycle is at least as long and whose two fixed strips are shortest in their respective compatible subgraphs. Each subsegment of a shortest strip then realizes its actual shortest distance in that same compatible subgraph. Together with C-isometry from Pass 824, all three literal rails obey their own geodesic conditions. These are relative distances: no claim that the final strips or cycle are simultaneously isometric in the entire original graph.

## 4. A disjoint physical cycle bank, with two exact budgets

Let the descent encounter cycles C_0,...,C_{h-1} with M_i=|E(C_i)|. Write a_i,g_i for the lower price and gap of each instance. Sum (4) for every nonfinal step:

\[
 \boxed{\sum_{i=0}^{h-2}\lceil(M_i+g_i)/2\rceil\le a_0-a_{h-1}\le a_0.}   \tag{5}
\]

In particular h-1≤floor(a_0/ceil((M_0+g_0)/2)). This is a real consumed terminal-price budget, not a purely asymptotic descent argument. It is not a uniform finite bound independent of the gap endpoints.

Every subsequent graph retains at most a single vertex of C_i, namely the active endpoint kept by that descent step. Delete this possible contact from C_i (and any one vertex of the final cycle). The surviving actual paths, each with M_i-1 vertices, are mutually vertex-disjoint in the original graph. All of them lie in actual nonbridge blocks, since each is part of an original real cycle; no assertion about bivalent sites or minimum degree in the recursive subgraphs is needed. The large induced cycles are genuine and distinct even when the successive subgraphs intersect at a retained contact.

In the application to a receiver G of order w<N in the true one-defect minimum, G has at most three original low sites. Apply the qualitative uniform weak path inequality from Pass 806 **in the original full receiver G**, not in its successively damaged subgraphs. For any fixed gamma>0 it gives

\[
 \boxed{\sum_{i=0}^{h-1}(M_i-1)
       \le \gamma w+C_\gamma(5+h).}                            \tag{6}
\]

This uses only the named separate finite-test no_lines dependency, with no disputed numerical exponent or uniform margin. In particular if M_0-1>C_gamma,

\[
     h\le \frac{\gamma w+5C_\gamma}{M_0-1-C_\gamma}.
\]

Thus repeatedly evading the compatible-geodesic terminal strip condition requires real separated long cyclic material, not an infinite descent of logical states inside one fixed cycle. Absolute finiteness of h for a single finite graph is not itself a bound on the size of the original series class.

## 5. Consequence and live obstruction

Passes 815,816,819 force a physical large-gap receiver in any arbitrarily long fixed-A thin-corridor obstruction; Pass 824 gives a relatively isometric induced cycle there. We now obtain either such a cycle with both compatible-geodesic terminal strips, or a larger-gap compatible-geodesic instance reached by strictly decreasing real terminal price and physical order, with one distinct large cycle per discarded stage. The first case may occur immediately. This is one genuine descent of the required physical gap, not a descent that pretends to solve the conjecture: deleting the fixed strips can expose many formerly full vertices, and we have not shown the surviving graph obeys the original degree hypotheses.

The next target is the final three-rail geometry. Separate accounting for contacts to the deleted earlier cycles is essential before making minimum-degree deductions in the final subgraph. Within the three current rails the same-rail metric constraints and the cross-rail shortcut bills (2),(3), and Pass 824's fixed-strip distance bill constrain all actual short returns. A proof that these full-degree returns force a smaller crossing cycle, or an independent safe replacement, would attack the remaining gap directly. No class-size, order, or unrestricted radius ceiling has been claimed.

## Controls

[Deterministic controls](check_pass825.js) enumerate physical path pairs, choose minimum (M,c), verify (1) by the actual original edge union and (2),(3) for actual ears, and recursively search the compatible graphs until their strips are geodesic. Deliberate serial cycles with increasing passage gaps exercise repeated strict descents in both orientations. [Receipt](check_pass825.txt). Synthetic geometry only, not a census or a Lean proof.
