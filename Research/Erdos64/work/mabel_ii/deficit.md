# A third price set pays one unit per additional choice

1 January 2027 UTC. Finite arithmetic, independent of any graph conjecture. The bound below replaces the quadratic numerator and the congestion loss of [half addition §1](../astra63/half_addition.md) by the exact number of increments. It applies to arbitrary sets of integers after translation. The length requirement is sufficient. See [shorter reach](reach.md) for a sharper estimate using polynomial evaluation.

## 1. Sharp deficit, explicit approach length

Let \(A,B,C\) be finite nonempty sets of nonnegative integers, \(\min C=0,\ H=\max C>0,\ k=|C|-1,\ g=\gcd C,\ m=H/g\). For a target \(t\ge0\) define
\[
 d=t+1-|A\cap[0,t]|-|B\cap[0,t]|.
\]
All intervals below contain integer points. Suppose \(a\in A,\ b\in B\) and
\[
 g\mid t-a-b,\qquad t-a-b\ \ge\ H(3+\lceil 2m/k\rceil).
 \tag{1}
\]
Then
\[
                    t\notin A+B+C\quad\Longrightarrow\quad d\ge k.       \tag{2}
\]
This is a bound on the **combined** deficit. Neither set needs a half-density bound separately. If \(d<0\), zero alone suffices in C by reflection. At \(d=0\), one usable nonzero shift suffices. The endpoint \(d=k\) really can fail. Take \(A=B=[0,n-1]\), \(C=[0,k]\), \(t=2n+k-1\) with \(n\) large. The maximum sum is \(t-1\), (1) holds with \(a=b=0\), and \(d=k\).

### Proof

Assume a miss and put \(A_0=A\cap[0,t]\),
\[
 Z=((A_0+C)\cap[0,t])\setminus A_0,\qquad y=t-b .
\]
Since \(0\in C\), the two disjoint sets \(A_0\cup Z\) and \(t-(B\cap[0,t])\) give \(|Z|\le d\). Also \(y\notin A_0+C\). Suppose \(|Z|<k\). Restrict attention to the progression through a of step g from a to y, writing its sites as \(a+gj\), \(0\le j\le L=(y-a)/g\). Write \(U,V\) for the indices lying in \(A_0,Z\), respectively, and \(D=C/g\). Thus \(0\in U\), \(L\notin U+D\), and
\[
                      (U+D)\cap[0,L]\subseteq U\cup V .
\]
Every step in D from a site of U, if in range, lands in U or pays a site of V. In particular a step of m is available.

There is a residue modulo m entirely free of \(U\cup V\) on this progression. For each \(c\in D\setminus\{0\}\) look backwards from \(L-c\) by successive steps m. The k rays have different residues. One misses V. Its first site \(L-c\) cannot lie in U. No earlier site of this ray can lie in U either, by the step m. The *entire* residue is covered by the ray, except possibly the site L itself, which is also outside \(U\cup V\).

Use \(r=\lfloor L/m\rfloor\) full blocks of indices \(1+im,\ldots,(i+1)m\) for \(0\le i<r\). Write \(S_i,V_i\) for the residue sets of U and V on block i, and \(v_i=|V_i|\). We have \(|S_0|\ge k-v_0\). The same first-step rays \(c+jm\) show each \(S_i\) is nonempty, since fewer than k sites are paid in total. Put \(R=D\bmod m\), so \(|R|=k\) and R contains zero and generates the group. For \(i+1<r\),
\[
               S_i+R\subseteq S_{i+1}\cup V_{i+1}\cup V_i .    \tag{3}
\]
Indeed every sum lands in block i or the next block. A hit of U still in i can be advanced by m. All advances in this proof are arithmetic implications. Only **one** choice from C occurs in the conclusion.

By the empty residue, \(S_i+R\) is proper. If m is one this is already impossible. Otherwise its stabilizer K is a proper subgroup, and R meets at least two K-cosets, since it generates and contains zero. By [Kneser's addition theorem, as stated by DeVos](https://arxiv.org/abs/1303.3539),
\[
 |S_i+R|\ \ge\ |S_i+K|+|R+K|-|K|\ \ge\ |S_i|+k/2 .
\]
Summing (3) and the initial bound,
\[
 m-1\ge |S_{r-1}|\ge k+(r-1)k/2-2|V|
                           \ge (r-1)k/2-k+2 .
\]
But \(r\ge 3+\lceil2m/k\rceil\). This contradiction proves (2).

### A run and an exact finite test

If \(C=[0,k]\), one needs just \(t-a-b\ge k\). Indeed \(y\) is outside \(A_0+C\), so the last point of \(A_0\) at most y is followed by k sites of Z. More generally, if \(Q\) is the last U index at most L then \(Q+D\) may cross L for a gapped D. This is the reason for the reach assumption in (1). Without it, \(A=B=[0,n-1]\), \(t=2n,\ C=\{0,1,2n+1\}\) has \(d=1<2\) but misses. A common divisor cannot simply be ignored either. At odd t use the even nonnegative integers through t in A and B, and \(C=\{0,2\}\). This gives \(d=0\) and arbitrarily large approach length, with the wrong residue.

For any prescribed C and any licensed a,b, one can replace k in the implication by the minimum number of interior vertices separating 0 from L in the acyclic directed graph on \([0,L]\) with positive steps D. Use infinity for a direct arc. If L is unreachable the minimum is zero. Every miss gives just such a separator V by the first-exit argument. This exact parameter can be computed by integral flow using unit capacities on interior vertices. When (1) holds it is k, as the proof above applies to the reachable vertices after deleting a smaller separator, and the k out-neighbors are an upper bound. The same argument works directly in unscaled coordinates, with no gcd input needed for a flow computation.

This separator is optimal given the prescribed prices, as follows.

## 2. Exact optimum with endpoint constraints

For clarity the exact minimization when a and b are specified uses the directed graph on **all** integers \([0,t]\), arcs \(x\to x+c\) for \(c\in C\setminus\{0\}\) when in range. Start at a, forbid \(y=t-b\) as a destination. We assume \(0\le a<y\le t\). The relevant cut value agrees with the preceding graph since no increasing path to y can leave \([a,y]\) or its residue. Delete a minimum internal separator W, retaining source and sink. Let A be **all** sites reachable from a in the remaining graph, including any beyond y. Every new point of \(A+C\) in \([0,t]\) lies in W. Since y is unreachable and is not deleted, \(y\notin A+C\). Put \(B=\{t-x: x\in[0,t]\setminus(A+C)\}\). The miss is automatic, \(b\in B\), and \(d=|(A+C)\cap[0,t]|-|A|\le |W|\). The opposite inequality was proved by first exit. If there is a direct arc no miss is possible. These extremizers are numerical sets only.

One can insist on **several** known prices on each side. With \(A_*\subseteq A\cap[0,t]\) and \(B_*\subseteq B\cap[0,t]\), take sources \(A_*\) and sinks \(t-B_*\) instead. A common vertex or direct arc makes a miss impossible. Otherwise the same proof gives exact equality between the least deficit permitting a miss and the least number of nonterminal sites separating all sources from all sinks. This can be strictly larger than k. No hypothesis is made on the distribution of unknown prices.

## 3. Moving windows and physical use

For a target T in original coordinates choose subintervals \([x,x+t]\), \([y,y+t]\) in the two nominal intervals, and \(v_0+C\) inside a third price set V, with \(T=x+y+v_0+t\). Use the two lists translated by \(-x,-y\), with their actual holes. Test (1) and \(d<k\) or use the cut from §2. In particular, for any fixed \(\beta>0\), \(k\ge\beta H\) needs only a distance \((3+\lceil 2/\beta\rceil)H\). A set of diameter much smaller than t can work.

If V is a sum of independent choices \(V_j\), one for each private portion, normalize at the sum of their minima. Then \(H=\sum\operatorname{diam}V_j\), \(k\ge\sum(|V_j|-1)\), and the gcd is the gcd of all individual differences. A single adjacent pair anywhere makes it one. A group of r binary unit changes alone supplies \([0,r]\). Multiple choices inside one slot can count as a *single set* of alternatives, never as independent summands without a joint construction. The same arithmetic applies to the **union** of outside totals on different simple routes through two fixed slots, if each total allows all choices on both slots on its own route. Subtracting one such total fixes one route. Totals on different routes have not been added.

See [the layer application](layers.md) for the price and graph hypotheses, including payment for shifts. The finite tests in [check_deficit.py](check_deficit.py) exercise the cut, extremizers, and reach bound. No graph realization of an arbitrary numerical extremizer is inferred.
