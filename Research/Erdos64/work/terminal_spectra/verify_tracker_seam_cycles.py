"""Check two literal cycles in the original glued tracker and the saved equal-port cap."""

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SHORE = json.loads((HERE / "six_port_barrier.json").read_text())
CAP = json.loads((HERE.parent / "physical_dichotomy" / "completion_results.json").read_text())[-1]["result"]
TRACK_EDGES = {frozenset(e["ends"]): (e["length"], e["mate"]) for e in SHORE["edges"]}
CAP_CROSSING = {frozenset(e) for e in CAP["T"]}
assert CAP["M"][0] == [20, 23]
assert CAP["color"][20] == CAP["color"][23]

WITNESSES = [
    (256, {"X1", "X2"},
     "X0 X0_1 X0_2 X0_4 X0_9 X2_9 X2_4 X2_8 X1_8 X1_4 X1_2 X1_1 X1 X2 X2_1 X2_3 X2_6 X2_12 Y0_9 Y0_4 Y0_2 Y0_1 Y0",
     [20, 10, 0, 1, 2, 24, 3, 26, 27, 4, 28, 5, 6, 7, 17, 33, 32, 16, 31, 30, 15, 29, 14, 13, 25, 12, 23]),
    (512, {"Y1", "Y2"},
     "X0 X0_1 X0_2 X0_4 X0_8 X1_9 X1_4 X1_2 X1_1 X1_3 X1_6 X1_12 Y0_8 Y0_4 Y0_2 Y0_5 Y0_11 Y1_12 Y1_6 Y1_3 Y1_1 Y1 Y2 Y2_1 Y2_3 Y2_6 Y2_12 Y0_12 Y0_6 Y0_3 Y0_1 Y0",
     [20, 10, 0, 38, 9, 19, 18, 8, 34, 7, 6, 5, 15, 29, 14, 4, 27, 26, 3, 24, 2, 1, 11, 22, 23])]

for target, root, text, cap in WITNESSES:
    track = text.split()
    assert track[0] == "X0" and track[-1] == "Y0" and len(set(track)) == len(track)
    assert cap[0] == 20 and cap[-1] == 23 and len(set(cap)) == len(cap)
    length, used = 0, []
    for u, v in zip(track, track[1:]):
        w, mate = TRACK_EDGES[frozenset((u, v))]
        length += w
        if mate:
            used.append({u, v})
    assert used == [root]
    assert all(frozenset((u, v)) in CAP_CROSSING for u, v in zip(cap, cap[1:]))
    assert length + len(cap)-1 + 2 == target
    print("C"+str(target), "tracker", length, "cap", len(cap)-1, "seam 2, mates 2, root", sorted(root))
