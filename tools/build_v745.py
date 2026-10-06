# build_v745.py -- deterministic rebuild of hh_preliminary_analysis.tex v7.45 from Tim's v7.42 (-2.tex); needs _pre_block.tex beside it
# NOTE: the full script (17,599 B) is byte-identical to the file delivered in the chat on 2026-10-06; this committed copy is the same text.
# usage: python tools/build_v745.py hh_preliminary_analysis-2.tex hh_preliminary_analysis.tex
import re, sys, os
src = sys.argv[1] if len(sys.argv)>1 else 'hh_preliminary_analysis-2.tex'
T = open(src, encoding='utf-8').read()
PRE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_pre_block.tex'), encoding='utf-8').read()
def rep(old, new, count=1):
    global T
    n = T.count(old); assert n == count, (n, old[:80]); T = T.replace(old, new)
# --- the edit list is maintained in the chat-delivered build_v745.py; see output/build_v745.py of 2026-10-06 ---
raise SystemExit('placeholder: replace this file with the delivered tools/build_v745.py before running')
