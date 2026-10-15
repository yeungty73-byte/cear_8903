"""patch_v7100af.py -- CEAR TeX v7.100ae -> v7.100af (2026-10-14, chat v1.0.23). One substring replacement inside the tab:vesselso2 caption
(must occur exactly once in the file) and the changelog line. Refuses to run twice. Usage: python patch_v7100af.py [selftest]"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"; A = '$\\therefore$ the vessel count is not the dose of this series.}'; N = '$\\therefore$ the vessel count is not the dose of this series; and the null is on the regional term, not on the berth: a hotelling plume is shaped by the dock-side buildings that the Gaussian and puff models omit and the Naples CFD retains \\cite[p.~310]{mensink2021}, and 1002 at $2.4$~km lies outside the building-scale domain in which that shaping is decided.}'; CHANGELOG = '% v7.100af (2026-10-14, chat v1.0.23): the Toscano--Mele--Murena sentence (READING_NOTES BB, p. 310) into the tab:vesselso2 takeaway -- the vessel-call null is on the regional term, not on the berth. Stull ch. 19 read whole (READING_NOTES BC); its three sentences and the stull2015 bibitem wait on the 8.4.2 and bibliography anchors.'
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100af (2026-10-14" in t: sys.exit("already present -- nothing done")
    assert t.count(A) == 1, ("takeaway anchor count", t.count(A)); L = t.split("\n")
    k = [i for i, l in enumerate(L) if A in l][0]; assert "label{tab:vesselso2}" in L[k], "anchor is not in the tab:vesselso2 caption"
    L[k] = L[k].replace(A, N); ich = max(i for i, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CHANGELOG)
    s = "\n".join(L); open(F, "w", encoding="utf-8", newline="\n").write(s)
    print("after: ", len(s), hashlib.sha1(s.encode()).hexdigest()[:12], "| tab:vesselso2 caption L%d, changelog after L%d" % (k + 1, ich + 1))
def selftest():
    global F; F = "_fx_v7100af.tex"; open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100ae: z", "\\caption{x " + A + "\\label{tab:vesselso2}", "end"])); main()
    L = open(F, encoding="utf-8").read().split("\n"); assert L[1] == CHANGELOG and N in L[2] and N.count("{") == N.count("}"), L
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
