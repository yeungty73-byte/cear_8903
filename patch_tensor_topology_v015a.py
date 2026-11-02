"""patch_tensor_topology_v015a.py -- lane HN, 2026-11-02 13:40 CST (14:40 ET). hh_tensor_topology_v1.py v1.5 -> v1.5.1.
TL run (run_stdout_v15.txt): AttributeError: module 'numpy' has no attribute 'trapz' -- numpy 2.5.4 removed np.trapz; np.trapezoid replaces it.
Shim picks trapezoid when present, trapz otherwise. Anchored, idempotent."""
import sys
p = 'hh_tensor_topology_v1.py'; s = open(p, encoding='utf-8').read()
if '_trap' in s: print('already v1.5.1'); sys.exit(0)
A1 = '    l1 = float(np.trapz(np.abs(bA - bR), grid)); band = None; l1_boot = None\n'
B1 = "    _trap = getattr(np, 'trapezoid', None) or getattr(np, 'trapz')   # v1.5.1: numpy >= 2.0 removed trapz (TL env: numpy 2.5.4)\n    l1 = float(_trap(np.abs(bA - bR), grid)); band = None; l1_boot = None\n"
A2 = '        l1b = [float(np.trapz(np.abs(bA - b), grid)) for b in B]'
B2 = '        l1b = [float(_trap(np.abs(bA - b), grid)) for b in B]'
assert s.count(A1) == 1 and s.count(A2) == 1, 'anchor changed'
s = s.replace(A1, B1).replace(A2, B2).replace('hh_tensor_topology_v1.py v1.5 (', 'hh_tensor_topology_v1.py v1.5.1 (')
open(p, 'w', encoding='utf-8', newline='').write(s); print('patched -> v1.5.1')
