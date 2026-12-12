# A disjoint interval seen from both ends

Work in the [smallest critical graph](smallest_critical.md)
with disjoint mark sets. Use one maximal chain of pairs in
the auxiliary graph of the [overlap proof](overlap_run.md).
All prefix data below are physical, and boundary resources
can be omitted.

Take two consecutive disjoint pairs, with interval \(X\)
omitting the edges within each pair and extra components
assigned to a pair. Suppose at the input pair from the
left and the output pair from the right **both incoming
\(I\) values are at least one**. These estimates do not
consume \(X\). For example they hold with three or more
marks at each end and only disjoint intervals, using the
[strict weighted ends](weighted_strict.md). Indeed its
local proof in this setting uses just the two-contact
estimates, square and octagon exclusion and the sibling
tests. Those tests still compare with the larger graph
\(H\). Likewise [interior transport](core_budget.md#the-cost-of-one-step)
uses the two- and three-contact estimates in the ambient
graph \(Y\), valid since each smaller connected comparison
obtained by stripping leaves has maximum at least twice
the minimum plus two. No claim of these incoming bounds
is made at an arbitrary two-mark end.

Use the notation \(A,M\) of the
[matching proof](unprotected_matching.md). Write \(R_a\)
for the longest crossing starting from \(a\) and avoiding
the other input \(b\), and \(S_c\) for the longest
crossing ending at \(c\) avoiding the other output \(d\).
In these local comparisons \(d\) is a port name. Use \(D\)
for the distance between the terminals of \(Y\).

**Necessary conditions.** Choose \(a,c\) at which the
respective unrestricted incoming maxima are attained.
Then
\[
  M+L_{ac}\le2A,\qquad \ell=L_{ac},\qquad
  A-\ell\ge3,\qquad R_a+S_c\le2A.                         \tag{1}
\]
These conditions together with the individual length bounds
below are impossible.

## Using the two independent clean paths

On each side we must have \(H_0\le-1\). Otherwise
the [step estimate](core_budget.md#the-cost-of-one-step)
gives \(O'\ge2\) on extending through this disjoint
interval. Joining with the opposite \(I\ge1\) would
give \(2(2D+1-2D)\ge3\). Hence both incoming
\(\Phi\) values are at least one.

Subtract the incoming short sum \(Z_L,Z_R\) at each side
from its own long lengths. Let \(h,k\) be the resulting
unrestricted maxima, so the clean maxima at both inputs
are at least \(1-h\) after normalization, and at both
outputs at least \(1-k\). We have \(2D\le Z_L+Z_R+A\) by a
short matching. Thus the total of the two normalized
prefixes and any crossing compatible with them is at most
\(A+1\) by the terminal maximum \(2D+1\).

Use a proper crossing for unrestricted prefixes at \(a,c\).
Use any unrestricted crossing with clean prefixes at both
ends. Use a crossing avoiding \(b\) when only the prefix
to \(a\) is unrestricted, and similarly with \(c,d\).
Each concatenation meets a prefix only at the specified
end since one of the two paths at each join is clean.
We get
\[
 L_{ac}\le A+1-h-k,\quad M\le A-1+h+k,\qquad
 R_a\le A+k-h,\quad S_c\le A+h-k.
\]
Thus \(M+\ell\le2A\).
Finally [the prescribed-input estimate](unprotected_plus_two.md)
gives \(M+R_a\ge2A+2\), so \(2k-1\ge2\). In reverse
\(h\ge2\) as well, and \(A-\ell\ge h+k-1\ge3\).
This proves (1).

## If the short type is omitted

Here we still assume only 2-connectivity of the cap.
Suppose there is a chart omitting \(ac\), that is, a simple
crossing in the order \(a,d,b,c\). Write \(u,p,r,q\)
for proper minima of \(ac,bc,ad,bd\) respectively. Then
\[
      2A\ge M+\ell\ge p+r+q+u\ge2A .
\]
Thus \(u=\ell,\ p+r=u+q=A,\ M=u+2q,\ q\ge3\).
Also \(q\ge u\). A chart omitting \(bd\) gives this
by \(M\ge u+p+r\). If none exists, complementary
charts omit \(ad,bc\), so \(q\ge\max(p,r)\) by the
same comparison, and again \(q\ge u\).

Every traversal in the given order uses exactly \(r,q,p\)
edges on the three legs. Crucially, the individual incoming
bounds give
\[
                M-S_c\ge2k-1\ge3,\qquad
                M-R_a\ge2h-1\ge3 .                       \tag{2}
\]
We will shorten such a traversal by at most two while
bypassing one of the two interior ports.

Let \(T\) be the union of all proper \(ac\) paths,
a block chain in \(X-\{b,d\}\). Every such path has
length \(u\), so each vertex has a well-defined level
given by its distance from \(a\) there. Indeed a shorter
prefix would shorten an \(ac\) path by concatenation
and loop erasure. Levels on adjacent vertices differ by
at most one. Every component \(W\) off \(T\) in
\(X-\{b,d\}\) has at most one attachment to \(T\).
It has at least two exterior neighbors by 2-connectivity.
Call it mixed if it sees all of \(b,d\) and some \(v\)
of \(T\).

Fix one traversal \(a,d,b,c\). No leg can traverse a
component having only two contacts, since its transit can
be varied independently by the spread bound. The same
holds for any nonempty connected set of nonports with
exactly two outside neighbors, whenever the traversal
uses that set. It must enter and leave through distinct
contacts and cannot return. Thus the first leg follows
\(T\) to some \(v\) and reaches \(d\) either directly
or through a mixed component there. The last leg, read
from \(c\), has the reflected description at \(w\).
The two approaches in \(T\) are disjoint. The two legs
cannot use the same component.

### Rerouting through a mixed component

In a mixed component \(W\) at \(v\), take the union of
the \(v,b\) paths with nonempty interior in \(W\).
Every neighbor of \(v\) or \(b\) in \(W\) belongs to
this chain by connectivity of \(W\). Any remaining part
attaches to the chain in a single site and must see \(d\).
Its two contacts forbid use by a tight traversal, as above.
In particular, whenever a traversal in the indicated order
uses an edge from \(d\) into \(W\), its neighbor \(y\)
there lies on a \(v,b\) path of the chain. If \(n\)
is the minimum \(v,d\) length internally in \(W\),
this path costs at least
\[
                            n+q-2 .                       \tag{3}
\]
Indeed use \(yd\) with each of its two parts separately.
The same argument works with \(b,d\) interchanged.

No mixed component can be unused by both outer legs.
Otherwise take **any** \(d,b\) route in it as the middle
leg, so (3) applies. Its attachment in \(T\) can be
reached either from \(a\) avoiding the approach from
\(c\), or from \(c\) avoiding the approach from \(a\).
Just go to the first hit of the two approaches starting at
the attachment, using connectivity of \(T\).
In the former case take that route from \(a\) of length
\(l\), then the path (3) to \(b\), then the fixed last
leg to \(c\). This simple path avoids \(d\), and
\(l+n\ge r\) by the corresponding proper \(ad\)
comparison. Thus \(S_c\ge r+q-2+p=M-2\). The
other case gives \(R_a\ge M-2\), both impossible by (2).

If the middle leg misses \(T\), its interior is in a
mixed component used by an outer leg. In case it is the
first leg, keep the approach from \(a\), use (3) to
\(b\), then the last leg. This again contradicts (2).
The case of the other outer leg is symmetric.

### The middle leg inside the short chain

The middle leg therefore reaches \(T\). Both its links
from \(d,b\) to \(T\) are edges. Indeed no mixed
component has an available attachment, and a component
having only two contacts is excluded. The leg cannot
leave and return to \(T\) internally. Write \(y,z\)
for its neighbors of \(d,b\) respectively, at levels
\(i,j\). Neither can be \(a\) or \(c\). Proper
paths give \(r\le i+1,\ p\le u-j+1\). Hence
\[
             u-2\ge i-j\ge p+r-u-2=q-2\ge u-2 .
\]
In particular \(q=u,\ i=u-1,\ j=1,\ p=r=u\),
and \(yc\) is an edge.

The first leg cannot reach \(d\) by a direct edge from
\(v\) in \(T\). Its level would be at least \(r-1=u-1\),
so \(vc\) would be an edge, creating the square \(v,d,y,c\).
Thus the first leg uses a mixed component. Keep its
approach in \(T\), use (3) to \(b\), then take the
middle leg in reverse up to \(y\) and finish with \(yc\).
The approach misses the middle leg, which is entirely
outside the component. This gives a simple path avoiding
\(d\), with
\[
                      S_c\ge r+q-2+q=M-2
\]
since \(q=p\). This last contradiction proves the exclusion.

## Result

The [case without an omission](critical_no_omission.md)
contradicts (1) as well. Thus **no disjoint interval between
consecutive pairs can have both incoming \(I\) values at
least one**. The estimate uses no 3-connectivity assumption.
It applies with or without rungs, provided each incoming
estimate uses only its own side and the indicated pair.
