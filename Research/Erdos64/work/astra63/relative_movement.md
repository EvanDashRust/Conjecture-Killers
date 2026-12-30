# Linear endpoint loss and a movement bound at the relative scale

30 December 2026 UTC. This application of the
[ordinary two-track count](ordinary_two_tracks.md) removes
both logarithmic losses in the
[signed activation argument](signed_track_activation.md).
The last scale calculation uses one axis only.

## 1. Intervals for a list of movements

On any list of nonplain movements with maxima at most T
in [the maximizing geometry](general_pole_geometry.md#a-maximizing-descent)
below the one-defect minimum, the true sum of their advance
menus \(U_i\) contains all integers of parity
\(\sum\max U_i\bmod 2\) between
\[
              \sum\min U_i+C T,\qquad \sum\max U_i-C T ,
\]
for absolute C. If any one menu has difference gcd one,
drop the parity condition after increasing C.

Indeed each nonplain menu has difference gcd one or two,
since it has a step of one or two. It satisfies
\(|U_i|-1\ge c\max U_i\) for fixed \(c>0\) by the stated
ordinary count and flank calculation. In each gcd class
g subtract the minima and divide by g. The resulting
sets have gcd one, width at most T and total excess
cardinality at least c times summed width. The
[uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test)
therefore costs at most \(12T/c+1\) at each end. Restore
the scaling and translations. Use every other point
if necessary to retain only the desired parity at the
maxima. If this gives no interval for a class, just take
its maximum, losing \(O(T)\) total width, and use zero
for an empty class. Add the two progressions. To remove
the parity restriction in the indicated case first keep
one gcd-one menu aside and at the end use its two opposite
parities, paying at most an additional \(T+2\) at either
end. Every chain application uses different movements
for these independent substitutions.

## 2. A one-axis estimate

Let \(0\le x_1<\cdots<x_n<N\) be integer sites in a
dyadic interval of integral length N. Fix \(A\ge1\).
Suppose that whenever \(j-i\ge A\), there is no dyadic
of size at least four within \((j-i)/8\) of \(x_j-x_i\).
Then, for \(n>0\),
\[
                \log_2(N/A)\le C\log_2^2(2N/n).               \tag{1}
\]
Set \(\delta=n/N\), and take the least power of two
\(b\ge1024/\delta\). Subdivide each interval of length
\(H\ge 2b A\) into b equal half-open intervals. Stop on
discarded intervals, those with fewer than
\(\delta H/2\) marks. All discarded intervals together
contain at most half of n, by disjointness. For each
remaining subdivided interval of length H and mass m
give it the potential \(\sqrt{Hm}\).

If its second quarter contains at least \(m/8\)
positions, pair the first-quarter children with those
translated by \(H/2\), a power of two at least four.
Any two occupied mates would have rank difference at
least \(m/8\ge\delta H/16\ge A\) and distance within
\(H/b\le\delta H/1024\) of that power, impossible.
Thus at least a quarter of the children are empty.
Cauchy–Schwarz bounds the summed child potential by
\(\sqrt{3/4}\sqrt{Hm}\). Otherwise let \(u<1/8\) be the
fraction of marks in the second quarter. Applying
Cauchy–Schwarz there and on the rest gives the factor
\[
           \sqrt{u/4}+\sqrt{3(1-u)/4}
             \le\sqrt{1/32}+\sqrt{21/32}<.99 .
\]
In both cases the potential falls by a fixed factor.
After j rounds the retained marks still number at least
\(n/2\). They weigh at most \((.99)^j\sqrt{Nn}\) in
potential, and at least \(n/2\) since every cell of
integer length has at most that many integer positions.
Thus \(j=O(\log_2(2/\delta))\). On termination
\(N/b^j<2bA\). This proves (1).

## 3. Relative control of nonplain mass

Take a chain of total maximum advances at most m. Mark
nonplain steps of maxima at most T and connector costs
at most P in [the movement test](movement_width.md).
For W the sum of marked maxima, \(W>0\), we have
\[
          \log_2(m/(1+T+P))\le C\log_2^2(2m/W).                \tag{2}
\]
Thus \(T+P=o(m)\) suffices for \(W=o(m)\), even at a
ratio tending to zero slower than any negative power
of the logarithm of m.

To check this, let \(w_i\) be the width of \(U_i\).
Then \(w_i\ge c\max U_i\) on marked steps. Use the
[repeated positions](movement_width.md#repeated-positions-and-the-metric-estimate)
with upper-price references \(u_i=\max U_i\), and
\(\lambda_i=u_i-w_i/2\) at marked steps and \(u_i\)
elsewhere. At least half of the marked width is retained
as endpoints in one parity of
\(\sum_{k<i}u_k+a_i+e_i\), where \(a_i\le P\)
is the connector and \(0\le e_i\le u_i\) the approach
offset. At each retained step put \(\lceil w_i/2\rceil\)
consecutive integer sites starting at
\(\lfloor\sum_{k<i}\lambda_k\rfloor\). These are distinct
since \(\lambda_i\ge1+w_i/2\), giving \(n\ge cW/4\)
sites in \([0,m]\).

For rank separation \(r\ge C'(1+T+P)\) with C' large,
the two sites belong to different steps i,j.
The sum of marked widths strictly between those steps
is at least \(r-2T\). All those movements are available,
including any marked steps omitted from the endpoint
parity. Apply §1 to them in the actual cycle test
\[
       (a_i+u_i-e_i)+\sum_{i<k<j} U_k+(a_j+e_j)
\]
with other intermediate prices fixed at maxima. This
gives every even integer in the resulting price range
apart from \(O(T)\) endpoint losses. Its center before
losses differs from the two sites' distance by at most
\(2P+6T+2\), by summing the intermediate reference
lengths and allowing rounding and the two endpoint
steps. Thus every even price within \(r/8\) of that
distance is available. Dyadic avoidance now gives (2)
from (1) with the next dyadic length above m.
