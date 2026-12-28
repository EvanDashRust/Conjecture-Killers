# A single active member is sufficient on a four-cut through the marker

Let X be any ordinary body below the one-defect minimum N, with simple three-connected restored rigid skeleton R and one marker e between the two bivalent roots s,t. All other directions stand for full private real slots. Choose **any** cut of the opened skeleton \(R-e\) of size three. Thus the corresponding cut of R has size four when it also uses e, and three when it misses e. Either placement is allowed. Fix any one of these three real slots f with an interval
\[
                            [a,2a+c],\qquad c\ge1 .
\]
There need not be another active slot, nor any nontrivial three-cut of R. As usual, assume every other real slot of this cut is bare or has an interval of positive excess. The proof tests cycles only and needs no assumption about the absence of a power hit in the terminal spectrum.

For either of the other crossing slots g choose a qualifying interval, or take \([1,1]\) on a bare slot. Let \(w_i\) denote interval width. In each of the two physical shores retain exactly its internal real slots. A turn for g joins the two contacts of f,g there and may visit any other contacts. At a coincidence use the trivial turn of price zero.

**Claim.** For some g, in some nontrivial turn for g of distance d, two consecutive prices satisfy
\[
                       z\le2d,\qquad z'-z\ge w_f+w_g+2 .
\]
If g is nonbare the result holds for that g itself. When e crosses, one may require \(z<2d\) for the assertion with some g. The [cubic star version](three_direction_gap.md) gives still sharper thresholds at a singleton. All hypotheses hold for the immediate actual cuts at a least weak failure.

## Local bounds and the full exterior

Both opened shores are connected. Indeed the opened skeleton is 2-connected, so every component on a disconnected shore would require at least two crossing slots. Let j count marker ends in a shore, so the values on the two shores are either \(1,1\) or \(0,2\). The actual turn endpoints, when distinct, consume their two corresponding incidences without charge in [site deficit](site_deficit.md). The remaining unit for the third crossing plus the j marker incidences bound the deficit by \(1+j\). Hence every turn has gain, meaning maximum M minus twice its own minimum d, at least
\[
              b_0=0,\quad b_1=-2,\quad b_2=-3 ,
\]
also valid for trivial turns.

If the stated gaps are absent, add the two turns separately to the two crossing intervals, through their first prices reaching \(\min(M,2d+1)\). On a \(1,1\) cut the threshold \(\min(M,2d)\) suffices instead. The intervals concatenate by independent lifts, and each absorbed turn pays at least its true gain capped at one (zero with the second threshold). Every interval of simple cycle prices has excess at most minus three. Two nonbare crossing slots already give a contradiction, since the sum of the two turn gains is at least minus four.

Thus suppose both other slots g,h are bare and neither has a gap as claimed. On a \(1,1\) cut the two gains for each pair must both be negative, since \(c-1\ge0\) and each gain is at least minus two. On a \(0,2\) cut we must have \(c=1\) and the gains are exactly \(0,-3\) in that order. The choice of threshold ensures that these are statements on the **actual** gains; in particular both full turn menus have been absorbed in every test.

Write \(d_g^A,d_g^B\) for the two shore distances for g. Its simple cycle interval begins at \(a+1+d_g^A+d_g^B\) and has excess minus three or minus four. Therefore
\[
                     a+d_g^A+d_g^B \text{ is a power.}                \tag{1}
\]
This follows because the integer gap from the preceding power to the interval start is positive and strictly less than half its signed cost. The same applies to h.

## Two alternative targets on a shore

Write x,y,z for the respective contacts of f,g,h on one shore. We claim that the greater of the two turn distances is at most \(3/2\) times the lesser. A coincidence \(y=z\) is harmless. On a \(1,1\) cut both turns had negative gain and hence \(x\ne y,z\); likewise on the side with two old marker ends of a \(0,2\) cut. On the side with none, a nonsingleton has three different cut contacts, by the usual three-edge-cut argument in R. For detail, a two-site shore would have at least four edges out. A larger shore with at most two contact sites is disconnected from the other shore on deleting those contacts. A singleton gives both distances zero.

In the remaining case all three sites x,y,z are distinct. There is a simple x,y path through z. Otherwise z belongs to a component U off the physical x,y block chain with just one attachment w on the chain. This U contains z and at least one marker incidence. Here is the verification that no purely virtual degree has been used.

* If w is an anchor, assume U has no marker incidence. Its original anchors include z. All their neighbors in R outside that set are among w and the opposite contact of h. Indeed the only other two cut edges have their contacts x,y on the chain, and no omitted marker is incident to this set. Every retained real slot joins its anchors by a path missing all other anchors. At least one of x,y survives deletion of those two possible outside neighbors. This contradicts three-connectivity.
* If w is internal to a real slot, at most one logical internal edge can cross from the anchors of U to the other anchors on this shore, namely that slot. Without a marker incidence the only edge leaving on the original cut is h. This would violate the three-edge connectivity of R.

Thus U consumes two or more units among the tokens for h and the j marker ends. Retain the shore minus U. Only w can have lost degree on the remainder, and its new deficit charge is at most one because it still lies on the x,y block chain. The total charge therefore drops to at most j, without altering any x,y paths. On the side \(j=0\) U was impossible outright. With \(j=1\) the new gain is at least zero, and with \(j=2\) it is at least minus two. Both contradict the necessary gains. This proves the desired path through z, and the reverse path through y follows identically.

With distances \(d_y\le d_z\), all gains are nonpositive and so
\[
                   2d_y\ge M_y\ge d_z+d(y,z)\ge2d_z-d_y .
\]
This proves the claim.

## A one-slot omission now contradicts both tests

The ratio bound on both shores shows that the two powers in (1) coincide. Thus \(d_g^A+d_g^B=d_h^A+d_h^B=d_0\). In \(X-f\), between the two f contacts, every path uses exactly one of g,h. They are the only remaining crossing edges, both bare. All combinations of the associated two shore turns are possible. Its minimum is \(1+d_0\), whereas its maximum is at most \(1+2d_0-3=2d_0-2\). Indeed the sum of the two gains for either pair is at most minus three.

But the turn between the two f contacts in \(X-f\) pays only the two old marker units. By site deficit its maximum is at least \(2(1+d_0)-2=2d_0\). This contradiction proves the claim.

The same basic interval test on a cut with **two** real slots, necessarily using e in R as well, needs no power comparison: both shores have charge at most one for the relevant turn, with gain at least zero. It does not follow that the gap found in either version is a gap in an ordinary two-terminal body.


Run `python -B check_direction_gaps.py` and compare [the receipt](check_direction_gaps.txt). The script tests the numerical exceptional rows and interval arithmetic. It does not prove the lifting or contact arguments.
