#!/usr/bin/env python
r"""patch_v7100ce.py -- TeX v7.100ce (2026-10-17, CEAR v1.0.28): private speech translated into internal anchors.
Source list: tex_staged/private_speech_v1.md (hh_fig_story_audit v0.1, 42 lines). Each edit replaces a pointer outside the
manuscript (notes files, notes letters, assumption-register tags, script version tags, commit hashes) by the panel line
or float that states the same rule inside the TeX. Lines whose hit was a false positive (CR1, DK3 standard errors; '% v7.64'
code comments) are left alone. Kernel 'v0.1, v0.2' in the bridge panels name two methods compared side by side and are
left for the bridge rewrite. Every edit needs exactly one occurrence; otherwise it is reported and skipped. Idempotent.
Run after patch_v7100cd.py (independent edits; neither touches the other's text)."""
import sys
TEX = "hh_preliminary_analysis.tex"
E = [
 (r"fixed before the run (\repofile{literature/METHOD_NOTES_v1_add_CZ.md})", r"fixed before the run (\textsc{Rule} line of the foundation panel, \S\ref{sec:exact})"),
 (r"under the rule set in advance (METHOD\_NOTES CZ)", r"under the rule set in advance (\textsc{Rule} line of this panel)"),
 (r"no value is imputed.}{assumption register v4}", r"no value is imputed.}{\tabref{tab:screen}}"),
 (r" (METHOD\_NOTES DO~\S4)", r" (the \textsc{Rule} line above)"),
 (r"{\repofile{literature/METHOD_NOTES_v1.md} (CS)}", r"{rule fixed before the run}"),
 (r"(Fig.~\ref{fig:neutralslice}, v0.4; rule of METHOD\_NOTES DJ~\S2, fixed before the run)", r"(Fig.~\ref{fig:neutralslice}; rule of the \textsc{Invite} line, fixed before the run)"),
 (r"the indicator label of v0.2--v0.3", r"the indicator label of the raw-decile draw"),
 (r"(\repofile{hh_metric_screen.py} v0.1.1;", r"(\repofile{hh_metric_screen.py};"),
 (r"redrawn v0.4 with standardised deciles", r"redrawn with standardised deciles"),
 (r"Repaired audit (v0.1.2, calendar-day blocks,", r"Repaired audit (calendar-day blocks,"),
 (r"\repofile{tools/hh_dispersion.py} v0.2)", r"\repofile{tools/hh_dispersion.py})"),
 (r"(\repofile{hh_tada_extract_summary.py} v0.2)", r"(\repofile{hh_tada_extract_summary.py})"),
 (r"(\repofile{hh_aqs_pull.py} v0.3;", r"(\repofile{hh_aqs_pull.py};"),
 (r"\repofile{hh_network_profile_fig.py} v0.4 on", r"\repofile{hh_network_profile_fig.py} on"),
 (r"\repofile{hh_hourly_join.py} v4;", r"\repofile{hh_hourly_join.py};"),
 (r"\repofile{hh_model_v2.csv}, TL run f0aa2a4)", r"\repofile{hh_model_v2.csv})"),
]
def apply(t):
    log = []
    for a, b in E:
        n = t.count(a)
        if n == 1: t = t.replace(a, b); log.append(f"edit: {a[:60]}")
        elif n == 0 and t.count(b) >= 1: log.append(f"already: {a[:60]}")
        else: log.append(f"SKIP ({n} hits): {a[:60]}")
    return t, log
def selftest():
    fx = "\n".join(a for a, _ in E) + "\n"
    t, log = apply(fx); assert all(m.startswith("edit") for m in log), log
    assert "METHOD" not in t and "v0.4" not in t and "f0aa2a4" not in t and "assumption register" not in t
    t2, log2 = apply(t); assert t2 == t and all(m.startswith("already") for m in log2), log2
    print(f"selftest ok: {len(E)} private-speech edits applied once, second pass reports already")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]; print(f"{sum(m.startswith('edit') for m in log)} edits, {sum(m.startswith('SKIP') for m in log)} skipped")
    open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
