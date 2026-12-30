# Short prefixes in one residue class

30 December 2026 UTC. A graph-theoretic calculation for the
[through-core application](narrow_decorations.md). All lengths
are unweighted, and all paths are simple. The modulus is a
positive integer H.

## A nonbridge block

In a finite simple 2-connected graph of circumference c, between
any two different vertices, every attained path length residue
modulo H has a representative of length at most \((2H-1)c\).

Take a shortest path P with that residue. When P has at most one
edge there is nothing to prove. Use the
[greedy vine](vine_triples.md#a-vine-and-the-path-intervals-it-omits).
Recall its construction in P coordinates \(0,\ldots,d\).
Choose a bypass from zero with furthest endpoint \(y_1\).
After a bypass \([x_i,y_i]\), if \(y_i<d\), choose a bypass
with left endpoint strictly before \(y_i\) whose right endpoint
is furthest possible. A path avoiding the one site \(y_i\)
supplies a bypass strictly straddling it. The right endpoints
therefore strictly increase. The left endpoints strictly increase
as well and \(y_i\le x_{i+2}\) whenever these indices exist.
The bypass interiors are disjoint by maximality of the right ends.
The bypasses have total length at most c, since together with
the intervening gaps they lie on the simple cycle of the vine.
For a single bypass use its cycle with P.

Let a bypass have positive saving if shorter than its P span.
There are at most \(H-1\) such bypasses in either index parity.
Indeed the closed spans in one parity overlap at most at their
endpoints. Thus all their substitutions are independent, even
when consecutive ones share an endpoint. Among H positive
savings some nonempty consecutive group sums to zero modulo H
by the partial sums including zero. Performing just these
substitutions contradicts the shortest choice in its residue.

The bypass spans cover every edge of P. A positive-saving span
has length at most c since it closes with its bypass. All other
spans together cost at most the total length of the bypasses,
at most c. Consequently \(d\le(2H-1)c\) as claimed.

## A through network

Let R be a connected finite simple graph with two distinct poles
x,y and every vertex on a through path. Suppose D bounds all
x,y path lengths. Given a prefix path from x to an interior site
z in \(R-y\), there is an x,z path in \(R-y\) of the same length
modulo H with length at most
\[
                              4HD .                             \tag{1}
\]
The original prefix has length at most \(4D^2\).

Consider the chain of blocks from x to z in \(R-y\), including
bridges. Fix any x,y through path containing z. Its initial
portion to z passes through these blocks in order. In each such
block take the first and **last** sites visited by the whole
through path, which can extend past z in the last block. They
are distinct. Let \(p_i\) be their maximum transit length there.
These transits substitute independently in the chosen through
path, so \(\sum p_i\le D\). Every nonbridge block in the chain
has circumference \(c_i\le2p_i\), by two disjoint approaches
from the two selected sites to distinct sites on a longest
cycle, followed by its longer arc. Approaches can be trivial.

The supplied prefix too traverses these same blocks. In each
nonbridge block use the first result on its actual prefix ends,
which need not be the two sites used to define \(p_i\). Use
every bridge unchanged. This gives (1) by concatenation and the
block tree. The original length bound follows in the same way
from the vine estimate \(c_i^2\) for every simple path in a
nonbridge block and \(\sum p_i^2\le D^2\).

No degree assumption, dyadic exclusion or exactness of R was
needed. In particular the procedure does not assert that every
simple prefix costs at most D.

## Prescribing the saving up to one short step

There is a decreasing sequence of genuine prefix lengths from
the original length to at most \(4HD\), making only changes
divisible by H and each of size at most \(2HD\). Indeed if the
current length exceeds \(4HD\), then in some nonbridge block its
section exceeds \((2H-1)c_i\). Otherwise the preceding sum
would already give the bound. The vine argument in that block
therefore produces H positive bypass savings in one parity.
Use the partial-sum test on just the first H, each of size at
most \(c_i\le2D\). This gives one shortening of the required
size, and the procedure can be repeated on the new simple
prefix. It terminates by strict decrease. In particular any
target saving up to the original length minus \(4HD\) can be
met or exceeded with overshoot at most \(2HD\), preserving the
residue. All replacements stay in \(R-y\).
