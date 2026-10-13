"""build_v792.py -- 2026-10-12 CEAR v1.0.18. TeX v7.91 -> v7.92 in place (input must be 359,441 chars, sha1 6ff0838705f3).
The defect behind `out of margin and kerning' on Fig 11: seven figures drawn 7 inches wide (Figs 6-12: so2_nwr, gaq_resolution,
mdm_510649_bf, sigma_theta, met_equivalence, femrecon, westside_frm) were placed in single-column figure[H] environments, so
\figfile scaled each to a 3.4-inch column and every 7.5 pt label became 3.6 pt. They are now figure*[tp], like Figs 13-15, and print at
the width they were drawn and QA'd at. No other change."""
import hashlib, re
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(t.encode()).hexdigest()[:12]; assert (len(t), h0) == (359441, "6ff0838705f3"), ("input is not v7.91", len(t), h0)
n = 0
for name in ["fig_so2_nwr", "fig_gaq_resolution", "fig_mdm_510649_bf", "fig_sigma_theta", "fig_met_equivalence", "fig_femrecon", "fig_westside_frm"]:
    i = t.index("\\figfile{" + name + "}"); j = t.rfind("\\begin{figure}[H]", 0, i); k = t.index("\\end{figure}", i)
    assert j > 0 and i - j < 40, name
    t = t[:j] + "\\begin{figure*}[tp]" + t[j + len("\\begin{figure}[H]"):k] + "\\end{figure*}" + t[k + len("\\end{figure}"):]; n += 1
assert n == 7
i = t.find("% v7.91 (2026-10-12"); assert i > 0
t = t[:i] + "% v7.92 (2026-10-12, chat v1.0.18): Figs 6-12 (seven figures drawn at 7 in) moved from single-column figure[H] to figure*[tp]; they had been scaled to half size, which is what read as kerning and margin trouble.\n" + t[i:]
assert t.count("{") == t.count("}")
open(P, "w", encoding="utf-8", newline="\n").write(t); print(len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
