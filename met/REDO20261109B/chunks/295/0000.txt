## READING_NOTES add EQ -- 2026-10-18 20:05 CDT (21:05 EDT) (CEAR v1.0.30, second session)  [private]
### Clyde and Lee (2001), Bagging and the Bayesian bootstrap -- graph bb86d, seeds 'variable selection; unstable; posterior mean; model averaging'
Top edges: least squares--weighted least 3.56; unstable--changes data 3.16; variable selection--unstable 2.87; bootstrap replicates--bagging 3.16.
Q-EQ1 (p. 1) bagging gives "more robust predictions when the model class under consideration is unstable with respect to the data, i.e.,
small changes in the data can cause the predicted values to change significantly"; the paper's Bayesian version draws the weights from the BB.
Q-EQ2 (p. 3, section 4.2) "While linear regression is a stable procedure, where bagging does not lead to substantial improvements, variable
selection is viewed as being unstable. The BB procedure is modified to combine model selection with parameter estimation, where for each
sample of omega(b), one selects a model M(b) using an appropriate model selection criterion and then estimates beta(b) under it".
Q-EQ3 (p. 5, Pima table) BB on the best BIC model 19.3 per cent misclassification against 20.2 for the single model; BB with model averaging
20.9 against 21.1 -- the gain is from the selection step, not the averaging.
Consequence: hh_opening_windows chooses tau on a grid inside each weighted draw -- exactly Clyde and Lee's 'select M(b) per omega(b)'. The
reported tau_mode and tau_share are therefore a posterior over the selected decay scale, and a tau_share below 0.5 is to be reported as
'decay scale unresolved' rather than as a single tau. Rule added to the Status wording of the opening panel before any TeX appears.
