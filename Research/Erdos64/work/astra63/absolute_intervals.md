# Locating an independent interval relative to powers

All physical paths and cycles are simple. The results below concern
independent choices, meaning that every sum used really is a
physical cycle length. Mere separate existence of terminal paths
does not certify independence.

## The absolute position test

Suppose independently available cycle lengths include
\[
                X+[u,v]_h,\qquad h\in\{1,2\},
\]
where the interval has step \(h\) and includes both endpoints.
For step two retain just the \(x\in X\) with \(x+u\) even.
Take \(X\) nonempty after this restriction, with \(a=\min X\),
\(b=\max X\), \(w=v-u\). All sums are at least three. Write
\(P(z)\) for the smallest power of two at least \(z\).

These sums miss all dyadic lengths **if and only if**
\[
       X\subseteq\bigcup_{D=2,4,8,\ldots}
                  [D-u+h,\,2D-v-h] .                         \tag{1}
\]
Indeed for each \(x\) take the power immediately below \(x+u\).
The step divides all relevant target differences. Consequently
\[
 \begin{split}
                    a+u&\ge P(w+2h)+h,\\
                    a&\ge v-2u+3h.                          \tag{2}
 \end{split}
\]
Each nonempty band in (1) requires \(D\ge w+2h\). Distinct
occupied bands are separated by a gap of at least \(w+2h\)
between successive members of \(X\). Furthermore put
\[
             k=\#\{D\text{ dyadic}:a+v\le D\le b+u\}.
\]
Then
\[
              |X|\le 1+(b-a)/h-k(1+w/h).                    \tag{3}
\]
Each such \(D\) deletes the entire progression
\([D-v,D-u]_h\) inside the span of \(X\). They are disjoint
since \(D\ge a+v>w\).

In particular a physical dyadic is forced whenever an
independent run has
\[
                         v+a\ge 2(u+a)-2h .                  \tag{4}
\]
The first inequality of (2) can be substantially stronger.
The example below attains (3) exactly with arbitrarily many
excluded targets.

## Adding menus by their internal gaps

Let the independent cycle sum be \(c+\sum_i L_i\).
Use a step-one run in the sum of some of the menus, or a
step-two run and restrict the remaining menus independently
to nonempty single parity classes making the total even.
Include the constant \(c\) in the run. Write the resulting
run as \([u,v]_h\). Order the other menus by increasing
largest gap \(g_i\) between consecutive values, zero for
a singleton. If
\[
                         g_i\le v-u+h,
\]
replace the run by \([u+\min L_i,v+\max L_i]_h\) and
continue. This is exact for the selected run, by overlap
or adjacency of consecutive translates. At the first
failure every remaining menu has a gap at least \(v-u+2h\).
The sum of their minima must be at least
\(P(v-u+2h)-u+h\) by (2), and their sumset must pass (1)
and (3). Use \(X=\{0\}\) if none remains. In particular
one can absorb menus of unbounded maximum diameter in
this way. No bound on the largest path length in an
absorbed menu in terms of the initial run is required.

### A test on the actual minimum with several blocks

Use the [reassembled chain](serial_reassembly.md) at a
bivalent vertex of a least graph. Write \(k\ge2\) for the
number of nonbridge blocks, \(L_i\) for their path lengths,
\(d_i,b_i\) for their extremes, \(w_i=b_i-d_i\), and
\(c\le k+1\) for the total number of joining edges. Then
\(c+\sum_i L_i\) is an independent sum. Each block has
\(b_i\ge2d_i+3\) by the computer-assisted
[three-edge margin](full_third.md). Thus the full sum
has extreme lengths \(A,B\) with
\[
                         B-2A\ge 2k-1 .
\]

Choose any \(j\) seed blocks. For each of \(j-1\) of them
take a pair differing by two, available by the
[two-apart theorem](general_steps.md#arbitrary-terminal-degrees).
For the remaining seed take a pair at odd distance \(g\),
where [the unit theorem](unit_passage.md) allows \(g=1\).
Their sum contains a step-one interval of width at least
\(2j-1-g\) if this is nonnegative, by translating
\(\{0,2,\ldots,2j-2\}+\{0,g\}\). More generally use
**any** step-one interval of width \(W\) in the seed sum.

If the remaining blocks in increasing gap order satisfy
\[
                g_i\le 1+W+\sum_{\text{earlier nonseeds}} w_l ,
                                                                    \tag{5}
\]
then necessarily
\[
                        \sum_{\rm seeds} w_i-W\ge k+1.       \tag{6}
\]
In fact the extended interval loses a total of precisely
\(\sum_{\rm seeds} w_i-W\) from the two ends of the
full range. Each unit lost costs at most two in the
difference of its maximum and twice its minimum. If the
loss were at most \(k\), the difference would be at least
\(-1\), contradicting (4). A sharper test uses twice the
actual loss at the lower end plus once the upper loss.

This nonuniform criterion uses the locations and gaps of
the particular menus. For a bound solely in terms of the
largest spread, see the [linear chain theorem](linear_chain.md).

## A sharp arithmetic obstruction, including smaller rings

The following are **integer sets only**. No physical realization
of the individual blocks is asserted. They show how much
additional graph structure is needed when using
[terminal progressions](terminal_progressions.md).

Take \(r\ge2,\ a\ge4\), and \(r\) ordinary menus
\(L=[a,2a+4]\). Use one further menu \(X\). The full
joining offset is \(c=r+2\), as on a ring with one
subdivided join and no identifications. Set
\[
 u=ra+c,\qquad v=r(2a+4)+c,\qquad w=v-u .
\]
Choose a power \(P>8v\) and integer \(s\ge2\). Put
\[
 X=\bigcup_{i=0}^{s-1}
   [\,2^i P-u+1,\, 2^{i+1}P-v-1\,].
\]
Each menu has both parities, arbitrarily long runs as
\(a\) grows, and maximum at least twice its minimum plus
three. The menu \(X\) has \(D,D-1,D-2\) at **every**
\(D=P,2P,\ldots,2^{s-1}P\). For \(L\) the three
targets may be chosen separately by the factor-two
span of \(L+[j,j]\) for \(j=0,1,2\).

Yet the full independent cycle sum
\[
      X+rL+c=X+[u,v]=
      \bigcup_{i=0}^{s-1}[2^iP+1,2^{i+1}P-1]
\]
contains **every nonpower and no power** in its range.
Here \(rL\) denotes \(r\) independent summands. Even
the number of missed individual integers is just the
number of forbidden targets. The largest gap in \(X\)
is \(w+2\), and its ratio to the minimum can be made
arbitrarily small by increasing \(P\) at fixed \(r,a\).
Each missing strip in \(X\) is forced by (1), with
equality in (3).

The missed target cannot be recovered just by requiring
a dyadic in every strictly smaller ring of the same blocks,
even with repetition and all joining shifts.

* Give ordinary blocks formal order \(n\ge\max(2a+5,r+4)\)
  and the large block formal order \(n_*>rn+2^sP+3\).
  The full order is \(N_*=n_*+rn+1\). With \(l\) blocks
  and \(j\) joining edges the formal order is the sum
  of block orders plus \(j-l\), as in the reassembly.
  Allow any \(0\le j\le l+1\).
* Two large copies are too costly. With no large copy,
  \([la+j,l(2a+4)+j]\) hits a dyadic for every \(l\ge1\),
  since \(j\le l+1\). With one large copy and \(q\)
  ordinary copies, \(q\ge r+1\) is too costly even at
  \(j=0\). For \(q=r\), smaller order requires \(j\le r+1\).
  For \(q<r\), automatically \(j\le q+2\). In all these
  cases \(0\le qa+j\le u-1\), so \(P-qa-j\in X\).
  Taking the \(q\) ordinary minima gives a dyadic.
  In particular all smaller shifts on the full list
  are witnessed at the same power.
* Every proper subchain passes all three terminal
  offset tests \(0,1,2\), even with arbitrary choices of
  ordinary edges or identifications between its blocks.
  The offset including the internal joins is at most
  its number of blocks plus one, so the preceding argument
  applies.

Thus passing all these arithmetic comparisons, nearly
complete coverage of the range and long intervals at
many scales can coexist with exact punctures at powers.
A positive argument must use more, for example a
mechanism that forces even one menu into one translated
missing strip of (1).
