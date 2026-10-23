# patch_night_reach_box_v1.py -- 2026-10-22 CEAR v1.0.34 (turn 2). Inserts one derivation box, "Night reach of the corridor plume: rules S3--S6", immediately before the
# siting-on box. S3, S4 come from Hu et al. 2009 (METHOD GS); S5, S6 from Choi et al. 2013 (READING GZ, cho86a). Guard: the siting-on box must open with \begin{derivation}{Siting on, not siting of;
# refuses a second run; CRLF kept. Run hh_tex_hygiene.py and recompile afterwards (D20). --fixture tests on a stub.
import re, sys, shutil
P = "hh_preliminary_analysis.tex"; ANCHOR = r"\begin{derivation}{Siting on, not siting of"
BOX = (r"\begin{derivation}{Night reach of the corridor plume: rules S3--S6}" "\n"
       r"\dl{\textsc{Stage.} $C(x)=B+(P-B)\,e^{-b x}$ with $b_{\mathrm{day}}=0.0098\ \mathrm{m^{-1}}$ and $b_{\mathrm{night}}=0.0018\ \mathrm{m^{-1}}$ (e-folding 102~m against 556~m); the stable-night indicator selects $b$ (rule S4).\dqed}{\repofile{graph_hu86c_local_stdout.txt}; \repofile{radius_hu86c_local_stdout.txt}}" "\n"
       r"\dl{\textsc{Rule S3.} $u<1\ \mathrm{m\,s^{-1}} \Rightarrow$ no sector is assigned; calm hours form their own stratum. Premise: at $0$--$1\ \mathrm{m\,s^{-1}}$ the nominal upwind side received the plume 600~m out (Hu 2009), and the pre-sunrise transects of Choi 2013 all ran at daily mean $u<1\ \mathrm{m\,s^{-1}}$ with $\frac{\partial\theta}{\partial z}>0$.\dqed}{\repofile{graph_cho86a_stdout.txt}}" "\n"
       r"\dl{\textsc{Rule S5.} Beyond 1~km the downwind concentration stabilises $10$--$30$ per cent of the peak above the upwind background (Choi 2013), so $B$ is the upwind-conditioned value and never the all-hours mean; the background-regime verdicts of Model C are to be re-graded under S5 once the hourly series is in hand.\dqed}{\repofile{radius_cho86a_stdout.txt}; \repofile{text_lit/graph/choi2013_presunrise_excerpt__cho86a_radius_v1.md}}" "\n"
       r"\dl{\textsc{Rule S6.} Stable dilution-rate coefficient $\approx \frac{1}{10}$ of daytime; $39$ and $19$ per cent ($\pm 8$--$9$) of the peak remain at 500 and 1500~m. The testable quantity is the night-to-day ratio of the corridor increment at a receptor, graded by the rule of Tab.~\ref{tab:programme}; a ratio near one contradicts S6, a ratio well above one supports it, and an interval covering both is unresolved.\dqed}{\repofile{graph_cho86a_stdout.txt}}" "\n"
       r"\dl{\textsc{Status.} S3--S6 are rules with literature priors; no Savannah run has executed them. Inputs owed: 2023 hourly PM$_{2.5}$ and SO$_2$ at 1002 (AQS sample pulls), KSAV hourly wind, the stable-night flag of Fig.~\ref{fig:sigmatheta}; the high-emitter filter of Choi 2013 (running low quantile, window by distance) is the candidate for the receptor's own transient spikes.\dqed}{\repofile{aqs_88101_2023_pull_stdout.txt}; \repofile{aqs_42401_2023_pull_stdout.txt}}" "\n"
       r"\end{derivation}" "\n")
def apply(s):
    i = s.find(ANCHOR)
    if i < 0: return None, "siting-on box anchor not found (environment syntax differs); nothing written"
    if "Night reach of the corridor plume" in s: return None, "box already present; nothing to do"
    return s[:i] + BOX + s[i:], "night-reach box inserted before the siting-on box"
def fixture():
    stub = "text\n" + ANCHOR + ": the redlining--route test}\n\\dl{x\\dqed}{a}\n\\end{derivation}\n"
    s, m = apply(stub); assert s and s.index("Night reach") < s.index("Siting on") and s.count("\\end{derivation}") == 2, m
    s2, m2 = apply(s); assert s2 is None and "already" in m2
    body = BOX
    for tok in (" register", " close", " ledger", " carry ", " say", " matter", " name", " read "):
        assert tok not in body, tok
    assert all("/" not in seg for seg in re.split(r"\\repofile\{[^}]*\}|\\frac|text_lit/graph/", body)), "slash outside arithmetic or path"
    print("fixture passed: box placed before the siting-on box, two derivation ends, idempotent, banned tokens and slashes absent")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_nightreach"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
