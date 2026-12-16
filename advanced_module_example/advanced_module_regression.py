# regression module

import numpy as np
from utils import add_intercept


# linear regression class defined in the regression module
class LinearRegression:
    def __init__(self):
        self.intercept = None
        self.coef = None

    def fit(self, X, y):
        if X.shape[0] < 2:
            raise ValueError("we need at least two observations")

        if len(X) != len(y):
            raise ValueError("X and y should have the same number of observations")

        # stack a column witn ones for considering intercept
        X_intercept = add_intercept(X)  ## utils.py 에서 찾야야 됨

        XtX = X_intercept.T @ X_intercept ## X.T @ X
        Xty = X_intercept.T @ y           ## X.T @ y

        # optimoal solution of linear regression beta_hat = (X.T @ X)^(-1) @ X.T @ y
        parameters = np.linalg.inv(XtX) @ Xty

        # divide into intercept and coefficients
        self.intercept = parameters[0]
        self.coef = parameters[1:]

        print("the linear regression model is fitted with the given X and y")
        ## fitting이 완료된 건지 문구 띄움

    def predict(self, X):
        if self.coef is None:
            raise RuntimeError("run fit() before run predict()")

        if X.shape[0] == 0:
            raise ValueError("there are no data to predict")

        # predicted value based on the optimal solution
        return X @ self.coef + self.intercept


# some other regression method can be also defined as a class in this module
