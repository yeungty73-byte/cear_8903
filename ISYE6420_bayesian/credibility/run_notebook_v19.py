"""run_notebook_v19.py -- executes the whole notebook in one kernel and stores every output in it (the submitted notebook must show its results). About 20-25 minutes."""
import os, shutil, sys, time
def main():
    import nbformat
    from nbclient import NotebookClient
    import ipykernel  # supplies the "python3" kernel of this environment; no kernel registration is needed
    NB = "ISYE6420_credibility_project.ipynb"; nb = nbformat.read(NB, as_version=4); t0 = time.time()
    NotebookClient(nb, timeout=None, kernel_name="python3", resources={"metadata": {"path": "."}}).execute()
    nbformat.write(nb, NB); empty = [i for i, c in enumerate(nb.cells) if c.cell_type == "code" and not c.outputs and "savefig" not in c.source and "DATA =" not in c.source]
    print("OK: notebook executed in %.0f min; %d code cells; cells without output: %s" % ((time.time() - t0) / 60, sum(c.cell_type == "code" for c in nb.cells), empty))
    for f in ("fig_K_bootstrap.pdf", "fig_shrinkage_holdout.pdf", "fig_pit_test.pdf"):
        if os.path.exists(f) and os.path.exists(os.path.join("figs", f)): shutil.copyfile(f, os.path.join("figs", f)); print("copied to figs/:", f)
if __name__ == "__main__":
    try: main()
    except Exception as ex: sys.exit("ABORT: notebook did not run to the end: %s: %s" % (type(ex).__name__, str(ex)[-1500:]))
