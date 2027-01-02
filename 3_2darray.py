import numpy as np 
list = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
print(list)
#create 2d numpy array
arr_2d = np.array(list)
print(arr_2d)
#print shape means no of rows and column 
print(arr_2d.shape)
# 3d list
data = [ # first dimension
    [ #second dimension
        [1, 2, 3], #third dimension
        [4, 5, 6],
        [7, 8, 9]
    ],
    [
        [10, 11, 12],
        [13, 14, 15],
        [16, 17, 18]
    ],
    [
        [19, 20, 21],
        [22, 23, 24],
        [25, 26, 27]
    ]
]

#create 3d array 
arr_3d = np.array(data)
print(arr_3d)