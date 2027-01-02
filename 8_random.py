import numpy as np
np.random.seed(42)
print(np.random.rand(5,5))
print(np.random.randint(10,99,10))
print(np.random.uniform(0,1,3))

list = [10,20,30,40,50]
array = np.array(list)
print(np.random.choice(array))
np.random.shuffle(array)
print(array)