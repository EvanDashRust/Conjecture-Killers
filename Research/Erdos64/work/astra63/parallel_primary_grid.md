# A short obstruction to simultaneous parallel oppositions

31 December 2026 UTC. Written finite comparison, with a finite enumeration of small integer sets in §3. In the [fixed odd-step obstruction](power_chains.md#1-the-obstruction), a positive fraction of the actual oppositions on each long chain must fail to split immediately into ordinary parallel alternatives. The proof uses the first through choice **inside** each candidate opposition. It does not use size or cheap-activation assumptions on the prices of these choices.

## 1. Every bounded reverse witness has a common central origin

Use the parity frame of [plain parity images](plain_parity_images.md). Retain its \(n-o(n)\) origins \(x_i\) at which one has an even primary power \(P_i\) and actual cap menu \(A_i\), maximum at most \(H=o(n)\). In what follows an uninterrupted segment contains no nonplain advance and all of its sites are retained. We may assume all retained powers tend to infinity, by [square root runs §3](square_root_runs.md#3-the-middle-gap-forced-by-corrections-on-both-sides) and the bound \(o(n)\) on the longest run.

For **each fixed** \(m\ge1\), apart from \(o(n)\) pairs \(i,j=i+m\) in uninterrupted segments, every solution
\[
    a\in A_i,\quad b\in A_j,\qquad a+b-2m=D\text{ a dyadic}
\]
has the form
\[
     a=P_k+2(k-i),\qquad b=P_k+2(j-k)
                 \quad\text{for one } k\in[i,j].                    \tag{1}
\]
This does not require a constant primary over the segment.

Indeed take the \(F_i=x_i+P_i,\ G_i=x_i-P_i\) of [the translation test](primary_plateaux.md). The sets F and \(G+S\) are disjoint in an interval enlarged by \(o(n)\), with \(S=o(n)\) a power above ten times H. They leave just \(o(n)\) holes. Treat \(t=x_i+a,\ u=x_j-b+S\). A collision of t with \(G+S\) gives S physically with the preceding primary. A collision with an earlier F gives twice that power with a, one with an F later than j gives D with b. A collision of u with F gives S with a later primary, a collision with a later \(G+S\) gives twice that power with b, and one with a \(G+S\) earlier than i gives D with a.

For disjoint ordered pairs \([i,j]\), \([i',j']\), equal t images give the first pair's D using b and \(a'\) with the intervening true price. Equal u images give the second pair's dyadic by the same two actual choices. Hence a choice of just one solution making t or u a hole per offending pair charges at most \(o(n)\) such pairs: partition the pairs into \(m+1\) disjoint classes by start modulo \(m+1\), then separate the two types of hole.

On the others \(t=F_k,\ u=G_l+S\) for \(k,l\in[i,j]\), so
\[
                           D=P_k+P_l+2(k-l).
\]
Since m is fixed and the powers tend uniformly to infinity, D also tends to infinity. The three powers are eventually divisible by a common power greater than \(2m\), forcing \(k=l\). This proves (1).

## 2. Real tests on a constant-primary interval

Suppose now the priors in [primary plateaux §2](primary_plateaux.md#2-an-imitated-power-must-agree-with-the-recipients-power) hold, so all but \(o(n)\) positions are in long uninterrupted intervals of constant primary P. In particular this holds in the fixed odd-step situation. Apply §1 with \(m=1,2,3\).

The opposition at i has two unit leads around a full pole \(Y_i\) with distinct bivalent ends. Say it is parallel if this pole splits into two parallel alternatives with disjoint open interiors, either a unit or an ordinary full pole with a unit lead at each end. A unit alternative costs three on the original cap and occurs only at \(o(n)\) sites by the square-root test. Remove those sites. This definition applies whenever \(Y_i\) is a single ordinary 2-connected piece and its top opening is parallel, by the [ordinary decomposition](general_pole_geometry.md#physical-bodies-and-decomposition).

At a remaining parallel site mark the two alternative sets \(S,T\subseteq\{0,1,2\}\): r belongs when the corresponding branch **with the two further outer leads** can realize \(P+2r\). Write \(U=S\cup T\). Necessarily
\[
                     0\in U,\qquad 2\notin S+T.                   \tag{2}
\]
Indeed one branch realizes the primary. Any two opposite selections whose r's sum to two would close to \(2P\) in \(Y_i\), since the two extra leads on each recorded price are removed.

Besides nearest-neighbor imitation, these are the required tests on intervals of parallel sites. When h is an inner pole under one branch, deleting **both** pairs of leads costs four, so h has prices equal to the specified through prices of that cap minus four. The untrimmed pole \(Y_j\) has prices equal to those of its cap minus two.

* At distance two steps between sites i and j, compare the inner pole of **any specified branch** at i with \(Y_j\). Join the two pairs of endpoints by one edge each, invoking [the four exact offsets](folded_spacers.md#four-exact-offsets) at offset two. This gives \(a+b-4\) dyadic. Thus by (1) each of S,T at i must contain r with \(2-r\in U_j\). The same holds with i,j exchanged.
* At distance three compare the inner poles under **any specified branch at each end**, also at offset two. This gives \(a+b-6\) dyadic. Thus each specified pair of branch sets must admit a sum three when enlarged by allowing 3 in either set. This is only a necessary test, since we give away the label 3 freely.

All these pole comparisons use disjoint full interiors and genuine terminal degrees, with no extra vertices. They fit in strict order below N. Formula (1) constrains the actual witnesses without assuming that separate choices inside **one** physical pole can be realized simultaneously. The opposite-branch test (2) is simultaneous on two real alternatives.

## 3. Eight positions do not fit

Give a parallel origin bit 1 just when \(2\in U\). Two bits at distance two cannot both be zero. Otherwise the comparison there requires both branches at the first site to offer 1, contrary to (2).

Two bits at distance three cannot both be one. At a site with bit one, labels 0 and 2 occur only on one common branch by (2). The remaining branch cannot have either label, so even with the gift in §2 it has only 1 and 3 available. Selecting those remaining branches at both ends cannot give a sum of three.

The two bit constraints already preclude a string of length eight. The possible strings at lengths four through eight, appending a bit unless it violates one of the two prescribed distances, are
~~~
4   0011  0110  0111  1100  1110
5   00110  00111  01100  01110  11100
6   001100  001110  011100
7   0011100
8   none
~~~

Discard all windows meeting the exceptional sites or exceptional pairs within distance three from §1 or §2. This costs \(o(n)\) windows of length eight. Every other such window has at least one nonparallel opposition. In particular at least \(n/8-o(n)\) oppositions have an interior which is either serial with at least two ordinary blocks or a single body with rigid top opening. The classification is a conclusion about the *omitted branch*, regardless of the size of its continuation.

This argument does not yet rule out a sequence where all interior poles are rigid. A split into the two first edges of a rigid pole does not by itself give (2), since the two interior paths might meet again before the opposite terminal.
