"""pymc_check.py -- runs the notebook's set-up cells and then the PyMC cross-check only; prints and saves the result (pymc_check_output.txt).
The main guard is required on Windows, where PyMC starts its chains as new processes that re-import this file."""
import io, json, sys, contextlib
def main():
    import matplotlib; matplotlib.use("Agg")
    nb = json.load(io.open("ISYE6420_credibility_project.ipynb", encoding="utf-8")); S = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]
    setup = [s for s in S if s.startswith("# EMBEDDED-FILES")] + [s for s in S if not s.startswith(("# EMBEDDED-FILES", "# PYMC-CROSSCHECK"))][:3]
    pym = [s for s in S if s.startswith("# PYMC-CROSSCHECK")][0]; g = {"__name__": "__main__"}
    with contextlib.redirect_stdout(io.StringIO()):
        for s in setup: exec(s, g)
    buf = io.StringIO()
    class Tee:
        def write(self, x): sys.__stdout__.write(x); buf.write(x)
        def flush(self): sys.__stdout__.flush()
    with contextlib.redirect_stdout(Tee()): exec(pym, g)
    io.open("pymc_check_output.txt", "w", encoding="utf-8").write(buf.getvalue())
if __name__ == "__main__":
    main()
