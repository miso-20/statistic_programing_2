# data preprocessing module

import numpy as np


# standardization preprocessor defined in the data preprocessing module
class DataPreprocessor:
    def __init__(self):
        self.mean = None
        self.std = None

    def fit(self, X): # fitting은 하면 안되는 but,기초통계량은 궁금한  
                      # training데이터 전용
                      # X에 fitting을 하기 위한 데이터 들어가야 함
        if X.shape[0] < 2:
            raise ValueError("we need at least two observations")

        # self.mean = np.mean(X, axis=0)
        # self.std = np.std(X, axis=0, ddof=0)
      self.mean, self.std = self.calculate_stats(X) # 위의 2줄 말고 이렇게 해도 잘 돌아감
                          # self -> 밑의 calculate_stats의 기능 호출됨

    def transform(self, X):
        if self.mean is None:
            raise RuntimeError("run fit() before run transform()")

        if X.shape[0] == 0:
            raise ValueError("there are no data to transform")

        return (X - self.mean) / (self.std + 1e-10)

    @staticmethod  # module_example에서 이거 추가됨 
                   # X에 training 데이터와 별개, 임의의 데이터 들어가도 상관없음
    def calculate_stats(X):
        mean = np.mean(X, axis=0)
        std = np.std(X, axis=0, ddof=0)
        return mean, std

    @classmethod
    def from_data(cls, X):
        prep = cls()
        prep.fit(X)
        return prep


# some other preprocessing method can be also defined as a class in this module
