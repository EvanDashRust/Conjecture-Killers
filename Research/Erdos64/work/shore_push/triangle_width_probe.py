"""Exact physical bank probe, retaining triangles at every inward part.

Use Vivian replay's native enumerator and physical decoder. The original
two-link test bans path sums 0,1,2,6,14; here it bans 0,2,6,14. All longer
crossings are checked on actual vertices as in the original enumerator.
"""
import argparse
from collections import Counter
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "vivian_replay"))
from ordinary_closure import physical_row


def build(compiler, dest, horizon):
    source = (HERE / "vivian_replay" / "OrdinaryJoin.cs").read_text()
    old = "new[]{0,1,2,6,14}"
    assert source.count(old) == 1
    if horizon == 16:
        source = source.replace(old, "new[]{0,2,6,14}")
    else:
        begin = source.index("    static readonly int[] Ban")
        end = source.index("    class Part", begin)
        source = source[:begin] + """
    static Dictionary<int,int> MaskId=new Dictionary<int,int>();
    static List<int> Masks=new List<int>();
    static List<int> Bans=new List<int>();
    static int Intern(int mask) {
        int id;
        if(MaskId.TryGetValue(mask,out id))return id;
        id=Masks.Count;MaskId[mask]=id;Masks.Add(mask);
        int bad=0;
        foreach(int t in new[]{0,2,6,14,30})
            for(int j=0;j<=t;j++)if((mask&(1<<j))!=0)bad|=1<<(t-j);
        Bans.Add(bad);return id;
    }
""" + source[end:]
        source = "\n".join(line for line in source.splitlines() if "for(int m=0;m<32768;" not in line)
        assert "Ban[Masks[m]]" in source and "if(n==14)" in source
        source = source.replace("Ban[Masks[m]]", "Bans[m]").replace("if(n==14)", "if(n==30)")
        source = source.replace("Path(u,v,1UL<<u,15)", "Path(u,v,1UL<<u,15)||Path(u,v,1UL<<u,31)")
    path = dest / "TriangleJoin.cs"
    path.write_text(source)
    binary = dest / "join.exe"
    subprocess.run([compiler, "/nologo", "/optimize+", "/out:" + str(binary), path], check=True)
    return binary


def run(args):
    dest = args.output.resolve()
    dest.mkdir(exist_ok=True, parents=True)
    bank = dest / "parts.rows"
    current = dest / "order"
    if not bank.exists():
        choices = [2] if args.ordinary else range(3, args.width + 1)
        bank.write_text("".join(f"{d} 1 0" + " 0" * d + "\n" for d in choices))
        current.write_text("1")
    maximum = max(int(row.split()[1]) for row in bank.read_text().splitlines())
    other = max(int(row.split()[1]) for row in args.ordinary.read_text().splitlines()) if args.ordinary else 0
    n = int(current.read_text()) + 1
    with TemporaryDirectory() as td:
        tmp = Path(td)
        binary = build(args.compiler, tmp, args.horizon)
        while n <= maximum + (other or maximum) and n <= args.order:
            command = [binary, str(bank), str(tmp / "row"), str(n), str(args.width), str(args.threads), "1"]
            if args.ordinary:
                command.append(str(args.ordinary))
            summary = subprocess.check_output(command, text=True).strip()
            codes = set()
            for index in range(args.threads):
                raw = tmp / f"row{index}.g6"
                if raw.stat().st_size:
                    canon = tmp / "canon.g6"
                    subprocess.run([args.labelg, "-q", raw, canon], check=True)
                    codes.update(canon.read_bytes().splitlines())
            sizes = Counter()
            with bank.open("a") as output:
                for code in sorted(codes):
                    row, degree, sites = physical_row(code, bool(args.ordinary))
                    assert sites == n and 0 <= degree <= args.width
                    output.write(row + "\n")
                    sizes[degree] += 1
            current.write_text(str(n))
            if codes:
                maximum = n
            print(n, summary, dict(sorted(sizes.items())), flush=True)
            n += 1
    closed = n > maximum + (other or maximum)
    print("closed" if closed else "order bound", n - 1, "largest", maximum)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("compiler")
    parser.add_argument("labelg")
    parser.add_argument("output", type=Path)
    parser.add_argument("--width", type=int, choices=range(3, 9), required=True)
    parser.add_argument("--order", type=int, required=True)
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--horizon", type=int, choices=(16, 32), default=16)
    parser.add_argument("--ordinary", type=Path)
    run(parser.parse_args())
