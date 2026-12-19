"""CYC-0091, A : tableau des petits cas à partir des sorties de ns_groupes (sorties/G{k}{r}_p{p}_d{d}*.txt)."""
import re, glob, os
res = {}
for f in sorted(glob.glob('sorties/G*_p*_d*.txt')):
    m = re.match(r'sorties/G(\d)(\d)_p(\d+)_d(\d)(.*)\.txt', f)
    if not m: continue
    k, r, p, d, suf = m.groups()
    txt = open(f).read()
    head = txt.splitlines()[0] if txt else ''
    sur = 'exact' if 'exact' in head else ('non sûr' if 'seul non' in head else 'OUI sûr')
    non = [int(x) for x in re.findall(r'^d=(\d+) : .*réfutation=non', txt, re.M)]
    oui = [int(x) for x in re.findall(r'^d=(\d+) : .*réfutation=OUI', txt, re.M)]
    tm = re.search(r'([\d.]+)s user', txt)
    key = (int(k), int(r), int(p))
    lo = max(non) + 1 if non else None
    hi = min(oui) if oui else None
    if sur == 'non sûr': hi = None          # un OUI n'y est pas probant
    if sur == 'OUI sûr': lo = None
    old = res.get(key, (None, None, []))
    lo2 = max([x for x in (old[0], lo) if x is not None], default=None)
    hi2 = min([x for x in (old[1], hi) if x is not None], default=None)
    res[key] = (lo2, hi2, old[2] + [os.path.basename(f) + (f' ({tm.group(1)} s)' if tm else '')])
print('| k | r | p | minorant | majorant | valeur | fichiers |')
print('|---|---|---|---|---|---|---|')
for (k, r, p), (lo, hi, fs) in sorted(res.items()):
    val = str(lo) if lo is not None and lo == hi else (f'≥ {lo}' if hi is None else f'{lo}–{hi}')
    print(f'| {k} | {r} | {p} | {lo} | {hi} | {val} | {", ".join(fs)} |')
