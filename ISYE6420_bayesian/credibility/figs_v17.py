"""figs_v17.py -- runs the notebook's cells up to Figure 2 (skipping the two slow checks that the figures do not need), which redraws Figures 1 and 2
and writes fig_v17_numbers.json. Takes a few minutes."""
import io, json, os, shutil
def main():
    import matplotlib; matplotlib.use("Agg")
    nb = json.load(io.open("ISYE6420_credibility_project.ipynb", encoding="utf-8")); g = {"__name__": "__main__"}
    for c in nb["cells"]:
        if c["cell_type"] != "code": continue
        s = "".join(c["source"])
        if s.startswith(("# Posterior predictive checks", "# Calibration test", "# PYMC-CROSSCHECK")): continue
        exec(s, g)
        if s.startswith("# Shrinkage and test-year intervals"): break
    for f in ("fig_K_bootstrap.pdf", "fig_shrinkage_holdout.pdf"):
        if os.path.exists(os.path.join("figs", f)): shutil.copyfile(f, os.path.join("figs", f)); print("copied to figs/:", f)
if __name__ == "__main__":
    main()
