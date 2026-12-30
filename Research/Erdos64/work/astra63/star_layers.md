# Exponential logical volume forced by sparse prefix lengths

30 December 2026 UTC. This tests the common high-degree endpoint left in [exterior parity §6](exterior_parity.md#6-a-common-prefix-constraint). Keeping its genuine bare edges while growing away from a path changes a polynomial order loss into a logarithm in the **logical** order ratio. The expansion argument below also works without maximizing a path.

## 1. A rooted statement

Let R be a finite simple 3-connected graph and fix \(u\ne v\). Put \(Y=R-u\). Let F be a spanning subgraph of R consisting of physical edges of a dyadic-free graph of order at most the one-defect minimum N. Write \(Z\subseteq V(R)\) for a set containing u and v, and \(L\subseteq V(Y)-\{v\}\). Assume every site outside \(Z\cup L\) keeps its **whole R star in F**. Write \(d=|Z|\) and \(n=|R|\) in vertices.

Let S contain all **logical** lengths in Y of simple paths from v to any vertex of L. This is one set for the union of all targets. Put \(h=|S|\), using only finite sets. For every simple path P of m edges in Y starting at v,
\[
                     m=O\big(d+h\log(2+n/(m+1))\big).           \tag{1}
\]
More precisely there are absolute \(c>0,\lambda>1,C\) such that if \(m>C d\) then \(h>0\) and
\[
              n\ \ge\ c m\,\lambda^{m/h},\qquad n=O(d+|L|).
                                                                    \tag{2}
\]
Also if \(S\ne\varnothing\) one has \(m=O(d+1+\max S)\) for nonnegative S. The latter bound uses **no** upper bound on n. No constraint on the degrees at u or the vertices of P enters these inequalities.

## 2. Proof

Use the [embedded order theorem](embedded_loss.md) with an absolute constant \(C_0\ge2\). In any retained part of F mark all sites whose R stars are no longer guaranteed to be full. This meets its three-neighbor hypothesis, since every R neighbor of a completely retained unmarked set remains present and R is 3-connected. In particular \(n\le C_0(1+d+|L|)\) by marking Z and L in F.

Take a nonnegative integer r. List P in order as \(x_0=v,\ldots,x_m\). Keep **all** these vertices and Z and set
\[
               J=\{i:0\le i\le m,\ [i,i+r]\cap S=\varnothing\}.
\]
At most \((r+1)h\) indices are excluded. For each \(0\le t\le r\) form \(U_t\) by including P and Z and also all vertices reached in at most t steps in Y from a retained index in J, **with no further P visit**. Traversal for this set construction uses Y and can pass through \(Z-\{u\}\) away from P. Apart from Z and the excluded P sites the resulting vertices are outside L. Indeed any such approach of length a from \(x_i\), including zero, can be preceded by the length-i prefix to give an actual logical simple path of length \(i+a\). An endpoint in L would put that integer in S.

In the physical subgraph \(F[U_t]\) for \(1\le t\le r\), mark Z, all excluded P sites and \(U_t-U_{t-1}\). Every other site keeps its whole R star. Edges to u or back to P stay inside. Any further Y neighbor is already included or is reached in one more step without returning to P. In the latter check a shortest approach suffices, since a repeat can be truncated. Hence, writing \(w_t=|U_t|\), we have
\[
          w_t \le C_0(1+d+(r+1)h+w_t-w_{t-1}).                 \tag{3}
\]
This counts damaged P sites only once even if they border arbitrarily many growing pieces.

If \(h=0\) then L is empty by connectivity. If \(h>0\), \(m\ge 8C_0(1+d)\) and \(h\le m/(8C_0)\), take \(r=\lfloor m/(8C_0 h)\rfloor\). The first three terms on the right of (3), including their coefficient, cost at most \(3m/8\). Since \(w_t\ge m+1\), each successive layer gives
\[
                w_t-w_{t-1}\ge w_t/(2C_0).
\]
Thus \(n\ge (m+1)(1-1/(2C_0))^{-r}\). This proves (2), with the case of larger h supplied by \(n\ge m+1\) and smaller c. Taking logarithms gives (1).

For the last assertion in §1 retain all P sites, Z and everything reached from indices strictly above \(\max S\) with no further P visit. No radius cutoff is necessary. Mark Z and only those P sites of index at most \(\max S\). The same full-star check now has no last layer to charge. Embedded order gives \(m+1\le C_0(2+d+\max S)\).


## 3. Application to the genuine star

In the setting of [the exceptional first slot](exterior_parity.md#5-all-remaining-nonbare-slots-have-one-common-high-end), keep the notation there. Thus the chosen slot is \(g=uv\), every other active slot meets u, and the terminal parity count in the first actual exterior is b. At most two fixed leads are paid. The high-end case has \(\deg_R u>3\), so u is not an end of the old marker e. Let L be the other ends of the active slots different from g. In the bare graph F delete e, g and every active slot, marking just u,v and the ends of e outside L. This graph really is a subgraph of the minimum. Here \(n=n_R\) and \(d\le4\). In fact every \(x\in L\) has degree three in R. Removing the open \(ux\) slot with its edges from H leaves u full and q still bivalent. If x were also full, that would be a smaller one-defect graph. Hence its remaining degree is two.

Each logical v-to-L path in Y supplies a true prefix length either unchanged or increased by one by replacing the old e by its actual two steps through q. Take S to be the union of the physical prefix set B of exterior parity §6 and \(B-1\), discarding any negative integers. Then \(h\le2|B|=O(b)\). Only this cardinality comparison uses logical lengths.

The maximum \(p_1\) in the first exterior costs at most two leads, a route in Y starting at v (add at most one for q), and one final incidence at u of cost \(O(b)\) whether active or bare. Use that particular logical prefix P, even if its endpoint is outside L. Its length m therefore satisfies \(m\ge p_1-O(b)\). For \(b=o(p_1)\), (2) implies
\[
         \deg_R u\ \ge\ |L|\ \ge\
                 c_1 p_1\exp(c_2 p_1/b)
\]
for absolute positive constants and sufficiently large \(p_1/b\). Moreover **some** x in L has a simple v-to-x path in Y of length \(\Omega(p_1)\) by the last assertion in §1. For this one pair, even allowing the old q passage, the ordinary number of lengths in the deletion of u is \(O(b)\), since it is bounded by the whole union B. All these assertions use the same root v.

For clarity, with P now denoting an arbitrary positive-depth nested body and \(p,k\) its exterior maximum and prescribed parity count, the [first-step comparison](exterior_parity.md#1-result-and-the-exceptional-first-step) therefore yields
\[
             p\ \le\ C k\log\big(2+\deg_R(u)/p\big) .           \tag{4}
\]
Use (4) in the exceptional case and \(p\le Ck\) elsewhere, including when the degree is bounded by a fixed multiple of p. Indeed if \(p\gg k\) with sufficiently large absolute ratio, \(p_1\ge c' p\) and \(b\le k\), giving (4) directly. No estimate by physical order divided by true price is needed.

The [controls](check_star_layers.py) and [receipt](check_star_layers.txt) test the missing-star bookkeeping, the prefix extension, the extra cost at a subdivided edge and the recurrence. These are finite checks of auxiliary statements. This use of the embedded theorem is a written deduction, with its original dependencies. The result leaves a logically very large high-degree star and does not supply an absolute ceiling on a finite minimum.
