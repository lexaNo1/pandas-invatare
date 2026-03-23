import numpy as np 
arr = np.array([1, 2, 3, 4, 5])
print(arr)
print(type(arr))
print(arr * 2)

matrice = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(matrice)
print(matrice.shape)
print(arr.shape)
print(matrice + 10)
matrice2 = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
print(matrice * matrice2)
print(matrice @ matrice2 )