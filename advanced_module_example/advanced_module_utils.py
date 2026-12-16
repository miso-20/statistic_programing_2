# utils module consists of utilify functions 
# for applying linear regression and data standardization

import numpy as np
import time


def make_toy_data(n_samples=20, seed=42):
    rng = np.random.default_rng(seed)

    area = rng.uniform(20, 60, size=n_samples)
    distance = rng.uniform(0.5, 10, size=n_samples)
    noise = rng.normal(0, 1, size=n_samples)

    price = 5 + 0.3 * area - 0.5 * distance + noise
    X = np.column_stack((area, distance))
    y = price
    return X, y


def calculate_stats(X): # 실제로 사용되진 X
    mean = np.mean(X, axis=0)
    std = np.std(X, axis=0, ddof=0)
    return mean, std


def standardize(X, mean, std):
    return (X - mean) / (std + 1e-10)


def add_intercept(X):
    ones = np.ones(X.shape[0])
    return np.column_stack((ones, X)) ## X 왼쪽에 추가하겠다


def mean_squared_error(y_true, y_pred):
    if y_true.ndim != 1 or y_true.shape != y_pred.shape:
        raise ValueError("use two 1D arrays with the same length")

    return np.mean((y_true - y_pred) ** 2)


def root_mean_squared_error(y_true, y_pred):
    return np.sqrt(mean_squared_error(y_true, y_pred))


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs) #function의 input 그대로 넘겨줌
        end = time.perf_counter()
        print(f"Elapsed time: {end - start:.6f} seconds")
        return result

    return wrapper
