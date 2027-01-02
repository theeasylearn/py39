import numpy as np 

array1 = np.linspace(1,2,num=5)
print(array1)

array2 = np.linspace(1,2,num=10,endpoint=False)
print(array2)

array3,step_size = np.linspace(1,2,num=3,retstep=True)
print(array3,step_size)

array4 = np.arange(1,11)
array5 = np.copy(array4)
print(array4,array5)
array4[0] = 1000
print(array4,array5)
