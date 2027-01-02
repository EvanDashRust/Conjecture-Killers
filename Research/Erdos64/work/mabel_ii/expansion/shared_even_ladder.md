# A dense mixed chain at one open loss

2 January 2027 UTC. [The chain theorem](shared_leviathan_dense.md) pays the total price of all actual excursions. Its local owner hypotheses alone cannot give a vanishing number of incident Q labels at growing cutoff, even at just one open low site. The example also quantifies why the full receiver stars outside that owner matter.

## 1. Graph and prices

Let \(t\ge2\). Use an actual path Q with integer sites \(-1,0,1,\ldots,2t\) and a disjoint path \(x_0,x_1,\ldots,x_{2t}\). Add exactly these incidences between the two paths.
\[
           x_0\sim -1,0,\qquad x_{2i-1},x_{2i}\sim 2i
                                  \quad(1\le i\le t).
\]
All ordinary sites on the x path have degree three except \(x_{2t}\), of degree two. The connected owner off Q is a chain of ordinary bridges. Including its true labels, its order is \(3t+3\). The actual receiver has order \(4t+3\). Use whichever instances satisfy the numerical order guards, for example \(3t+3<N\). As elsewhere these are order parameters, with no assertion about how large a genuine finite minimum can be.

Proper passages between distinct labels use exactly two incidences and the x path between their feet, allowing the same foot. At \(-1,0\) the sole price is two. At \(-1\) or 0 paired with \(2i\) the prices are \(2i+1,2i+2\). At \(2i,2j\) with \(1\le i<j\le t\) the prices are
\[
                          2(j-i)+1,\quad 2(j-i)+2,\quad 2(j-i)+3 .
\]
Thus \(p_{xy}\le(5/3)d_{xy}\) for every different pair. Each price is at least the actual Q separation. By decomposing any path between Q sites at its successive visits to Q, Q is geodesic. Its length is \(d=2t+1\), while \(P=2t+2\) and \(k=t+2\).

Every simple cycle has exactly two incidences between the two paths. Indeed, the incidence order by one track is the same as the order by the other, allowing ties broken by the other coordinate. Were a cycle to use at least four incidences, its disjoint portions on each track would pair the selected incidences consecutively in that order, beginning with the first two. A tie uses the common site as a trivial portion since a cycle uses it just once. Pairing the first two on both tracks closes a proper part of the circuit, impossible. This proves the assertion.

At each positive label the two incidences with this same endpoint give a triangle. All other cycle prices are precisely the proper prices plus their respective Q separations. They are three at \(-1,0\), of the forms \(4i+2,4i+3\) at \(-1,2i\), of the forms \(4i+1,4i+2\) at \(0,2i\), and of the forms \(4(j-i)+1,4(j-i)+2,4(j-i)+3\) at two positive labels. All are nonzero modulo four.

In fact at every nontrivial split of the labels a crossing maximum is at least t. Take the pair \(-1,2t\) if separated, and otherwise a label on the opposite side from them, whose separation from one of these extremes is at least t. Thus even a cutoff on the **least maximum over contact splits** well below d retains every incidence to this owner. It meets a positive fraction of Q. The receiver itself has a low site at each odd positive Q coordinate below \(2t\). Its Q endpoints are also low. The example leaves open a stronger conclusion using low counts on the entire receiver or the presence of an exterior interval bank.

## 2. A tight restriction on monotone direct incidences

Suppose an ordinary path of length m has only direct incidences to a shortest path Q, with their orders on the two paths compatible as above. Without changing the graph discard extra incidences from consideration until there are exactly two at each ordinary end and one at each ordinary internal site, if all the ordinary sites are full. Write \(y_i\) for the position on Q at a selected incidence at ordinary coordinate i, with multiplicity for the two end sites. The \(m+3\) integers \(i+y_i\) are strictly increasing in incidence order. Their span is at most \(2m+2\), because the extreme Q separation is at most \(m+2\) via the ordinary path. No difference two is possible, since two such incidences give a four-cycle using just the two indicated track portions.

But an integer interval of \(2m+3\) consecutive sites supports at most \(m+2\) numbers with no difference two. Its parity classes have sizes \(m+1\) and \(m+2\), and one may use at most half of each rounded up. Thus at least one ordinary loss is unavoidable for monotone direct attachments. The graph in §1 attains exactly one. No such monotonicity follows for arbitrary block chains.

[Check](shared_even_check.py) and [receipt](shared_even_check.txt) enumerate all simple cycles and proper prices for the first instances, with the contact split values tested independently.
