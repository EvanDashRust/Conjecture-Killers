# A multi-scale obstruction at every late node on almost every plain ray

31 December 2026 UTC. Use actual [plain binary trees](plain_palette.md#1-pure-binary-splits) of ordinary bodies strictly below the one-defect order N. At a fork both children are single ordinary raws reached through two unit leads each. Each root terminal price is at most p. Stop at any full depth h. In this note h can be much smaller than p, so a bound on gaps that is only \(o(p)\) would not suffice. The goal is to extract a new large child **under** the plain tree. This does not yet bound the height by a fixed power of p.

## 1. Simultaneous finite test

Select a leaf by fair binary choices. At each depth \(j\le h\), let \(A_j\) be the terminal menu of the chosen node. A price a there also belongs to the root menu in the form \(x=2j+a\). For an integer interval I of root coordinates, let
\[
  R(I,j)=\#\{0\le i<j:(I+I-4i)\cap\{4,8,16,\ldots\}\ne\varnothing\}.
\]
Then for any integer \(s\ge1\),
\[
  \Pr\left(\exists j,I:\ I\subseteq 2j+A_j,\ R(I,j)\ge s\right)
                                  \ \le\ p^2 2^{-s}.             \tag{1}
\]
Indeed for fixed I, shifted menus are nested down every ray. At each tested i at most one child can still carry this whole interval. Otherwise use the two required entries on the two different branches, including their actual leads, giving the power in that parent's cycle. Thus retaining I to the first s tests costs at least s prescribed binary choices, possibly with the allowed child depending on the previous choices. Union over the intervals of \([1,p]\). This is [the earlier pattern test](costly_row_reflection.md#5-forced-positions-at-several-scales-with-a-bounded-description) with both entries free anywhere in I and with no cost for choosing the time j.

Take a ray off the exceptional event. Write \(I=2j+[a,b]\) for an interval there, of width \(w=b-a\).

* If \(j\ge16s\) and \(w\ge4s\), then **\(b-2a<-j\)**. Indeed otherwise take the least power \(D\ge 2a+j/2\). Then \(D<4a+j\le 2b+3j\). In \([0,4j]\cap[D-2b,D-2a]\) there are at least s positive multiples of four. The length of the intersection is at least \(\min(4j,2w,j/2,j)\). Each such multiple is \(4(j-i)\) at a tested level i.
* More strongly at the low end, if \(b\le V\) and \(V\ge 4\), then
\[
 \left\lfloor\frac w2\right\rfloor
  \#\{Q: Q\text{ a power of two},\ 2V\le Q\le 2j\}<s .         \tag{2}
\]
Indeed the range of distances \(j-i\) for target \(2Q\) is
\[
                   [(Q-b)/2,(Q-a)/2] .
\]
It lies in \((0,j]\), contains at least \(\lfloor w/2\rfloor\) integers and is disjoint from the ranges for the other indicated powers. Every test concerns two prices inside the one interval. The paid branch direction is required at every indicated level although the two prices can be chosen differently at every power.

For \(s=\lceil5\log_2(2p)\rceil\) this holds simultaneously at all depths off an event of probability \(O(p^{-3})\). In particular \(E(A_j)\le 4s\) at \(j\ge16s\), since narrow intervals have excess at most their width. For any fixed \(\epsilon>0\), one sufficiently long **fixed** run in \([1,j p^{-\epsilon}]\) would violate (2) for all large p. The required run width can be taken to be \(40+40\lceil1/\epsilon\rceil\).

## 2. Applying signed access

For all sufficiently large p take the same good ray. Take any \(j\ge p^{1-1/100000}\) and let Y be its node. In its opening one may forbid **one** whole slot g, leaving the rest unchanged. The following alternative holds, with absolute constant J. For the numerical bounds set \(P=20p\),
\[
 S=P^{1/10000},\qquad T=\lfloor P/S^2\rfloor,\qquad U=P/S^{1/2}.
\]
In the allowed part either

1. there is an immediate raw term of maximum **above T**, or
2. every slot has maximum at most J. At a rigid node the entire logical order is then bounded by an absolute constant.

The same alternative holds with no forbidden slot. Note that the first alternative requires a single raw, not merely a large sum of smaller terms in series.

To see this fix \(\epsilon=1/100000\) in §1 and let w be the indicated fixed run width. Choose J so that every slot of maximum greater than J carries that run by [fixed consecutive runs](cheap_consecutive_prices.md#2-input-at-any-location). Suppose every allowed raw has maximum at most T but some allowed slot exceeds J. At a rigid opening a logical terminal path visits that slot. Indeed the 3-connected skeleton remains 2-connected upon deleting g, so the marker and designated slot lie on a common cycle. The allowed test has at most four damaged stars. All its terminal prices occur in \(A_j\), so its signed excess is at most \(4s=O(T)\). Apply [signed marked access](signed_marker.md) in its second setting. We obtain a path of at most U logical steps through a slot of maximum above J. At a parallel node just take that branch.

For clarity let V be the sum of actual maxima of the immediate raw terms of this path, n their count. The joins and bare edges cost at most \(n+U\). By [the charged margin](bare_count_prices.md#1-statement-and-charging-convention) each term of extrema d,b has \(b-2d\ge2+c b\). All have unit differences and positive absolute linear excess cardinality. [Uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) at cap T gives a genuine interval with excess at least \(cV-U-O(T)\). If the interpolated interval would be empty, the summed diameter is \(O(T)\), so \(V=O(T)\) already by the margin. Thus the bound of §1 gives \(V=O(U)\). The whole traversal at maxima costs \(O(U)\), including every join. With our exponents this is below \(j p^{-\epsilon}\) eventually. Using the designated slot's run and any fixed prices elsewhere now contradicts (2).

For the order conclusion, at the rigid node mark the damaged sites and use [marked slot loss](marked_slot_loss.md) at cutoff J on the remaining graph. Unmarked sites retain their full R stars, with all actual slots there present. The three-neighbor condition follows from 3-connectivity before deletion.

## 3. At the bottom a second large slot is compulsory, except opposite a unit

At a fixed depth j, the chance that a specified even price a occurs is at most
\[
                         O((1+a)/j).
\]
Indeed for each dyadic D with \(2a<D\le2a+4j\), the distance \((D-2a)/4\) gives a forced binary choice, as in §1 with a singleton. For specified odd prices a,b of different residues modulo four the same bound with \(1+a+b\) in the numerator follows by using their sum. Use as event the presence of both, without requiring the interval between them. At least \(\log_2(j/(1+a+b))-O(1)\) powers give different tests. Union over prices through L shows that, with probability at least \(1-O((1+L)^3/j)\), **every** price through L is odd and in the same residue class modulo four, allowing no such price at all.

Take \(j=h\ge p^{1-1/100000}\) and \(L=\lfloor p^{1/4}\rfloor\). Outside a vanishing fraction of the actual nodes at depth h the following holds.

* In a rigid opening there are at least two **different slots** each containing a raw of maximum above T.
* At a parallel opening every alternative is a direct unit or contains such a raw. At most one can be a unit. Thus **every** remaining depth-h body has a further large raw, without a minimum-size assumption on that body.

For the parallel case remove the other slot. If the surviving one has no such raw it is bounded by §2. Any nonunit alternative contains a genuine raw with two consecutive lengths, violating the fixed-depth test.

For the rigid case suppose all large raws are confined to one slot g, allowing none. Remove g as in §2. Every remaining slot is bounded, as is the logical order. All logical edges of \(R-e-g\) are on routes between the two marker ends s,t since \(R-g\) is 2-connected. A nonbare edge there again gives two consecutive prices through a raw, now on a bounded-cost complete route. So \(R-e-g\) is actually bare. It is connected and not a tree, since \(|E(R)|\ge3|V(R)|/2\) and \(|V(R)|\ge4\). Its blocks are on the s,t chain and there is at least one nonbridge block. Apart from its two chain vertices such a block has at most two bivalents, since only ends of g besides s,t lost any R incidence and any chain articulation of the block is an entrance or exit. It is physically square-free. Apply [the fixed-pair step](fixed_two_spare_step.md) and extend through the other blocks. This gives two prices differing by one or two, impossible at the fixed depth.

The exception count at this fixed depth is \(O(p^{-3}+(1+L)^3/h)\). This is a statement about the overwhelming majority, with no assertion about a particular exceptional ray. It does not license continuing through a multi-term serial slot as if it were a plain step. A fixed ceiling on the first generation of child prices is therefore impossible under the displayed height hypothesis. The large children need not be the first ones on any second rooted tree, and no uniform height bound of that order is concluded.

[Integer checks](check_fork_exposure.txt) test the forced levels and the short bare deletion case on finite graphs. The arguments use written comparison and marked-region inputs, not a machine proof of those inputs.
