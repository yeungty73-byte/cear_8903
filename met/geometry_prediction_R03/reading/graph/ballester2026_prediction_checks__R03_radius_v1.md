# ballester2026_prediction_checks.txt -- radius 1.524 (edge length 1/PMI), seeds ['prediction', 'generalization', 'training', 'test'], 10 phrases in radius, 7 paragraphs of 52 (R4b), coverage 10/10

## p.17 para 2 -- hits: prediction; prediction tasks

These three kinds of tasks are central in this book.
2.1  Computational Tasks
Classification and regression are particular examples of prediction tasks. In
prediction tasks, datasets can be formally viewed as subsets of the Cartesian
product of two measure spaces X and Y, where elements of Y are considered
labels of elements in X. Such data are distributed according to a distribution
P(X,Y) with marginals PX and PY for the restrictions to X and Y, respectively.

## p.17 para 3 -- hits: prediction; prediction tasks

In prediction tasks, one looks for a measurable function f:X→Y that, given a
value x∈X, outputs a label prediction y∈Y according to some quality criterion.
To precisely define the concept of quality, a loss function
L:M(X,Y)×X×Y→R
is typically employed, where M(X,Y) denotes the space of measurable
functions from X to Y. A loss function indicates the degree of inaccuracy in
predictions relative to a data point (x,y)∈X×Y sampled from the data
distribution —where a lower value signifies greater quality.

## p.36 para 2 -- hits: training

As mentioned in the Introduction, TDA has been used to analyze various
aspects of neural networks, which we have categorized into the following four
groups:
1. Architecture;
2. Input and output spaces;
3. Internal representations and activations;
4. Training dynamics and loss functions.

## p.36 para 3 -- hits: prediction; prediction accuracy; accuracy

This second part of the book includes a chapter dedicated to each of these
four categories. Furthermore, the current chapter describes seven challenges
in which TDA has been applied within these categories:
1. Regularization;
2. Pruning;
3. Adversarial, out-of-distribution, and shifted examples;
4. Detection of trojaned networks;
5. Model selection;
6. Prediction of accuracy;
7. Quality assessment of generative models.

## p.39 para 2 -- hits: test; generalization; accuracy; empirical

Empirical accuracy on a test dataset Dtest is one of the most used metrics
to assess the generalization and performance of a trained neural network.
However, in certain situations, particularly in data-scarce scenarios, it is
beneficial to have performance measures that do not rely on an additional
dataset. Thus, developing measures computed from properties of neural
networks that can be used to predict the test accuracy serves a dual purpose: it
provides a performance measure independent of an extra dataset and captures
the causes making the model (in)effective.

## p.39 para 3 -- hits: test; generalization; training; training dataset; accuracy; dtrain; empirical

Another similar measure that provides information about the performance
of a network is the (empirical) generalization gap. The empirical generalization
gap is the difference between the accuracy in a test dataset and the accuracy in
the training dataset, i.e.,
Gap^(N)=Acc^Dtest(N)−Acc^Dtrain(N).

## p.39 para 4 -- hits: test; generalization; training; training dataset; accuracy

Arguably, predicting the generalization gap is at least as useful as
predicting the test accuracy of a network, as it can be used to compute the test
accuracy only using the training dataset. An analysis of methods that try to
predict this last measure can be found in Jiang et al. (2021). Also, a large-scale
study of generalization bounds and measures of generalization in deep
learning can be found in Jiang et al. (2020).

