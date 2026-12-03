"""Replay structural certificates with the contest's exact pinned Lean."""
from pathlib import Path
import os
import subprocess

base = Path(__file__).resolve().parent
out = base / '2026-11-28_pinned_replay'
out.mkdir(exist_ok=True)
pin = '+leanprover/lean4:v4.33.1'
modules = [
    ('HeptagonFan', base.parent / 'HeptagonFan.lean',
     ['HeptagonFan.two_routes_lift', 'HeptagonFan.three_routes_can_fail']),
    ('HeptagonWalk', base.parent / 'HeptagonWalk.lean', ['HeptagonWalk.realizes']),
    ('HeptagonSix', base.parent / 'HeptagonSix.lean', ['HeptagonSix.cycle_of_fan']),
    ('ExpansionArithmetic', base / '2026-11-28_ExpansionArithmetic.lean',
     ['IndependentExpansion.'+s for s in
      ['rainbow', 'deficit_patterns', 'strict_descent', 'small_cut', 'near_half']]),
    ('EarContacts', base / '2026-11-28_EarContacts.lean', ['EarContacts.contact_bound']),
]
env = os.environ.copy()
env['LEAN_PATH'] = str(out)
with (out / 'replay.txt').open('w',encoding='utf-8') as log:
    for args in [['lean',pin,'--version']] + [
          ['lean',pin,'-o',name+'.olean',name+'.lean'] for name,_,_ in modules]:
        if args[-1]!='--version':
            name=Path(args[-1]).stem
            _,source,axioms=next(m for m in modules if m[0]==name)
            check=source.read_text(encoding='utf-8-sig')+'\n' + ''.join('#print axioms '+s+'\n' for s in axioms)
            (out / (name+'.lean')).write_text(check,encoding='utf-8')
        print(' '.join(args),file=log,flush=True)
        process=subprocess.run(args,cwd=out,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        print(process.stdout.decode('utf-8',errors='replace'),end='',file=log,flush=True)
        process.check_returncode()
    print('all commands exited zero',file=log)
