# IDE 설치
# conda 개발 환경 설치 + 설정
# IDE에서 conda 개발 환경 연결

import random
import numpy as np

# print()


# print("from random module")
# print([random.random() for _ in range(3)]) # 말 그대로 random, 무작위로 만들어지는거임

# print("\nfrom numpy module")
# print(np.random.random(3))


## fix random seed
# print("\nfix random seed ...")
# random.seed(42)

# print("\nfrom random module")
# print([random.random() for _ in range(3)])

# print("\nfrom numpy module")
# print(np.random.random(3))


# fix numpy random seed
# print("\nfix numpy random seed...")
# np.random.seed(42)

# print("\nfrom random module")
# print([random.random() for _ in range(3)])

# print("\from numpy module")
# print(np.random.random(3))

## fix both seeds
print("\nfix both seeds ...")
random.seed(42)
np.random.seed(42)

print("\nfrom random module")
print([random.random() for _ in range(3)])

print("\nfrom numpy module")
print(np.random.random(3))

print()

# 코드 돌릴때마다 랜덤이니깐 결과가 계속 바뀜
# 이 코드가 다 돌아갈 수 있도록 환경을 설정해야 함