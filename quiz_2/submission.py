#!/usr/bin/python

import random
import collections
import math
import sys
from util import *

############################################################
# Problem 3: binary classification
############################################################

############################################################
# Problem : feature extraction

def extractWordFeatures(x):
    """
    Extract word features for a string x. Words are delimited by
    whitespace characters only.
    @param string x:
    @return dict: feature vector representation of x.
    Example: "I am what I am" --> {'I': 2, 'am': 2, 'what': 1}
    """
    # BEGIN_YOUR_CODE (our solution is 4 lines of code, but don't worry if you deviate from this)
    words = x.split(" ")
    features = {}
    for word in words:
        features[word] = features.get(word, 0) + 1
    return features
    raise Exception("Not implemented yet")
    # END_YOUR_CODE

############################################################
# Problem: stochastic gradient descent

def learnPredictor(trainExamples, validationExamples, featureExtractor, numIters=20, eta=0.1, use_phi = False):
    '''
    Given |trainExamples| and |validationExamples| (each one is a list of (x,y)
    pairs), a |featureExtractor| to apply to x, and the number of epochs to
    train |numIters|, the step size |eta|, return the weight vector (sparse
    feature vector) learned.

    You should implement stochastic gradient descent.

    Note: only use the trainExamples for training!
    You should call evaluatePredictor() on both trainExamples and validationExamples
    to see how you're doing as you learn after each epoch. Note also that the
    identity function may be used as the featureExtractor function during testing.
    '''
    weights = {key: random.random() for key in trainExamples[0][0].keys()}  # feature => weight
    # BEGIN_YOUR_CODE (our solution is 12 lines of code, but don't worry if you deviate from this)

    # assume trainExamples is a list of (phi(x), y)
    trainData = trainExamples
    validationData = validationExamples
    # if it's not, apply featureExtractor to all x in (x, y) to get a list of (phi(x), y)
    if not use_phi:
        trainData = [(
            (featureExtractor(example[0]) for example in trainExamples), 
            (example[1] for example in trainExamples)
        )]
        validationData = [(
            (featureExtractor(example[0]) for example in validationExamples), 
            (example[1] for example in validationExamples)
        )]

    for i in range(numIters):
        # stochastic gradient descent
        for point in trainData:
            (phi_x, y) = point 
            score = dotProduct(phi_x, weights)
            margin = y * score

            if margin < 1:
                for key, weight in weights.items():
                    weights[key] = weight + eta * y * phi_x[key]
        
        # evaluate on trainData
        def predictor(features):
            score = dotProduct(features, weights)
            return 1 if score > 0 else -1 if score < 0 else 0

        trainError = evaluatePredictor(trainData, predictor)
        # evaluate on validationData
        devError = evaluatePredictor(validationData, predictor)
        
        # after an iteration of SGD, print error
        print(f"[epoch {i + 1}] train err=${trainError} dev error=${devError}")
        # print(weights)
    

    # raise Exception("Not implemented yet")
    # END_YOUR_CODE
    return weights

############################################################
# Problem : generate test case

def generateDataset(numExamples, weights):
    '''
    Return a set of examples (phi(x), y) randomly which are classified correctly by
    |weights|.
    '''
    random.seed(42)
    # Return a single example (phi(x), y).
    # phi(x) should be a dict whose keys are a subset of the keys in weights
    # and values can be anything (randomize!) with a nonzero score for the given weight vector.
    # y should be 1 or -1 as classified by the weight vector.

    # Note that the weight vector can be arbitrary during testing.
    def generateExample():
        # BEGIN_YOUR_CODE (our solution is 2 lines of code, but don't worry if you deviate from this)
        keys = [key for key in weights.keys()]
        subset = random.sample(keys, random.randint(0, len(keys) - 1))
        phi = {key: 0 for key in keys}
        for key in subset:
            phi[key] = random.randint(1, 10)
        score = dotProduct(phi, weights)
        y = 1 if score > 0 else -1 if score < 0 else 0

        if y == 0:
            return generateExample()
        else:
            return (phi, y)
        raise Exception("Not implemented yet")
        # END_YOUR_CODE
    return [generateExample() for _ in range(numExamples)]

############################################################
# Problem : character features

def extractCharacterFeatures(n):
    '''
    Return a function that takes a string |x| and returns a sparse feature
    vector consisting of all n-grams of |x| without spaces mapped to their n-gram counts.
    EXAMPLE: (n = 3) "I like tacos" --> {'Ili': 1, 'lik': 1, 'ike': 1, ...
    You may assume that n >= 1.
    '''
    def extract(x):
        # BEGIN_YOUR_CODE (our solution is 6 lines of code, but don't worry if you deviate from this)
        no_whitespace = "".join(x.split(" "))
        features = {}
        for i in range(len(no_whitespace) - n + 1):
            substr = no_whitespace[i:i+3]
            features[substr] = features.get(substr, 0) + 1

        return features
        raise Exception("Not implemented yet")
        # END_YOUR_CODE
    return extract


# Test with use_phi
exampleWeights = {
    "good": 1,
    "great": 3,
    "bad": -1,
    "terrible": -4,
    "like": 2
}
trainExamples = generateDataset(800, exampleWeights)
devExamples = generateDataset(200, exampleWeights)
print(learnPredictor(trainExamples, devExamples, extractWordFeatures, numIters=20, use_phi=True, eta = 0.1))

# # test extractCharacterFeatures
# print(extractCharacterFeatures(3)("I like movies"))