# Pass 952 — Leviathan: exact first-high dyadic phase and narrow-window transport

Pass950 descended into one actual high owner but estimated its new raw minimum by a range. A sharper invariant is the *adjusted* price, after its actual inherited exterior shift. We can preserve the first high adjusted price exactly, and even the entire sufficiently narrow first high window as a union of spectra of actual, smaller, full-star owners. This prevents spurious phase drift caused by repeatedly renormalizing pair shifts. It does not assume different owner excursions coexist.

## 1. Fixed reference bank and true adjusted prices

Retain one reference interval [l,u] and allow an actual opposite-color exterior bank [l+e,u+e] for each actual pair, where L<=e<=U_s (integer shift bounds; U_s is not the ordinary body). A price p with such a bank has adjusted offer pi=p+e. These are actual cycle intervals [pi+l,pi+u], not artificial paths. Each chosen bank is individually realized off the ordinary body. Multiple banks per pair are also permissible if each is actual.

For a fixed dyadic T>=4 put

    A0=T-u-1, B0=T-l+1,
    a=A0-L, b=B0-U_s.

All actual adjusted offers are <=A0 or >=B0. Suppose there are low and high offers and b>3a+2. Every actual proper transverse physical price is <=a or >=b: a low adjusted price has physical p<=a, while a high adjusted one has p>=b. Since b>a, the low adjusted witnesses are precisely the low physical witnesses, even with different bank choices on one pair. The induced low hull F is therefore closed to high transverse paths by Pass915 (using threshold a, not requiring a itself attained). All actual opposite-color two-fans through F have combined physical cost <=a.

Let pi* be the least actual high adjusted offer. Every nonempty outside excursion of any old transverse path between distinct hull contacts has physical price q satisfying

    q >= pi* - U_s - a.

Indeed lift this one excursion by its opposite-color disjoint low approaches of cost c<=a. The associated original cross bank gives shift e<=U_s. The lifted actual path visits a site outside F, so its adjusted offer must be high, namely q+c+e>=pi*. This works for every excursion independently.

## 2. Preserve the absolute high phase; an entire narrow window

Fix Delta>=0 such that

    pi* > Delta + 2U_s + 2a - L.                 (1)

A parent adjusted offer pi in [pi*,pi*+Delta] has physical length p<=pi*+Delta-L. It must leave F by low-closure. If it had two or more nonempty outside excursions, their combined physical length would be at least 2(pi*-U_s-a)>pi*+Delta-L by (1). Thus it has exactly one actual excursion, with ordinary interior in one actual component Z outside F. Its two outer flanks are actual disjoint paths wholly in F, going to the original opposite-color labels. Let q be the excursion price and c_* the actual combined flank length. Use the original bank of this very offer, shifted by c_*. The new adjusted shift is

    e_*'=e+c_*=pi-q,
    L <= e_*' <= U_s+a+Delta.

The original flanks need not cost <=a, so the bound is on the adjusted shift, NOT their bare cost. Every other crossing pair of a chosen child cut can use the generic two-fan shifts in [L,U_s+a]. Keep all actual contacts and the old colors of original labels. Color ordinary contacts to separate the selected excursion ends. This is possible even when both ends are old labels, because then they are the original opposite-color ends. Every child's proper cross path with any of these inherited banks lifts to an old actual high adjusted offer; no shift can produce a spurious low offer. The selected excursion realizes pi exactly. In particular when Delta=0, the child minimum ADJUSTED offer is exactly pi*, at original reference [l,u], in strict smaller ordinary rank and with no additional low-site damage. Its actual raw minimum may occur at a different pair.

We can retain all inherited shift variants from paths in the narrow window, one at a time, since each is an independently valid actual exterior family. For a single owner take the family of legitimate cuts separating each selected pair, and for every such cut keep the inherited variants for its crossing pairs. It is important not to require all excursion pairs to be separated by one common cut. Every resulting variant is a pair of real disjoint outer flanks, possibly from different witnesses, but no two exterior choices are used together. Conversely every proper path with one of these banks lifts into the original high spectrum, for precisely the same reason. Hence

    old adjusted offers intersect [pi*,pi*+Delta]
       =
    UNION over these actual owner/cut tests of
       (child adjusted offers intersect [pi*,pi*+Delta]).

The equality includes the generic shifts; all of them lift to actual old offers and the transport of each old narrow-window offer is explicit. Thus if several consecutive high prices are known, we do not lose them under descent into the family of smaller physical bodies, though we may not attribute all of them to one owner. At Delta=0 (1) follows from b>3a+2 whenever U_s-L<=a+2.

When the first-high minimizer is transported, the next dyadic relevant to its shifted interval is at least 2T because pi*+l>=T+1. This is exact phase alignment at the same reference bank. No claim is made that the wide-gap guard survives that next scale, or that one can iterate it an unbounded number of times at fixed W.

## 3. Sharp adversarial control for the 3a low closure

For every integer a>=5 with neither a nor a-1 a power of two, take an actual path Q from s to t of length 3a-4 and add the two chords s--Q[2a-3] and Q[a-1]--t. The exact s,t prices are a,a,a,3a-4, and the three low paths cover every vertex of Q. Its only simple cycle lengths are 2a-2 (two cycles) and 2a (one cycle), neither dyadic. (The path-plus-two-edges graph has cycle rank two, giving exactly these three nonzero cycle-space elements, each one simple.) Hence even genuine dyadic avoidance alone does not improve the low-hull isolation threshold below coefficient 3 asymptotically: infinitely many such a exist. The example has many bivalent ordinary sites, and does not satisfy the true minimum or exterior-bank hypotheses. Improving the closure coefficient requires genuine additional structural information, not merely a sharper estimate of the existing midpoint proof.

The control and initial phase idea came from a companion independent review; this pass checks the exact shift bound and strengthens it to a full narrow-window equality.

## 4. Status

The exact phase transfer and window equality are finite physical results using actual cross banks and no new Mabel estimate. The low-hull sharp example rules out a purely dyadic-free improvement to the closure coefficient. In the next comparable-width or unbounded-ratio stage one still needs genuinely new physical incompatibility; none is inferred from the phase transport alone. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass952.js) and [receipt](check_pass952.txt) enumerate actual adjusted offers and their transported physical windows across chain and many-contact owner fixtures, as well as the sharp family of actual dyadic-free graphs.
