# ballester2026_predictive_full.txt -- radius 1.976 (edge length 1/PMI), seeds ['prediction', 'generalization', 'training', 'test'], 8 phrases in radius, 5 paragraphs of 610 (R4b), coverage 8/8

## p.12 para 1 -- hits: training

2. Input and output spaces;
3. Internal representations and activations;
4. Training dynamics and loss functions.
Figure 1.1 visually delineates these four categories. The first category
consists of aspects related to unweighted graphs associated with neural
network architectures and properties of these graphs, such as depth, layer
widths, and graph topology, among others. The second category encompasses
input and output spaces, including decision regions and boundaries for
classification problems, as well as latent spaces for generative models. The
third category, which currently holds the largest number of contributions in
the literature, covers aspects related to hidden and output neurons in a broad
sense. Lastly, the fourth category comprises neural network training
procedures, including loss functions.

## p.12 para 2 -- hits: test; generalization; training; training dataset; trained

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

## p.36 para 5 -- hits: training; during training

4.1  Regularization
In machine learning, regularization techniques are “algorithmic tweaks”
intended to reward models of lower complexity (Zhang et al. 2021) during
training. In the context of deep learning, regularization techniques aim to
reduce model overfitting, that is, to avoid neural networks that excel in
minimizing empirical risk R^Dtrain but generalize poorly to a low real risk R.

## p.94 para 9 -- hits: training; during training; trained

Analysis of the evolution of the weights of a
neural network during training using
Mapper
(3)
–
Topological uncertainty:
Monitoring trained neural
networks through persistence of
activation graphs (Lacombe et al.

## p.94 para 10 -- hits: prediction; neuron activations

2021)
Uncertainty measurement of neural network
predictions using the topology of neuron
activations
(3)
(3, 5)
Topological measurement of deep
neural networks using persistent
Computation of persistence diagrams using
neuron path relevance and connection with
(3)
–

