# Pass 257 addendum — Reservation and triple indexing

Two further Lean modules compile with standard axioms only. A fresh dependency-cone replay will be included in the next full pass.

* `eventually_uniform_signed_bank_reserved` retains the original per-module reservoir label bound below 4L^20, leaving the source's reserved terminal and auxiliary reservoir labels available.
* `eventually_serial_budget` establishes the joint thin-set budget 900D² + 20D³·(2(H+1)+2) ≤ L^40 and connector length bound 6H+2 ≤ 2D for all sufficiently large sizes.
* `blockIndex_injective` makes the triple groups physically distinct, across and within blocks; `triple_block_sum` assigns slot i from module 3b+i and proves the signed total is +2 from the verified common key.

[Sources and compile receipt](Lean257-Addendum/). The route assembly still needs global wiring, length filling, and terminal parity closure. No unrestricted proof.
