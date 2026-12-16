# data preprocessing module

import numpy as np


# standardization preprocessor defined in the data preprocessing module
class DataPreprocessor:
    def __init__(self):
        self.mean = None
        self.std = None

    def fit(self, X):
        if X.shape[0] < 2:
            raise ValueError("we need at least two observations")

        self.mean = np.mean(X, axis=0)
        self.std = np.std(X, axis=0, ddof=0)

    def transform(self, X):
        if self.mean is None:
            raise RuntimeError("run fit() before run transform()")

        if X.shape[0] == 0:
            raise ValueError("there are no data to transform")

        return (X - self.mean) / (self.std + 1e-10)


# some other preprocessing method can be also defined as a class in this module
