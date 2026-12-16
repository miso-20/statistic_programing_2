# run file for applying linear regression and data standardization to toy dataset

import numpy as np
import utils
from preprocessing import DataPreprocessor
from regression import LinearRegression


if __name__ == "__main__": # 위의 실행파일(utils, preprocessing, regression)이 실행될 때 밑에 코드들이 실행될 수 있도록

    print()

    # generate synthetic dataset
    X, y = utils.make_toy_data(n_samples=20, seed=42)

    # train/test data split
    X_train = X[:15].copy()
    X_test = X[15:].copy()
    y_train = y[:15].copy()
    y_test = y[15:].copy()

    print("train", X_train.shape, y_train.shape)
    print("test", X_test.shape, y_test.shape)
    print()

    # prepare data standardization preprocessor
    prep = DataPreprocessor()

    # first, fit with training data
    prep.fit(X_train)

    # next, apply the rule to training and test data
    transform_train = prep.transform(X_train)
    transform_test = prep.transform(X_test)

    # prepare linear regression model
    model = LinearRegression() # regression.py 가서 함수 찾기

    print("intercept before fitting", model.intercept)
    print("coef before fitting", model.coef)
    print()

    # fit linear regression model
    fit_result = model.fit(transform_train, y_train)  # 실행될 때 fitting이 완료된 건지 문구 띄움(regression.py)

    print(fit_result)
    print("intercept after fitting", model.intercept)
    print("coef after fitting", model.coef)
    print()

    # prediction and evaluation
    y_pred = model.predict(transform_test)

    print("true vs predicted")
    print(np.column_stack((y_test, y_pred))) # 이렇게 출력하면 한 눈에 차이 보기 어려움
    print("test MSE", utils.mean_squared_error(y_test, y_pred)) # 오차 계산 # utils.py에 있음
    print("test RMSE", utils.root_mean_squared_error(y_test, y_pred)) # MSE 루트 씌운 것
    print()

    # summary statistics of test dataset before preprocessing
    mean, std = utils.calculate_stats(X_test)
    print("summary statistics of test data")
    print(mean)
    print(std)
    print()
