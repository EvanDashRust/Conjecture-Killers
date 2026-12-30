# A negative progression from a family with arbitrary end orders

30 December 2026 UTC. This is a physical cycle test for
two-edge rungs whose extra attachment is a **bare edge**.
It dispenses with a reserved terminal change and permits
the common label on the other side of a protected step.
The reversal of the progression is important: its upper
end is close to the old rail price **for every placement
of the opposite rail piece**.

## 1. The test

Take a physical rail, or a bounded number of such pieces
of one rail separated by protected steps. Their total
length is \(O(m)\). In a simple dyadic-free graph below
the one-defect minimum take a matching of contacts
\(x_i,t_i\) at physical separation at least
\(D=2^{(\log_2 m)^a}\), \(0<a<1\) fixed. One may
also use logical separation on a rail with nonbare
steps at \(O(m^{1-\xi})\) positions, cutting there.
Each record consists of an interior vertex \(u_i\)
with genuine unit edges to \(x_i,t_i\) and to a
specified \(h_i\) in a set H of at most \(m/U\)
actual sites. The starts and ends and the internal
vertices are all distinct across records, and miss H.
The open vertices lie off the rail. The names in H
may repeat and may lie on the rail. Require
\[
                   (\log D)^2=o(\log U),\qquad U=m^{o(1)} .
\]

Then there are fewer than
\[
                     m/F,\qquad F=2^{(\log_2 D)^{1/10^8}}
\]
records eventually. One may include any additional
fixed-power-small number of sites in H.

Use [the paid bin argument](paid_five_windows.md#2-primary-positions-and-dense-bin-pairs)
for the two-step case, taking \(B=\lfloor D/8\rfloor\).
The pricing on the third edge is irrelevant to that
argument, and no label matching or mate is needed.
Require the x and t positions in each color of bin
to agree even modulo sixteen. There are still
\(\Omega(m/(BF_1))\) disjoint pairs of bins with
multiplicity at least \(B/F_1^{2000}\), where
\(F_1=2^{(\log_2 D)^{1/10^5}}\).


We may take the total number of sites at breaks
to be \(O(m^{1-\xi})\), and all the following
horizontal work uses only intact pieces. In
particular an occupied H contact can be treated
as another break in the tested spans. For the choice
of U the number of positions within D of those
extra breaks or of protected cuts is negligible.

## 2. Signed changes on one selected side and on both

Consider a family of disjoint matched bin pairs
bearing the [five-rung pattern](five_rung_windows.md#1-a-four-port-calculation),
including its exchanges and reflections. Mark all
five contacts of one pattern per pair. Every full
rung price is two. At either pairing row of the
four-port table the possible savings relative to
the straight rails are strictly positive multiples
of four. Indeed the omitted gaps on each track have
lengths divisible by sixteen, with at least one
such gap per track. The count of added rungs is
two or four. The difference gcd of these savings
is **exactly four**, by the signed identity there.

On each pair name one bin active and the other
passive, as follows. For some two rung indices
the distances between their contacts on the
two rails differ. Otherwise the two ordered
metric sets would be isometric by the contact
matching, which on a line would force monotonicity.
Take the side of the larger distance as active.
Then on just the active rail we can use the straight
passage or **any** two-rung detour through the
passive side. All savings are multiples of four.
The chosen pair gives a strictly positive saving
of at least twelve. The entire menu of changes,
with both signs allowed, has difference gcd
four: some triple occurs in corresponding order
on the two tracks by the five-site subsequence
bound, and the three gains give \(2p=4\).
In both versions the diameter is at most \(10B\).
Put a potential marker at one active contact
per pair, with its price-two access to H.

Here is the preparation when many such pairs
are present. Suppose there are at least \(m/B^2\)
disjoint pairs. Cut the rail into pieces of
\(W=\lfloor\sqrt U\rfloor\) consecutive sites
or fewer, separately at every original break.
Discard pairs whose active or passive bin meets
a piece boundary or whose bin is in a piece
containing an H site. Each boundary costs at
most two pairs. Affected pieces cost at most
\(O((|H|+1+m^{1-\xi})W)\) positions beyond
the \(O(m/W)\) boundaries, negligible since
\(U\gg B^c\) for every fixed c. Color pieces
red or blue independently. Keep a pair if its
active bin is red and its passive bin is either
in the same piece or blue. We retain a fixed
fraction by expectation.

There are at least \(\Omega(m/(WB^2))\)
red pieces each with at least \(W/(100B^2)\)
markers, using that the total length is \(O(m)\)
and each piece has at most W sites. The numerical
100 may be increased by an absolute factor
depending on the rail length bound. A surviving
piece may have been shortened by an end. Active
bins tested in one red piece and their entire
passive bins are private against all the other
red tests, since every bin occurs in one pair
only. This remains true for arbitrary orders
of the two occurrences.


## 3. A progression starting near the straight path

In a retained piece, keep one position residue
modulo four of its markers. Let
\(z_1<\cdots<z_s\) be the resulting coordinates.
Between i and j we can use every intermediate
active bin. An intermediate passive bin is
either wholly inside their span or entirely
outside. It cannot contain an endpoint because
the original bins were disjoint.

Use only the two endpoint accesses and the portion
of rail between the markers, initially straight.
Every intermediate pair can now be treated as
follows.

* If the passive bin lies outside, the one-side
  layout in §2 is available, since the passive
  sites are unused.
* If the passive bin lies inside, both original
  bin stretches still occur in the passage before
  that pair is tested. Choose whichever of the
  two pairing rows keeps the passage connected.
  For this purpose close the passage temporarily
  by a formal link. At most one pairing would
  disconnect it. The link is removed immediately
  and has no price in the comparison.

These rules can be used on **any ordered list**
of previously unused intermediate pairs. Every
new substitution retains the other unused bins
and the previous layout choices with their fixed
pairings. Thus one may vary the price options
of every row already installed even after
further rows have been installed.

For \(j-i\ge C_0 B^2\) we claim all the
prices
\[
            z_j-z_i+4-4v,\qquad
           C_1 B^2\le v\le(j-i)/4,\quad v\in\mathbb Z          \tag{1}
\]
are genuinely available, for sufficiently large
absolute constants \(C_1,C_0\) with \(C_0>10C_1\).
Use \(10^5 B\) intermediate pairs first. Divide
their signed savings by four and translate each
minimum to zero. They have gcd one, diameter
at most \(10B\), and summed excess cardinality
at least \(10^5 B\). By [uneven interpolation](uneven_sumsets.md)
the actual sum of their **signed** savings
in these units contains an integer interval of
width at least \(100B\), located within
\([-10^6 B^2,10^6 B^2]\). Any negative savings
in these first pairs are permitted. Install
the remaining pairs one by one, at each step
choosing a gain in savings between 1 and \(10B\)
in these units, by §2. At each stage a translate
of that whole first interval remains available.
Successive translates overlap. The count of
remaining pairs proves (1), for example with
\(C_1=2\cdot10^6\) and \(C_0=10^8\).
This argument does not independently toggle the
straight pairing at a previously installed
two-bin module.

## 4. The power choice

Enclose the coordinates of the s markers in a
dyadic interval of length at most \(2W\).
We have \(s\ge cW/B^2\) for a fixed \(c>0\).
There is a dyadic parent of length
\(2R\in[W^{1/3},W^{2/3}]\) with at least
\(cR/(4B^2)\) markers whose distribution on
\(2^{\lceil 8\log_2 B\rceil}\) equal children
has total variation at most \(1/1024\) from
uniform. Indeed at any failed level a fixed
fraction of the marks lies in high-count cells
with this discrepancy. The entropy increase
is bounded below by a constant, as in
[the donor sweep](ordered_donor_turns.md#6-choosing-the-turns-without-a-price-regularity-assumption).
The total budget is \(O(\log B)\), whereas
there are \(\Omega(\log W/\log B)\gg\log B\)
successive levels. Here use all markers in
the piece, not an arbitrarily spaced sample
after choosing R.

Put e equal to the child length. Pair a child
in the first quarter of the parent with its
translate by \(R+2e\). Some pair is occupied
since empty children account for at most
\(1/1024\) of the parent. Choose markers i,j
in those children. Then
\[
                   R+e<z_j-z_i<R+3e ,
                 \qquad j-i\gtrsim R/B^2 .
\]
The rank bound follows from the full children
strictly between, covering at least one third
of the parent, by discrepancy. Since
\(e\asymp R/B^8\), \(e\gg B^2\), and all
coordinates have the same residue modulo four,
(1) includes the dyadic R. If the labels coincide
this gives a true cycle. Otherwise the openings
across the red pieces have disjoint interiors
off H, including the omitted passive portions
actually used in the tests. By
[fixed-power projection](direct_split.md#two-elementary-counts)
their count is \(O(|H|\log m)\), while the
number of pieces is at least
\(\Omega(m/(WB^2))\). This is impossible.

## 5. The monotone alternative

There are therefore fewer than \(m/B^2\)
matched bin pairs with a five-pattern. Discard
these and apply the
[ordered selection](paid_five_windows.md#4-an-ordered-bank-at-the-original-prices)
to the others. The exact same two-turn argument
there applies with \(p=2\) and **both slot
prices equal to one**. For clarity use \(D\)
there for the original contact separation,
and M for the angular parent length in §6
of that note. Aim at \(M/16\) instead of
\(2Q_i\); in the choice of the required horizontal
price put
\[
      W'=M/16-a_i-a_j-C_e-\tau_k+\tau_i,
                        \qquad a_i=a_j=1.
\]
The same second finish changes the residue by
two modulo four, and \(W'\) lies in the
stated interior range. The two turns and
actual middle corrections realize \(M/16\).
The number of openings again exceeds
\(O(|H|\log m)\), as the bins avoid H and
each block uses private contacts. This proves
the exclusion without an adjustable slot to a
label or a terminal path width test.
