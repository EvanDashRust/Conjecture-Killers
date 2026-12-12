# The prescribed-input gain for a 2-connected cap

Use a physical disjoint interval \(X\), with input pair
\(a,b\) and output pair \(c,d\). Suppose \(ab,cd\) are
absent, \(X\) has no square, \(J=X+ab+cd\) is
2-connected and the only separators of size at most two
meeting all crossings are the two interfaces. For the
branch comparison below, require that each connected set avoiding
all ports with just two external contacts in \(J\) supplies
a transit of maximum length at least twice its minimum minus
one and strictly larger than its minimum. In a [least narrow graph](core_detour.md) this holds
whenever the internal vertices retain degree at least three.
Keep the component with the edges from it to its contacts.
Completion by the contact edge is 2-connected by the
one-deletion test in \(J\). Strip the at most two leaf
ends and apply leastness as in the arm estimate there.

Use the notation of the [prescribed-input proof](input_transition.md).
In particular \(M_{ij}\) is the unrestricted maximum,
\(R_{ij}\) avoids just the other input, and \(A\) is the
smaller matching sum of proper minima. For either prescribed
input, say \(a\), we still have
\[
    \max\{\max_k M_{kc}+R_{ad},\ \max_k M_{kd}+R_{ac}\}
                    \ge 2A+1 .
\]

## The trimmed chain

By [complementary charts](chart_ports.md), relabel the
outputs so that \(a,d,b,c\) and \(b,c,a,d\) occur as
simple traversals. Write
\[
 u=d_{ac},\quad r=d_{ad},\quad p=d_{bc},\quad q=d_{bd}.
\]
The two traversals give
\[
                 M_{ac}\ge r+q+p,\qquad M_{bd}\ge p+u+r.
\]
Assume failure of the claim. As \(u+q+p+r\ge2A\), we get
\[
                 r\le R_{ad}\le u,\qquad u\le R_{ac}\le q .
                                                               \tag{1}
\]
Thus no simple \(a,d\) path in \(X-b\) uses \(c\).

Keep the union \(H\) of the \(c,d\) paths in \(X-b\).
It contains \(a\) by the second traversal, and is a chain
of blocks from \(c\) to \(d\). Indeed \(J-b\) is connected
and the edge \(cd\) can be replaced by the displayed
\(c,a,d\) path. Thus \(X-b\) is connected. The block
chain between its two ends contains exactly the indicated
paths, since in a nonbridge block every edge lies on a path
between its two chain ends. Every component outside the chain
has a unique attachment \(h\) on it and also sees \(b\),
since otherwise deleting \(h\) disconnects \(J\).

Call an edge \(hb\) or a transit through one such component
a contact at \(h\). Its minimum \(k\) and maximum \(T\)
satisfy \(1+T-2k\ge0\), with \(T>k\) whenever it is not
an edge. A simple path ending at or passing through \(b\)
from a chain vertex may use a contact. All interiors used
by contacts at distinct sites are disjoint.

The first block \(C\) at \(c\) has a junction \(v\)
with the remaining blocks and \(a\notin C-v\).
Otherwise a two-fan from \(c\) to \(a,d\) in a single
block, or to \(a,v\) in the first block, gives the forbidden
\(a,d\) path through \(c\). A bridge cannot contain three
distinct sites. The traversal \(b,c,a,d\) gives a contact
at some \(h\in C-v\), since its \(c,a\) portion uses \(v\).

## Recovering the loss at a contact

Put \(t\) equal to the maximum length of an \(a,v\) path
in \(H\), zero when \(a=v\). Follow it by a \(v,c\)
path through \(h\) in \(C\). The latter costs at least
\(1+p-k\), because the part from \(h\) to \(c\) could
follow the short contact. Conversely use a long contact from
\(b\), then go through \(h,c,v\) in this order, and from
\(v\) through \(a\) to \(d\) along the block chain. The
two local orders follow from two-fans, allowing \(h=c\).
The \(b,c\) channel costs at least \(p+T-k\) by varying
the contact alone. All remaining channels are proper. Hence
\[
 \begin{aligned}
 R_{ac}&\ge t+1+p-k,\\
 M_{bd}&\ge p+T-k+u+r,\\
 R_{ac}+M_{bd}&\ge 2(p+r)+(u-r)+t+1+T-2k .
 \end{aligned}
\]
Failure forces \(v=a\), \(p+r=A\), \(u=r=R_{ad}\).
Then the first chart comparison forces \(q=p\), and
**every** traversal \(a,d,b,c\) is tight in all three
channels.

Let \(D\) be the last block at \(d\) with junction \(y\).
Its interior \(D-y\) also has a contact, by the traversal
\(a,d,b,c\) since \(a,d\) uses \(y\). Choose one such
contact at \(j\), and one in \(C-a\) at \(h\). Use the
chain from \(a\) to \(y\), a path \(y,d,j\) in \(D\),
then the two contacts through \(b\) and a path from \(h\)
to \(c\) in \(C-a\). This is a simple \(a,d,b,c\)
traversal, allowing \(j=d\) and \(h=c\). Tightness excludes
any variation of either contact. They are therefore edges.

Now a \(y,d\) path through \(j\) costs at least \(q\)
by replacing its prefix to \(j\) with \(bj\). Hence
\[
           q+\operatorname{dist}_H(a,y)\le R_{ad}
              =r=u\le R_{ac}\le q .
\]
Thus \(y=a\) and all four proper minima and the two clean
maxima agree. On the \(a,d\) path through \(j\) we must
have \(aj\), since a longer prefix would give strict
inequality. The same argument on an \(a,c\) path through
\(h\) forces \(ah\). This gives the square \(a,j,b,h,a\),
a contradiction.

## Two applications

Use \(\Phi,\Psi,I,O\) from [the transport proof](full_transport.md).
As usual \(Z'\le Z+A\). Taking the prescribed input to
maximize \(U\) gives \(\Psi'\ge\Phi+1\), as in the
[original consequence](input_transition.md#consequence-for-a-separator-chain).

If \(\max U=\max F\), apply the same result in reverse,
prescribing the output that minimizes \(F'\). The route
avoiding the other output extends a clean prefix to a clean
output path there. The unrestricted route starts at the
**other** input and can extend the other clean prefix.
The sum of the two clean prefix lengths is
\(\max U+\min F\), so \(\Phi'\ge\Phi+1\).
Also the complementary charts give an unrestricted matching
of total length at least \(3A\), hence by extending the
two clean prefixes \(\Psi'\ge\Phi+A\ge\Phi+2\).
Therefore \(O'\ge I\) in this case.
