"""patch_tensor_topology_v012.py -- lane HN, 2026-11-01. v1.1 -> v1.1.1. My v011 patch left a doubled comma in the selftest print
(TL run 20:49 CST, SyntaxError line 265). One anchored replacement, idempotent."""
import sys
p = 'hh_tensor_topology_v1.py'; s = open(p, encoding='utf-8').read()
A = "structural=struct_w),, h0_deaths=deaths"; B = "structural=struct_w), h0_deaths=deaths"
if B in s and A not in s: print('already v1.1.1'); sys.exit(0)
assert s.count(A) == 1, 'anchor changed'
open(p, 'w', encoding='utf-8', newline='').write(s.replace(A, B)); print('patched -> v1.1.1')
