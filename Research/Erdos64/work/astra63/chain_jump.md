# A necessary jump in block widths

Use the [linear chain theorem](linear_chain.md) with \(k\ge10r\).
In **any ordering** of the blocks, take a nonempty prefix of
size \(m\) with
\[
                        m\ge100M_0,\qquad
          M_0=\max_{i\le m} (b_i-a_i).
\]
Then somewhere after that prefix,
\[
                   w_i=b_i-a_i>\frac1{100}\sum_{j<i}a_j .
\]
In particular, the conclusion is stronger than a test on just
the maximum block width. The ordering here is only for adding
length sets. It need not follow the physical chain.

## Initial interval

Suppose every later width satisfies the reverse weak inequality.
Start the [interval argument](linear_chain.md#lengths-on-the-full-circuit)
on the prefix, using \(M_0\) in place of \(M\). It loses
at most one percent of the prefix width at either end. Add
the remaining blocks one by one. Each new width is at most
one percent of the accumulated width since \(a_j\le w_j\),
so the interval extends by the entire width each time.

It follows that all the estimates through the choice of
\(\lambda_i,x,y,L\) in that proof hold, including
\(0.10<p=y/L<0.14\). In particular this uses \(k\ge10r\),
\(W\ge9k\), \(k\ge100M_0\) and \(M_0\ge9\). No bound
on the final maximum width is needed at this stage.

## Rounding in stages

Use costs \(c_i=\sigma_i/T+0.6/k\), totaling 1.6.
Let \(L_0\) be the prefix weight. Each prefix entry has weight
at most \(2M_0\le0.01 L_0\), since \(L_0\ge2m\).
Every subsequent entry has weight at most \(0.02\) times
the total preceding weight, for either choice of weights.

After the prefix, partition in forward order into groups.
Starting with preceding total \(F\), close a group as soon as
its weight \(U\) reaches \(F\), or at the very end if earlier.
Thus \(U\ge F\) except possibly in the last group. Every
entry of this group has weight at most \(0.04F\), since
the preceding total just before it was less than \(2F\).

Process the groups in **reverse** order. In a group aim for
weight \(pU\) plus the shortfall carried from its successor,
initially zero. This is at most \(0.22U\). Indeed an incoming
shortfall is at most \(0.04(F+U)\le0.08U\) when a successor
exists. Take the longest initial segment in order of increasing
\(c_i/\lambda_i\) not exceeding the aim. Its shortfall is at
most \(0.04F\), verifying the induction. Its cost is at most
\(0.22\) times the group cost by the weighted average ratio.

The prefix now needs between \(0.10 L_0\) and \(0.18L_0\)
including the shortfall. First take the \(2M_0\) smallest
values of \(c_i+\lambda_i/L_0\) there. Their sum is at
most \(0.052\). Add the remaining prefix entries in order
of increasing cost per weight until first reaching the aim.
The overshoot \(h\) is less than \(2M_0\). The added entries
cost at most
\[
               \frac{0.18+0.01}{1-0.052}<0.22
\]
times the entire prefix cost, by the same ratio argument.

Combining all stages gives a selection \(J\) with weight
\(y+h\), \(|J|\ge2M_0\), and total cost at most
\(0.052+0.22\cdot1.6=0.404\). Thus
\[
      |J|<0.68k,\qquad T_J+h<0.404T+0.02T<S/2 .
\]
Each omitted block has at least four vertices, by its internal
degree bound at a nonport, so their total order exceeds \(k\).
The [smaller ring and both lifts](linear_chain.md#one-forced-scale-two-possible-lifts)
now apply unchanged, giving the contradiction.
