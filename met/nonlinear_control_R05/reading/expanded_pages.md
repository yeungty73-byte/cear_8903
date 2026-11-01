## PDF p.17

(1)
© The Author(s), under exclusive license to Springer Nature Switzerland AG 2026
R. Ballester et al., Topological Data Analysis for Neural Networks, SpringerBriefs in Computer
Science
https://doi.org/10.1007/978-3-032-08283-1_2
2. Deep Learning
Rubén Ballester1   , Carles Casacuberta1 and Sergio Escalera1
Mathematics and Computer Science, Universitat de Barcelona, Barcelona,
Spain
Abstract
Deep learning is a subfield of machine learning that deals with multilayer
neural networks to solve a variety of computational tasks. Such tasks include,
but are not limited to, classification, regression, and synthetic data generation.
These three kinds of tasks are central in this book.
2.1  Computational Tasks
Classification and regression are particular examples of prediction tasks. In
prediction tasks, datasets can be formally viewed as subsets of the Cartesian
product of two measure spaces X and Y, where elements of Y are considered
labels of elements in X. Such data are distributed according to a distribution
ℙ(X,Y) with marginals ℙX and ℙY for the restrictions to X and Y, respectively.
In prediction tasks, one looks for a measurable function f:X→Y that, given a
value x∈X, outputs a label prediction y∈Y according to some quality criterion.
To precisely define the concept of quality, a loss function
ℒ:ℳ(X,Y)×X×Y→ℝ
is typically employed, where ℳ(X,Y) denotes the space of measurable
functions from X to Y. A loss function indicates the degree of inaccuracy in
predictions relative to a data point (x,y)∈X×Y sampled from the data
distribution —where a lower value signifies greater quality.
Thus, the objective is to find a function f that minimizes the expected loss
￿￿ℒ(f,x,y), called risk of f and denoted by ℛ(f). Actually, a minimum of this
expectation might not exist, in which case one looks for a function f arbitrarily
close to attaining the infimum of ￿￿ℒ(f,x,y).
Due to the hardness of finding such an f (if it exists) in the space ℳ(X,Y),
the problem is often reduced to finding a function f whose risk is arbitrarily
near to the infimum of risks in a smaller set of functions, calledhypothesis set.
A neural network is a parameterized function Nθ:X→Y in a given hypothesis
set, which is expected to possess desirable properties such as being a universal
approximator of a large class of functions (Grohs and Kutyniok 2022, Chapter
3) or being able to overcome the curse of dimensionality (Bronstein et al.
2021, Chapter 2.2).
One of the main difficulties in finding an optimal function f according to the
risk minimization criterion is that the data distribution ℙ(X,Y) is often
unknown, and we only have access to a finite sample D={xi,yi}i=1m from X×Y,
that we assume independent and identically distributed, with sampling


## PDF p.18

distribution (ℙ(X,Y))m. Therefore, instead of trying to minimize directly the
risk ℛ(f), one tries to minimize the empirical risk for a subset Dtrain⊆D
training dataset, given by
ℛ^Dtrain(f)=1m∑i=1mℒ(f,xi,yi),
(2.1)
with the hope that minimizing the empirical risk also reduces the real risk.
In some situations, it is convenient to minimize the empirical risk of
another related loss ℒsurr that is not the original loss function ℒ and that can
depend on a surrogate functionfsurr depending on f, instead of using f directly.
This happens, for example, when we use minimization algorithms that rely on
the differentiability of the loss function, yet our function ℒ is not differentiable
or its gradient is zero.
In deep learning, given data distributed according to ℙ(X,Y), one formally
sees the process of obtaining a neural network as a map
A:⋃m∈ℕX×Ym→ℱ,
(2.2)
where ℱ is some hypothesis set that takes as input an ordered set D={xi,yi}
i=1m and provides a neural network N∈ℱ, that is usually obtained by trying to
minimize the empirical risk for the original or surrogate loss on a subset
Dtrain⊆D. A map such as (2.2) is called atraining algorithm. Training
algorithms are generally iterative minimization methods based on gradient
descent.
Regression and classification are the two modalities studied for prediction
tasks in this work. In both cases, X is a Euclidean space ℝd for some d≥1. We
say that a prediction task is a regression task if Y=ℝ, and we call it a
classification task if Y is a finite set. In the latter case we assume, without loss
of generality, that Y={1,…,k} with k≥2, and that suppℙY=Y. If k=2, then we call
it a binary classification task. For a broader introduction to machine learning
tasks, we refer the reader to Goodfellow et al. (2016, Section 5.1.1).
Generative tasks are not as straightforward to define as prediction tasks,
and formal definitions can vary depending on the problem or the solving
method. In generative tasks, the purpose is to generate synthetic data that are
indistinguishable from source data. We assume that source data live in an
ambient space X and follow a distribution ℙX. Some models explicitly
approximate the probability distribution ℙX, allowing to directly sample from
it, while other models learn a mechanism to generate new examples without
explicitly describing the data distribution. We refer to Prince (2023, Section
1.2.1) for a detailed explanation of generative models.
Reinforcement learning tasks are also considered in one of the articles
analyzed in this monograph. In reinforcement learning, an agent (e.g., a robot)
interacts with an environment over discrete time steps aiming to optimize a
given notion of rewards generated by its actions. In deep reinforcement
learning, neural networks are used to control the behaviour of the agent in
various ways. These methods include approximating the value for the agent of
being in a specific state or taking a particular action within a state (Mnih et al.
2015), as well as extracting and transforming relevant information from the
agent’s environment (Le Lan 2023), among other techniques. Similar to the
previous tasks, agents typically undergo a training phase, where they learn to
behave effectively in the environment, and an inference phase, where they
interact with the environment without learning from it. For a comprehensive


## PDF p.36

(1)
© The Author(s), under exclusive license to Springer Nature Switzerland AG 2026
R. Ballester et al., Topological Data Analysis for Neural Networks, SpringerBriefs in Computer
Science
https://doi.org/10.1007/978-3-032-08283-1_4
4. Challenges in Deep Learning
Rubén Ballester1   , Carles Casacuberta1 and Sergio Escalera1
Mathematics and Computer Science, Universitat de Barcelona, Barcelona,
Spain
Abstract
Some of the methods for analyzing neural networks discussed in this book
have been applied to solve corresponding deep learning problems, which we
summarize and contextualize in this chapter.
As mentioned in the Introduction, TDA has been used to analyze various
aspects of neural networks, which we have categorized into the following four
groups:
1. Architecture;
2. Input and output spaces;
3. Internal representations and activations;
4. Training dynamics and loss functions.
This second part of the book includes a chapter dedicated to each of these
four categories. Furthermore, the current chapter describes seven challenges
in which TDA has been applied within these categories:
1. Regularization;
2. Pruning;
3. Adversarial, out-of-distribution, and shifted examples;
4. Detection of trojaned networks;
5. Model selection;
6. Prediction of accuracy;
7. Quality assessment of generative models.
Table A.1 in the Appendix contains a list of all the articles included in the
survey. For each paper, we specify a one-line summary of it, the categories to
which it corresponds, and application directions explored in that paper.
4.1  Regularization
In machine learning, regularization techniques are “algorithmic tweaks”
intended to reward models of lower complexity (Zhang et al. 2021) during
training. In the context of deep learning, regularization techniques aim to
reduce model overfitting, that is, to avoid neural networks that excel in
minimizing empirical risk ℛ^Dtrain but generalize poorly to a low real risk ℛ.
There are many ways in which regularization is performed in deep
learning. Two of the most important ones are early stopping and the use


## PDF p.37

ofregularization terms.
In early stopping, training is stopped whenever a quality measure (usually
the empirical risk) evaluated on a set Dval different from the training dataset
Dtrain, stops improving. Defining the quality measure and the moment at
which we consider that this measure has stopped improving is not an easy
task, and it depends on the properties of the neural network and the training
procedure. Some (non-topological) tips and tricks to tune early stopping can
be found in Prechelt (1998).
Regularization terms are almost everywhere differentiable functions
T:Θ→ℝ depending on the parameters of the neural network architecture being
trained. They are minimized next to the empirical risk ℛ^Dtrain(θ), i.e.,
making the training algorithm minimize the quantity
ℛ^Dtrain(θ)+βT(θ)
with respect to θ∈Θ, where β>0 is called regularization weight and controls
the influence of the regularization term over the empirical risk.
4.2  Pruning
Modern neural networks typically consist of highly complex architectures with
a large number of parameters. Working with such models usually requires
large amounts of computational resources that may not be easily available or
sustainable in the long term. One of the approaches to solve this problem
isneural network pruning. Pruning involves systematically removing
parameters from an existing network so that the resulting network after this
process conserves as much performance as possible, but with a drastically
reduced number of parameters (Blalock et al. 2020).
4.3  Adversarial, Out-of-Distribution, and Shifted
Examples
Adversarial, out-of-distribution, and shifted examples are specific values in the
input space of a neural network that have special properties with respect to
the underlying data distribution or the way the neural network processes
them. Given a machine learning model, adversarial examples are inputs that
differ slightly from correctly classified inputs but are misclassified by the
model. Differences between adversarial examples and properly classified
regular examples are often imperceptible to human senses (Goodfellow et al.
2015). On the other hand, out-of-distribution examples are valid input values
for a machine learning model that have not been sampled from the real data
distribution. Similarly, shifted examples are examples that deviate from the real
data distribution but come from samples from it, resembling the nature of
adversarial examples (Lacombe et al. 2021).
Detecting input types is an important problem in deep learning. On one
hand, it allows further study of the robustness and performance of a given
neural network. On the other hand, it allows to detect attacks to machine
learning models, both in training and in inference.


## PDF p.38

4.4  Detection of Trojaned Networks
In a Trojan attack on a machine learning model (Zheng et al. 2021), attackers
create trojaned examples, that are normal training examples to which some
extra information, using specific patterns, is added. This extra information is
used by attackers to generate specific outputs in the inputs containing these
specific patterns, allowing attackers to bypass the regular outputs of the model
during inference. To be able to generate these unwanted outputs, attackers
inject trojaned examples into the original training data set without the
knowledge of the legitimate owner of the model before the model is trained
with the objective that the network recognizes the pattern and acts according
to the attackers’ intention.
Detecting neural networks trained with trojaned examples is vital to avoid
security breaches in machine learning, especially in critical-context
applications such as medical systems or security systems, among others.
4.5  Model Selection
Over the last years, there has been an explosion on the quantity and quality of
models developed by deep learning practitioners. Most of these models have a
large number of parameters and are hard and expensive to train. However,
once trained successfully, they generalize well to many situations. For this
reason, a reasonable practice in nowadays applications is, instead of training
new models from scratch, taking pre-trained models and adapting them to the
particular problem the user is trying to solve.
However, selecting the pre-trained model that best fits the user’s
requirements from a bank of models is not a trivial task. For starters, each
bank of models has its own models, trained in different datasets with different
algorithms and different hardware. Small variations of the parameters in the
same architecture can induce important differences during inference, so
selecting only by the architecture is not usually the best option. Additionally,
due to the growing number of options available, testing all of them may be an
unfeasible process for practical applications. For this reason, a good model
selection algorithm that takes into account many properties of the models is
fundamental.
4.6  Prediction of Accuracy
In classification tasks, a commonly used loss function is given by
ℒ(N,x,y)=￿￿{(x,y):x≠y}N(x),y.
(4.1)
The real risk ℛ(N) for this loss function is the expectation that the neural
network N misclassifies x. Correspondingly, the value 1−ℛ(N) is the
expectation that the neural network correctly classifies an input x. This value is
calledaccuracy:
Acc(N)=1−ℛ(N).
The higher the accuracy, the better the model according to the risk of ℒ. Thus,
one way to study the performance of neural networks in classification tasks is


## PDF p.39

to study their accuracy values.
The problem with Acc(N) is that we cannot compute it, so we approximate
it by the empirical accuracy in a sample different from the training dataset
Dtrain, called test dataset and denoted by Dtest. The empirical accuracy of N in
a sample D is
Acc^D(N)=1D∑(x,y)∈D￿￿{(x,y):x=y}N(x),y.
(4.2)
Empirical accuracy on a test dataset Dtest is one of the most used metrics
to assess the generalization and performance of a trained neural network.
However, in certain situations, particularly in data-scarce scenarios, it is
beneficial to have performance measures that do not rely on an additional
dataset. Thus, developing measures computed from properties of neural
networks that can be used to predict the test accuracy serves a dual purpose: it
provides a performance measure independent of an extra dataset and captures
the causes making the model (in)effective.
Another similar measure that provides information about the performance
of a network is the (empirical) generalization gap. The empirical generalization
gap is the difference between the accuracy in a test dataset and the accuracy in
the training dataset, i.e.,
Gap^(N)=Acc^Dtest(N)−Acc^Dtrain(N).
Arguably, predicting the generalization gap is at least as useful as
predicting the test accuracy of a network, as it can be used to compute the test
accuracy only using the training dataset. An analysis of methods that try to
predict this last measure can be found in Jiang et al. (2021). Also, a large-scale
study of generalization bounds and measures of generalization in deep
learning can be found in Jiang et al. (2020).
4.7  Quality Assessment of Generative Models
Neural network quality measurements in classification tasks are more
straightforward to define than in generative tasks. In general, there are many
interesting factors that can be evaluated to compare the quality of two
generative neural networks, and thus deciding which are the best ones is a
hard challenge. For example, the Fréchet inception distance (FID) (Heusel et al.
2017), one of the most popular quality metrics for generative models,
quantifies the similarity between the original data distribution ℙX and the
distribution induced by the generator. Specifically, FID computes the Fréchet
distance between two multivariate Gaussians fitted to the activations of a pre-
trained neural network, typically Inception v3 (Szegedy et al. 2016), when
processing real and generated data samples.
References
Davis Blalock, Jose J. Gonzalez Ortiz, Jonathan Frankle, and John Guttag. What is the
state of neural network pruning? In I. Dhillon, D. Papailiopoulos, and V. Sze, editors,
Proceedings of the 3rd MLSys Conference, Austin, TX, USA, volume 2 of Proceedings of
Machine Learning and Systems, pages 129–146, 2020. URL https://proceedings.mlsys.
org/paper_files/paper/2020/file/6c44dc73014d66ba49b28d483a8f8b0d-Paper.pdf.
Ian J. Goodfellow, Jonathon Shlens, and Christian Szegedy. Explaining and harnessing


## PDF p.44

d• are given by
dP-LVR(v1,v2)=∥v1−v2∥2,dLS-LVR(v1,v2)=∥v1−v2∥2ρ1ρ2,
where ρi, i∈{1,2} is the local scale of vi, that is, the radius of the smallest
sphere centered at vi that encloses at least k points from the opposite class,
where k is a fixed parameter.
A problem with the previous constructions is that they may require very
large samples to robustly recover the topology of the decision boundaries.
Obtaining such samples can sometimes be infeasible, especially when the cost
of obtaining the value of y∈Y given x∈X is high. For example, in a medical
binary classification problem, given a radiography as an image x∈X, diagnosing
whether there is a problem with the patient (2∈Y) or not (1∈Y) requires a
specialist investing time on analyzing the image, which can be expensive in
time and resources.
Li et al. (2020) proposed a method based on active learning (Settles 2009)
to sample a small but meaningful set to recover the homology of the decision
boundaries using the labeled Čech and Vietoris–Rips complexes introduced in
the previous article. Persistence diagrams were used in both articles to
perform model selection for basic datasets including Banknote (Lohweg
2013), CIFAR-10 (Krizhevsky 2009), MNIST (Deng 2012), and Fashion-MNIST
(Xiao et al. 2017), and basic machine and deep learning models.
Decision boundaries are directly related to the performance of neural
networks. Given a binary classification task and a neural network N with NL=1
and projection function π(x)=2 if x>0 and x≤0, recall that the decision
boundary of N is the set ϕN−1(0), as in Eq. (2.5) for b=0. Let x∈Dom(ϕN). For
this kind of neural network, the higher the absolute value of ϕN(x), the more
likely it is that the same input, slightly perturbed, is classified with the same
label as x, that is, π(ϕN(x))=π(ϕN(x+ε)), for a small ε. In other words, the
higher the absolute value of ϕN for a given example x, the more robust the
prediction of N for x.
Chen et al. (2019) propose a regularization term to remove weak
connected components from the decision boundary, that is, connected
components enclosing decision regions such that the predictions for their
points are not robust according to the high absolute value criterion. This
regularization term for binary classification tasks can be computed from zero-
dimensional zigzag persistence diagrams induced by ϕN whenever the neural
network function ϕN is Morse, which occurs in several neural network
architectures (Kurochkin 2021), and X is a hypercube. This regularization term
was the first to use the differentiability properties of persistent homology,
studied and introduced in parallel by Leygonie et al. (2022) and by Carrière et
al. (2021). The effectivity of the term was studied for a simple kernel logistic
regression, that was compared to other non-deep learning models such as
KNN, logistic regression, or SVM, among others, trained with L1 and L2
regularization terms. The experiments were performed in synthetic and real
datasets, where the real datasets came from the UCI dataset bank (Kelly et al.
1987) and from two biomedical datasets (Yuan et al. 2014; Ni et al. 2018). In
most cases, the model trained with the topological regularizer outperformed
the rest of the models. However, no deep learning models were involved, and
further experimentation is needed to see the efficacy of this approach for


## PDF p.45

neural networks.
5.4  Decision Boundaries of a Hypothesis Set
Earlier articles studied decision regions and boundaries for specific instances
of neural networks, that is, pairs consisting of an architecture and a particular
set of parameters. Petri and Leitão (2020) analyzed the topology of all possible
decision boundaries given by a hypothesis set ℱa,Θ for a given fixed
architecture a and a given fixed set of possible parameters Θ. The objective of
this study was to associate a topological diversity measure to a particular
hypothesis set ℱa,Θ that characterizes the diversity in the topology of the
different decision boundaries induced by the hypothesis set.
To do this, a diversity measure is computed on the metric space of
persistence diagrams derived from approximations of the decision boundaries
of neural networks in the hypothesis set. The procedure is as follows. First, a
sample is taken with a large number of possible parameters 
.
Then, for each parameter θi, i∈{1,…,m}, zero- and one-dimensional Vietoris–
Rips persistence diagrams D(￿￿k(VR(Pi,∥⋅∥2))) of a sample of points Pi from
an approximation of the decision boundary of the neural network with
architecture a and parameters θi are computed. Finally, topological diversity
measures of the hypothesis set are given by the spread of the metric spaces
(Willerton 2015) whose points are the computed persistence diagrams for a
fixed dimension and whose distance is a q-Wasserstein distance for a fixed
q∈ℕ.
To approximate spreads, which are computationally expensive to compute,
Petri and Leitão used the averages of the quantities C(D)=W11(D,Δ), where Δ
is the diagonal in a persistence diagram, calculated from the previously
computed persistence diagrams because they saw that the quantities C(D)
correlate with their spreads and thus also characterize the topological
diversity of the hypothesis set, while being easier to compute.
5.5  Input Space Decomposition into Convex
Polyhedra
Neural networks with a ReLU activation function φ(x)=max(0,x) determine a
decomposition of the input space into convex polyhedra that assigns to each
polyhedron in the decomposition a unique binary vector in such a way that
two polyhedra share a facet if and only if their associated binary vectors differ
exactly in one component. Liu et al. (2023b) used this polyhedral
decomposition of the input space to infer the topology of manifolds embedded
in the domain of a given ReLU neural network from a sample of their points
using persistence diagrams.
To compute persistence diagrams given a sample S={xi}i=1m of a manifold
￿￿, the given procedure computes the set of unique binary vectors
￿￿(S)=b(xi)i=1m associated with the points of the sample, where b(xi) is the
binary vector associated with the convex polyhedra in which xi lies, and then
computes the Vietoris–Rips persistence diagrams D(￿￿k(VR(￿￿(S),h))) of
￿￿(S) using the Hamming distance h, which counts the number of different
