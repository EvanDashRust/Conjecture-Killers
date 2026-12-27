# An alternative ending after the mixed four-exit test

This replaces everything after the four ordinary exits have been classified
in chorded_hexagons.md. It needs no last-pair preference, path reversal,
five-direct test, switched-socket table for the opposite exit, or large
physical table for the final alternatives. It uses the original four-exit
tests, the old odd-return gap rules, and the blocked-R facts of the new
proof. The supplementary checker check_chorded_end.py obtains the few needed
properties of the old 888 rows and three small exact path menus.

## Four classes before any path optimization tie-break

Write the path as before, with \(v\) its H endpoint, \(w=x_1\) and
\(x_2\) both H. This holds for every maximum complete path by the mixed
and pure four-exit tests. There are at least two internal H turns.
Use \(v\)'s four ordinary sockets \(1,2,4,5\). A record below is
\((i,f,t_i)\), exactly as in the main proof. Let \(I\) consist of the
ages at least two with an odd **pure H** single return to \(v\).
A mixed return is not assigned a sign.

Here are the properties of the four classes, allowing reflection at \(v\).

* **Far, 52 pure rows.** All four returns are odd, at ages
  \(\ell,\ell+1,\ell+2,\ell+3\) for odd \(\ell\ge3\). In particular
  the first six older sites are H. The age \(\ell\) contact uses
  socket 5 there, from a socket of distance one at \(v\) if
  \(\ell=3\bmod4\), and of distance two if \(\ell=1\bmod4\).
* **Z, 822 pure rows.** Here \(t_1=2,\ t_2=1\), the first five older
  sites are H, and \(x_2\)'s socket 3 is used from a socket of distance
  two at \(v\). Two members of \(I\) differ by one or two. Any
  additional contact at \(w\) is at its socket 3.
* **A, 12 pure rows and every mixed row.** Here \(t_1=1,\ t_2=2\).
  Keep just the links from \(v\) at 1 and 4 to \(w\) at 4 and 3,
  respectively, and from \(v\) at 5 to \(x_2\) at 1 or 5.
  In the mixed case the unretained landing is mixed with \(k\le5\).
* **B, two pure rows.** These are exactly B(1) of the main proof.
  Here \(t_1=2,\ t_2=1,\ t_3=1\), and \(I\) includes 3 and 4.
  The four contacts in order are
  \((3,3,1),(2,4,1),(1,5,2),(4,3,2)\).

The numerical properties of the pure rows are tested by classify in
check_chorded_end.py. They lift from the compressed age range. Parity
and residues modulo four are fixed, and no gap of one or two can have
been created by the shift, since its two sides remain at least 22
apart. The first two old H turns and all indicated small contacts are
unchanged. In A the omitted ordinary seam does not occupy the alternative
socket at \(w\), either by the pure table or because the mixed landing
is older than \(x_2\).

## The alternative

Use the seam at \(2t_1\) of \(w\), in place of the seam at zero to
\(v\). This alternative socket is free of the specified path and fan
incidences in each class. It cannot go to \(v\). Such a seam would enter
socket 3 of \(v\). In Far or Z, use a pure odd return of age at least
three and replace the seam between \(w\) and \(v\). The angle at \(w\)
is unchanged and the angle at \(v\) changes from \(d\) to \(3-d\).
That gives an even ordinary pure single at age at least three, which
hits by the loopless calculation. For A use the parallel pair at
\(v\)'s sockets 1 and 3 and \(w\)'s sockets 4 and 2. Both distances are
two. For B use \(v\)'s 3 and 4 against \(w\)'s 4 and 5, both distances
one.

If the alternative goes to a fresh H, it gives another maximum complete
path with the same \(t_1\). For a fresh R, any fresh normal continuation
to H, including the discarded \(v\), would give a maximum complete path
whose endpoint has an R predecessor. This is already excluded. The
phase-zero blocked-R result thus applies at the first fresh R. Its
farther return reaches an age at least two. Use that return, with the
normal turn at the fresh R.

If the alternative is an odd old **pure** return to age \(j\ge2\),
its comparison to each odd pure return of \(v\) requires
\(|i-j|\in\{0,3,9\}\) for \(i\in I\). If it goes to a fresh H with a
pure odd ordinary return at \(j\ge2\), the corresponding set is
\(\{0,2,8\}\). In both cases all the old sites used in the comparison
are H. These are precisely the loopless joint tests with branching turn
two at \(w\). The old alternate is necessarily odd for \(j\ge3\) if
pure. Its sole even miss at two is \(t_1=1\) and socket 3 at \(x_2\).

## Far

The mixed single-return assertion in the original penultimate check gives \(k\le5\).
This rules out a direct mixed alternative because the first six older
sites are H. The same initial six exclude a mixed A row at a new H
endpoint. Therefore a new H has some pure odd ordinary return at age
at least two, using the old unfiltered four-exit calculation. A fresh
H is impossible by parity of the gaps to consecutive ages in \(I\).
An old odd pure return is impossible modulo three by those same ages.

If the alternative goes to a fresh R, use the phase-zero blocked table.
Both returns have \(k\le5\) so neither can pass through or land on an
old R. Thus the far one goes to \(x_2\) at socket 3 and \(t_1=2\).
Use the circuit through \(v,w\), the fresh R, \(x_2,\ldots,x_\ell\),
and back to \(v\). Its turns at \(v,w,x_2,x_\ell\) are
\(d,2,2,1\), where \(d\) is one or two according to the age rule above.
The \(\ell-3\) other H turns form whole pairs. If \(d=1\) the H slack
is \(2+(\ell-3)/2\). If \(d=2\) it is \(-1+(\ell-3)/2\), nonnegative
since then \(\ell\ge5\). An r at the fresh R fills the interval.
An a adds slack two and fills the interval from two above its minimum
through the maximum. Indeed the H prices fill their own parity and
adding increments \(0,3,4\) leaves at most the hole one. Both cases hit.

For the exceptional even digon replace the last \(x_2,w\) seam on the
path to \(v\) as in the original proof. Both older turns change order
without changing their total twos. The four consecutive odd returns
and their indicated contacts persist. The new \(t_1=2\) prevents a
second even digon, and the preceding exclusions apply unchanged.
This excludes Far on every maximum path.

## Z

An odd pure old return is impossible modulo three, and \(t_1=2\)
excludes an even digon. A fresh H could not be A because of \(t_1\).
It could not be B, since the consecutive odd returns in B cannot
both have even gaps to the same member of the original \(I\). If it
were Z it would also require socket 3 of \(x_2\), already occupied.
The numbering of \(x_2\) is unchanged.

For a fresh R with its farther return, if the landing has fewer than
five older H turns before it, no intervening site can be an R. The
blocked table forces the landing at \(x_2\) on the occupied socket 3.
Thus the remaining alternatives give a mixed circuit with at least
five H turns strictly before its old landing, counting \(w\). For a
direct mixed alternative the same lower bound follows from the first
five sites all being H.

The H turns form complete pairs and at most one extra turn, so have
slack at least one. All intervening R turns and any fresh R turn are
normal. The landing pivot costs slack at worst minus four. Replace the
portion \(w,x_2\) by \(w,v,x_2\) using \(v\)'s incoming seam and its
specified seam to socket 3 of \(x_2\). This replaces angles 2,1 by
2,2,2. The minimum and maximum both increase by four. The inserted
site \(v\) is unused on the first circuit.

If an r, s or w turn occurs, each of the two price intervals is full.
The H contribution fills its parity and has width at least ten, so any consecutive increment fills it, and subsequent gaps
are at most four. The two intervals overlap, giving total slack at least
\(-3+4=1\). Otherwise an a occurs. The original slack is then at least
\(1+2-4=-1\). Each interval is filled from two above its minimum, as in
Far. The union contains \([L+2,U+4]\), also with slack at least minus
one. Thus Z is impossible.

## Short heads A and B

A fresh H endpoint must now have the same type, since \(t_1\) is
unchanged. Under the reflection \(f\mapsto 2t_1-f\) this demands a
second use of the same socket of \(w\), namely 4 in A or 5 in B.

For an old landing, or the farther return from a fresh R, the following
tiny physical menus suffice. For A keep \(v,w,x_2\) and the indicated
links. For B keep \(v,w,x_2,x_3\) and the links among them. Take simple
paths inside these sites from the alternative socket at \(w\) to the
older path socket of the last retained site. Include **one seam** in
their price.

| Head | Start and finish | Available prices |
|---|---|---|
| A | \(w:2,\ x_2:2\) | \(\{5\}\cup[7,16]\) |
| B | \(w:4,\ x_3:1\) | \([7,22]\) |

For a landing back on \(x_2\) in either case, or \(x_3\) in B, instead
use the actual free landing socket on that site. The checker verifies
all these bounded cases, including the optional normal R transit.
No change to an old R count or to a virtual endpoint is involved.

For a farther landing, complete the path through any fresh R, the old
landing pivot, and the intervening old sites. Their internal choices
are independent of the retained head. For B the old H turns outside
the head are a paired segment of slack at least minus three. The
landing costs at worst minus four. The head supplies eight, gives a
filled interval and therefore hits.

In A the remaining old H segment starts at age three, at a pair
boundary. Its slack is at least minus one. With the landing, the
remaining total slack is at least minus five. Use \([7,16]\) from
the head. This fills the interval and suffices unless the remaining
slack equals minus five. Then the old H segment has exactly one
turn of distance two and no other H turns, the landing has distance
three, and every extra R contributes r. If r occurs, use the isolated
price 5 too. Adding r fills the interval from \(5+3\) through \(16+6\)
and the total slack is sufficient. With no r take \(7+5+4=16\).
This finishes both near heads.

The verification check_chorded_end.py uses the same two supplied
modules as the original proof. It checks these short physical menus
directly on at most four marked H sites. The mixed four-exit
classification and the earlier R-blocking lemmas remain inputs.
