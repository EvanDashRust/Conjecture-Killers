# Pass 602 addendum — The remaining same-label obstruction is genuinely arithmetic

31 December 2026 UTC. A countercontrol to overly general versions of the two-arm conclusion in [Pass 602](Pass-602.md). This is not a counterexample to Erdős–Gyárfás: the graph below has many vertices of degree two.

For \(c=2^{3k}=8^k\), \(k\ge1\), define the actual integer menu
\[
        A_c=\{a:1\le a<c,\ a\equiv0\text{ or }3\pmod7\}
                    \ \cup\ \{c\}.
\]
Its minimum is 3, maximum c, maximum gap at most four, difference gcd one (for example \(3,7,c\) or \(3,7,10\)), cardinality at least \(2(c-1)/7\), and both parities occur. Its signed surplus \(c-6\) is asymptotically the entire maximum; it even has an exact power option \(c\). But its longest consecutive interval has width at most one (between \(c-1\) and c), apart from the trivial small endpoints. It is not an example of a wide activation.

For every positive multiple s of seven with \(s<2c\),
\[
                         (A_c+A_c+s)\cap\{2^j:j\ge2\}
                                     =\varnothing .             \tag{1}
\]
Indeed powers modulo seven are 1,2,4. If both chosen prices are below c, their residues sum to 0,3,6, which excludes every power. If one equals c and one is smaller, their sum including s is strictly between c and \(4c\), so its only possible power is \(2c\); its residue is 1 or 4 instead of the required 2. If both equal c, their sum shifted by s lies strictly between \(2c\) and \(4c\). This proves (1). In particular even arbitrarily many eligible exact connector lengths with one common small odd spacing do not suffice when the menus are only known to be dense, have small gaps, have negligible minima, have gcd one, and offer a real power.

There is a simple physical realization. Take a path with \(1+\lfloor(c-1)/7\rfloor\) stations separated by seven unit edges. At every station put one private family of internally disjoint paths to a common actual hub z, with one path of each length in \(A_c\). All open interiors are distinct, also across stations. This graph is finite, simple and connected since every listed length is at least three. A simple cycle either stays in one arm family or visits the common hub and uses two different stations and their intervening path. In the first case it combines two different menu prices; two regular prices avoid power residues, while one c and one regular price sum strictly between c and \(2c\). The option c cannot be used twice inside a single family in a simple cycle. In the second case apply (1). The graph is dyadic-free. It is a real shared-label obstruction with a growing number of stations and many price options, not only a list of numerical sets, but its full-star condition fails at the degree-two vertices of the long strands.

Thus a proof of the remaining concentrated-label case cannot rely only on abstract cardinality, maximum gaps, minimum-to-maximum ratio, presence of a power, gcd one, and the existence of connectors on a fixed congruence lattice. It needs extra simultaneous ordinary-body structure, a wide interval, or a physical connector construction that breaks this particular residue obstruction. This explains why the hypotheses in the regular-activated bank test were substantive and cannot be discarded.
