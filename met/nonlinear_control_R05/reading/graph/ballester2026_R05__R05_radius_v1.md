# ballester2026_R05.txt -- radius 1.788 (edge length 1/PMI), seeds ['regression', 'regularization', 'generalization', 'empirical risk'], 5 phrases in radius, 2 paragraphs of 610 (R4b), coverage 5/5

## p.12 para 2 -- hits: empirical risk; generalization; training dataset

Fig. 1.1 Diagram showing the usual lifecycle of a neural networkN. First, an
architecturea(N) is selected based on the task to be solved. This architecture is
independent of the learned parametersθ(N) or the specific input data used to train or
test the network. Second, the architecture is trained (T) using a specific training
algorithm, which generally minimizes the empirical risk of a loss functionL evaluated
on the training dataset. Once the network is trained, inference (I) is performed with
data sharing the same distribution as the training data. For trained networks, input and
output spaces gather interesting structures, such as decision regions and boundaries
for classification problems or latent spaces for generative models. Each dashed box is
related to one of the categories in which TDA has been used, namely: (1) Architecture;
(2) Input and output spaces; (3) Internal representations and activations; (4) Training
dynamics and loss functions. The rightmost box depicts decision regions and decision
boundary of the output space
Many components studied within the preceding categories play a pivotal
role in understanding some of the fundamental traits of deep learning, such as
interpretability or the generalization capacity of neural networks. Moreover,
these components inherently exhibit geometrical and topological
characteristics, rendering them exceptionally suitable for the application of
topological analysis methods.

## p.44 para 5 -- hits: regression; regularization

Chen et al. (2019) propose a regularization term to remove weak
connected components from the decision boundary, that is, connected
components enclosing decision regions such that the predictions for their
points are not robust according to the high absolute value criterion. This
regularization term for binary classification tasks can be computed from zero-
dimensional zigzag persistence diagrams induced by φN whenever the neural
network function φN is Morse, which occurs in several neural network
architectures (Kurochkin 2021), and X is a hypercube. This regularization term
was the first to use the differentiability properties of persistent homology,
studied and introduced in parallel by Leygonie et al. (2022) and by Carrière et
al. (2021). The effectivity of the term was studied for a simple kernel logistic
regression, that was compared to other non-deep learning models such as
KNN, logistic regression, or SVM, among others, trained with L1 and L2
regularization terms. The experiments were performed in synthetic and real
datasets, where the real datasets came from the UCI dataset bank (Kelly et al.

