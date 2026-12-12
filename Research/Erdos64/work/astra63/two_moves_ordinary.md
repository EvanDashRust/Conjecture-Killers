# Ordinary maxima after two bare moves

Take a triangle \(s,u,v\), the two bare moves \(uc,vd\), and a
disjoint interval \(E\) from \(c,d\) to \(x,w\). Only the two
inputs are shared with the earlier piece. Omit the resources
of both pairs from the interval, including \(cd,xw\). Use the
[interval and private-piece hypotheses](tight_chart.md)
with the present prefix in place of the bare arms. In
particular the prefix is simple with no square or octagon.
Every nonempty two-contact interior with all degrees at least
three and 2-connected completion supplies a maximum at least
twice its minimum, at least nine above its minimum, and at
least fourteen. For graphs of order at most \(N\), these bounds
follow from [the margin and block count](two_predecessors.md#getting-to-two-disjoint-pairs)
and [the ordinary bound](spare.md#replay-and-independent-checks).

For simple paths from \(s\) to an exit \(i=x,w\), use the
ordinary unrestricted maximum \(U_i\) and the ordinary minimum
and maximum \(f_i,F_i\) avoiding the other exit. Set \(Z=f_x+f_w\).

**Computer-assisted claim.** There are no exceptional prefixes
with \(O\le2\). More precisely
\[
 \Phi=\max U+\min F-2Z\ge3,\qquad
 \Psi=U_x+U_w-2Z\ge4,\qquad
 O=\min(\Phi,\Psi-1)\ge3 .
\]
No missing terminal length is assumed.

## The short-prefix test

The prefix is 2-connected. The charts connect all four ports
and the cap is connected, so \(E\) is connected. Every component
after one interval deletion meets a surviving input, by the
[one-deletion property](critical_first_bias.md), and deletion
of any triangle vertex also leaves a connected graph.
The ports have at least two interval neighbors by the charts.
Only \(s,x,w\) can be bivalent in the prefix.

If either \(U_i\le13\), apply [the spare theorem](spare.md)
to \(s,i\) with the other exit as spare. Order seven or less
is impossible. There are at least the four ports and triangle,
and with only the ports in \(E\), their required degrees give
a square. In both remaining masks, 48641120 and 91311172,
the only bivalent with adjacent neighbors is respectively
2 and 0, in the numbering of the table. In both cases one
of those neighbors is vertex 7 of degree four. This is
impossible since \(s\) has two adjacent cubic neighbors.
Thus \(U_x,U_w\ge14\).

## Normalization and traversal bounds

Choose \(x\) minimizing \(F_i\). In \(E\) let \(a,b\) be
the shortest lengths from either input to \(x,w\) respectively,
avoiding the other exit. Write \(a+k\) for the maximum to
\(x\) under that restriction. Let \(M_x,M_w\) be the
unrestricted maxima from either input in \(E\), and
\(M=\max(M_x,M_w)\). These paths may visit the other input.
Each has approaches of lengths two and three from \(s\),
both avoiding that other input. All simple prefix paths are
obtained in this way since returning to the triangle from
the interval would exhaust both inputs. Hence
\[
 f_x=a+2,\quad f_w=b+2,\quad F_x=a+k+3,\quad
 U_i=M_i+3,\quad M_i\ge11 .
\]
In particular \(k\) measures spread within \(E\), with
\(F_x-f_x=k+1\) in the prefix.
The two exterior \(c,d\) paths have lengths three and four,
so \(E\) has **no \(c,d\) path of length four or five**.

The [charts](chart_ports.md) give both traversal orders
\(x,d,w,c\) and \(w,c,x,d\) after naming the inputs.
Thus \(M_x\ge a+2b\) and \(M_w\ge 2a+b\). If \(\Psi\le3\)
then \(M_x+M_w\le 2(a+b)+5\), forcing \(a+b\le5\) and
\(M_x+M_w\le15\), impossible. Suppose \(\Phi\le2\). Then
\[
 11\le M\le m=a+2b+4-k,\qquad
 1\le a\le b+4-k,\qquad 0\le k\le4.                    \tag{1}
\]
Every traversal in either order \(x,d,w,c\) or \(x,c,w,d\)
has total excess at most \(4-k\) over the three floors
\(a,b,b\).

## Small clean spread

We show \(b\le k+1\) for \(0\le k\le2\).
Let \(H\) be the [chain of all \(c,d\) paths](two_bare_moves.md#the-two-small-spreads)
in \(E-w\), which contains \(x\) by the second chart.
Every component outside this chain in \(E-w\) has a single
attachment and sees \(w\). A contact from a chain site to
\(w\) is an edge or a passage through such a component.
Whenever a contact can occur on one of the traversals
starting at \(x\) above, it is direct. Otherwise varying that
passage would change the traversal length by at least nine,
contradicting (1). In particular any contact at either input
is direct, since it can replace its channel incident to \(w\).

If no path from \(x\) in \(H\) visits both inputs, there are
two leaf interiors missing \(x\), each with one input. Indeed
a single block allows a path through both by a fan, and so
does a leaf containing \(x\) off its junction by a fan through
its input and then continuing along the chain.
Every contact in either leaf interior is usable by the
[two-leaf construction](fork_disjoint.md#two-leaves-away-from-x).
Each leaf has such a contact by the one-deletion property
in \(E\) at its junction. A bridge therefore gives \(b=1\).
In a nonbridge all internal bivalents off the input and
junction see \(w\), and junction-to-input spread is at most
\(k\) by a fixed approach from \(x\). By the
[width-three list](apex_width_three.md), spread zero is
impossible, spread one gives a triangle, and spread two
gives A or C. The input is respectively within one or two
edges of a neighbor of \(w\), giving \(b\le k+1\).

### A visit to both inputs

Suppose a path from \(x\) in \(H\) visits both inputs.
The two visits differ by at least two since \(cd\) is absent,
so \(k=2\). On **every** such path the leg between inputs
is the same \(c,h,d\) up to reversal, by square exclusion.
If \(H\) has multiple blocks, the near input and \(x\)
lie in the same leaf interior. The far leaf must be a
bridge, since the approach through the near input to the
far junction uses at least one edge after that input,
and every route in the far leaf can follow it. Its input
has a contact by interval degree, so \(b=1\).

Now \(H\) is 2-connected. We give the
[rigid-branch argument](two_bare_moves.md#when-a-path-visits-both-inputs)
with the present excess bound. In \(H-h\), every path from
\(x\) to either input avoids the other and costs exactly \(a\),
since one can extend by two via \(h\). There is a meeting site
\(r\), possibly \(x\), with the inputs in distinct components
\(C,D\) of \(H-\{h,r\}\) and \(x\) in neither. Indeed in
the block tree of \(H-h\) a meeting block with three distinct
attachment sites would have fixed lengths from the first
site to each of the other two, by independent extension.
A fan gives a path from the first through the other two in
each order, forcing each fixed length to exceed the other.
Neither input can be the meeting site since visits are
excluded in \(H-h\).

Both branches from \(r\) to the inputs in \(H-h\) have
the same fixed length, by a common prefix to \(r\) from
\(x\). This length is at least two by square exclusion
through \(h\). Only \(c\) in \(C\) sees \(h\). Otherwise
go from \(x\) to \(d\) in \(H-h\), then via \(h\) and
that additional neighbor to \(c\) within \(C\), giving a
longer inter-input leg. Likewise only \(d\) in \(D\) sees
\(h\). Thus each branch with \(r\) restored is a chain of
blocks to its input, since only the ends have exits in the
2-connected graph \(H\). Each of \(C,D\) has a contact
to \(w\), as otherwise its rigid branch would be an ordinary
two-contact piece contradicting spread nine.

All these contacts are direct. If \(h\) has a neighbor in
\(H\) other than \(c,d\), reach \(h\) from \(x\) avoiding
\(C,D\) by connectivity outside these branches in \(H-h\).
Go to \(d\), then within \(D\) to any contact there,
through \(w\) by this and any contact in \(C\), and on to
\(c\) within \(C\). Otherwise \(h\) itself has a contact
by degree. Reach \(d\) via \(r,D\), go to \(h\) and use
its contact to \(w\), then any contact in \(C\) to finish
at \(c\). Exchange the inputs to test any contact in \(D\).
These are traversals with excess at most two by (1).
Hence every internal bivalent of a nonbridge branch block
off its chain ends sees \(w\) directly. By the
[rigid-block lemma](rigid_routes.md) no such block exists.
The branch is a path, and the first internal site after
its input sees \(w\) by degree. Thus \(b\le2\), as required.

## Larger spreads and finite verification

For \(k=3\), the [least-traversal proof](bare_ordinary_chart.md#the-chart-of-least-length)
gives \(b\le9\). For \(k=4\), the [rigid traversal proof](tight_chart.md#a-uniform-bound-on-the-second-scale)
gives \(b\le10\). In detail, use just the large-\(b\)
parts of those arguments with the present parameters.
Their bounds on the three segments and on all ears use
the crossing inequalities (1), the floors \(a,b,b\),
the clean ceiling \(a+k\) at \(x\), and the interval and
private-piece hypotheses. At \(k=3\) a shortest traversal
of the prescribed order allows at most one increase under
a same-segment substitution. At \(k=4\) every such traversal
is rigid. Neither argument uses the cycle restrictions
from any particular exterior \(c,d\) path, the lower bound
\(m\ge13\) of the earlier setting, or an adjustment for
missing lengths.

Run with Python 3 and assertions enabled, and g++ supporting
C++17 for the second command.

~~~sh
set -e
python3 -B check_two_moves_ordinary.py > /tmp/two64
diff -u two_moves_ordinary.txt /tmp/two64
python3 -B check_two_moves_ordinary.py --audit > /tmp/two64audit
diff -u two_moves_ordinary.txt /tmp/two64audit
~~~

The [search](check_two_moves_ordinary.py) uses (1), with
\(b\) ranging from one through the respective upper bounds
\(1,2,3,9,10\) for \(k=0,1,2,3,4\).
Start with \(x,d,w,c\), distributing up to \(4-k\) extra
edges among its three segments of floors \(a,b,b\), with
at most \(k\) extra in the first. Discard starts where the
last two segments total four or five. Use the
[tight chart coverage proof](tight_chart.md#finite-verification)
with exactly the same degree rule and growth by edges,
two-foot ears and tripods. The only change to the physical
tests is that the forbidden \(c,d\) lengths are four and
five. Every new such path costs a positive ear length plus
at most four old edges, so the corresponding jump test
needs only four old edges.

The optional audit checks each queried pair independently
by actual insertion in [the C++ path checker](tight_physical.cpp),
replacing its bare exterior by the triangle and moves in
the temporary build. Testing cycles at \(u\) catches every
cycle using the exterior. The search halts with an error
at any degree-complete graph. The [log](two_moves_ordinary.txt)
records 285 starts, 3,907 states and 532,810 pair queries.
No degree-complete graph occurred, completing the proof.
