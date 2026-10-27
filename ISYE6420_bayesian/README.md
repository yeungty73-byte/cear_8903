# ISYE6420 Bayesian workspace

Course-origin research inside CEAR. Parent data, manuscript and notes remain read-only. Baseline: 83ba460a489641c8b97d409b23d6a258542113b8. Inherited HM60 results are background, not a new course contribution. Record new questions, implementations, input hashes and runs here; later CEAR adoption cites the originating course-work commit.

Layout: literature/ reading and wish lists; data/ small inputs; notebooks/ linear analysis; met/ generated checks; report/ TeX. Create figures/ and logs/ when generated. Bulk data stay in the parent inventory.

From this directory run:
python -m jupyter nbconvert --to notebook --execute --inplace notebooks/01_support_audit.ipynb

Requires pandas, numpy and Jupyter. The notebook audits 18 inherited summary rows; it does not fit a model. Native audit passed. The raw hourly panel and PyMC runtime were not available in the native session. No compiled final report or submission is claimed.

Rubric headings were recovered from vector outlines; numerical weights are not certified. PPL presentation will include sampler/version, seed, chains, tuning and retained draws, posterior summaries, trace/rank plots, R-hat, bulk/tail ESS, estimator-specific MCSE, divergences and relevant energy/tree diagnostics. These details implement the rubric criterion; they are not extra verbatim rubric requirements. Predictive checks, prior sensitivity and identification remain distinct from chain convergence. See https://python.arviz.org/en/v0.22.0/api/generated/arviz.summary.html .

Do not upload course PDFs or licensed literature. Repository development is not Canvas submission or a decision to release the final course submission publicly. The report and original executed notebook must eventually be submitted as actual files.
