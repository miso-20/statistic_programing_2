# run file for applying linear regression and data standardization to toy dataset

import argparse
import numpy as np
import utils
from preprocessing import DataPreprocessor
from regression import LinearRegression


@utils.timer
def main(n_samples, seed):

    print()

    # requires at least 4 data instances
    if n_samples < 4:
        raise ValueError("we need at least four observations for this example")

    # generate synthetic dataset
    X, y = utils.make_toy_data(n_samples=n_samples, seed=seed)

    # train/test data split (3:1)
    n_train = int(n_samples * 0.75)
    X_train = X[:n_train].copy()
    X_test = X[n_train:].copy()
    y_train = y[:n_train].copy()
    y_test = y[n_train:].copy()

    print("train", X_train.shape, y_train.shape)
    print("test", X_test.shape, y_test.shape)
    print()

    # prepare data standardization preprocessor and fit with training data
    prep = DataPreprocessor.from_data(X_train) 
                                    # prep = DataPreprocessor()
                                    # prep.fit(X_train) 주석 두 줄이 이걸로 한번에 해결

    # next, apply the rule to training and test data
    transform_train = prep.transform(X_train)
    transform_test = prep.transform(X_test)

    # prepare linear regression model
    model = LinearRegression()

    print("intercept before fitting", model.intercept)
    print("coef before fitting", model.coef)
    print()

    # fit linear regression model
    fit_result = model.fit(transform_train, y_train)
    
    print(fit_result)
    print("intercept after fitting", model.intercept)
    print("coef after fitting", model.coef)
    print()

    # prediction and evaluation
    y_pred = model.predict(transform_test)

    print("true vs predicted")
    print(np.column_stack((y_test, y_pred)))
    print("test MSE", utils.mean_squared_error(y_test, y_pred))
    print("test RMSE", utils.root_mean_squared_error(y_test, y_pred))
    print()

    # summary statistics of test dataset before preprocessing
    mean, std = prep.calculate_stats(X_test)# preprocessing의 @staticmethod가 호출
    print("summary statistics of test data")
    print(mean)
    print(std)
    print()


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="hotel regression example")
    
    parser.add_argument("--n-samples", type=int, default=20, help="number of observations; use 4 or more")
    parser.add_argument("--seed", type=int, default=42, help="random seed for toy data")
    
    args = parser.parse_args()

    main(args.n_samples, args.seed)
    # main(**vars(args))
