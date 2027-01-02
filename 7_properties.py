import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr)
print("Dimensions ",arr.ndim) #2
print("shape ",arr.shape) # (3 x 2)
print("Datatype ",arr.dtype) # int32 
print("size of each value ",arr.size) # int32 
print("total size ",arr.nbytes) # return total size
arr = arr.T
print("Transposed", arr)