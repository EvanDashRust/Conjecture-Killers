# Linear price scale for the abstract two-lead fan

29 December 2026 UTC. This strengthens the [abstract fan construction](no_raw_fan.md) under a sparse singleton test. It supplies numerical menus only. It does not assert that any menu is realized by an ordinary graph.

Let \(n\ge3,\ B\ge n+4\) be integers. Choose any fixed positive integer C and fixed \(\epsilon>0\). Write
\[
             d_{ij}=4+|i-j| .
\]
There exist positive integer menus \(P_i,\ 1\le i\le n\), with maxima at most \(O_{C,\epsilon}(n+B)\), such that the following tests hold for all \(0\le t\le B\).

* \(P_i+t\) contains a dyadic for every \(t\le C\) and every t within C of a power of two.
* \(P_i+P_j+t\) contains a dyadic unless \(i\ne j,\ t=d_{ij}\), in which case it contains none.
* Any sum of at least three menus, allowing repetitions, contains a dyadic after shifting by t.

Also, writing \(p_i=\max P_i\), the sets have a consecutive pair, cardinality at least \((1/2-\epsilon)p_i\), and \(p_i-2\min P_i\ge (1-\epsilon)p_i\). No menu has even a raw interval \([a,2a]\). The omitted singleton shifts are important to the linear price scale. In particular this is not the full singleton table of the preceding note.

## The pair table at just one additional power

Let K be the least power strictly greater than \(2C+4\). Put
\[
   w=2048(n+B+K+C+10),\quad R=\text{least power at least }8w,
                   \quad Q=32R .
\]
Start all menus with
\[
                   [R-2,11R/8]\ \cup\ [2R-2,19R/8].
\]
This hits the pair tests at shifts through four by using \(2R\), and all the tests of at least three terms. Indeed at k terms, the \(k+1\) available intervals have width at least \(3kR/8\) and their starting points are spaced by R. For \(k\ge3\) they fill the range \([k(R-2),19kR/8]\), which still spans a dyadic after adding t. At two terms the three ranges shifted by \(d_{ij}\) lie strictly between consecutive powers for \(i\ne j\).

Take two independent families of fair bits \(X_r,Y_r\) for the integer arguments below. In menu i include
\[
\begin{array}{ll}
         3Q/8+x &\text{if } X_{x-i}=Y_{x+i}=0,\\
         5Q/8-4-y &\text{if } X_{y-i}=Y_{y+i}=1,
\end{array}
       \qquad 1\le x,y\le w .
\]
The only possible dyadic hit with the two new bands at a shift through B uses one of each and sums to Q after the shift. Mixing one new number and an earlier one cannot hit since the smaller number plus the shift is less than \(Q/8-w-4\). At indices i and j respectively the required equation is
\[
                              y-x=t-4 .
\]
At \(t=d_{ij}\) a shared argument in one of the bit families makes this impossible in either order.

Fix a required pair shift \(t>4\), excluding \(d_{ij}\) if the labels differ. There are at least \(w-B\) possible x, with y then fixed. The four tested bits are distinct as indexed by family and argument, because \(t-4\ne\pm(i-j)\). The success probability is \(1/16\). For another choice \(x'\ne x\) to share any bit it must have
\[
              x'-x\in\{\pm(t-4+i-j),\,\pm(t-4-i+j)\}.
\]
Thus a greedy selection gives \((w-B)/5\) or more mutually independent trials. Over all the required pairs and offsets the failure probability is at most
\[
                    n^2(B+1)(15/16)^{(w-B)/5}<1 .
\]
Fix successful bits. This argument also covers \(i=j\) for \(t>4\). Deterministically one could search over the finite bit assignments and test the resulting exact table.

## The singleton shifts

Take \(4K+7K\) additional powers, each 32 times the preceding one, starting with \(32Q\). Use one of the first \(4K\) for each residue of i modulo \(4K\), and one of the other \(7K\) for each residue modulo \(7K\).

* For the first assigned power T in menu i include \(T-t\) for every \(0\le t\le K+C,\ t\le B\).
* For its second assigned power T include \(T-t\) for \(0\le t\le B\) with \(|D-t|\le C\) for some power \(D\ge K\).

This supplies every singleton shift in the statement. In a same-power pair the only possible unwanted hit at \(d_{ij}\) requires \(d_{ij}=t_i+t_j\). For a first-type power, distinct indices sharing the power are at distance at least \(4K\), too large. For a second-type power, equality would give
\[
                    |i-j|=D_i+D_j+e,\qquad |e|\le 2C+4<K.
\]
The left side is a multiple of \(7K\). Reduction modulo K gives \(e=0\), but no sum of two powers of two is divisible by seven, since the possible residues are \(1,2,4\). For two different power levels the earlier number is at least \(R-2>B\) and at most \(T/32\), so at the required shift the sum is strictly between T and \(2T\).

## A high-density interval

Write \(T_*\) for the largest power just used. Choose S a larger power at a fixed sufficiently large ratio to \(T_*\) depending on \(\epsilon\). Give every menu the additional interval
\[
                          [S,2S-4T_*] .
\]
At a forbidden shift, with any earlier term the result lies strictly between S and \(2S\), and with two last-interval terms it lies strictly between \(2S\) and \(4S\). The interval alone gives the required cardinality. The minimum is \(R-2\), giving the claimed extremal margin. All the displayed ranges are separated, each individually of upper endpoint less than twice its lower. The gap between different ranges is at least two. No raw menu can have the interval in the statement. The number of power levels used depends on C alone, and the linear price estimate follows.
