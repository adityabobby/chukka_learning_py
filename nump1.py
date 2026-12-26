import numpy as np

arr1=np.array([1,2])
print(arr1.shape)
arr2=np.array([[1,2],[2,3]])
print(arr2.shape)

# to create an array of zeroes
zeroarray=np.zeros((2,3))
print(zeroarray)
print(zeroarray.shape)

#to create an array of ones
onesarray=np.ones((4,5))
print(onesarray)
print(onesarray.shape)

#to cretae an array of eye
eyearray=np.eye(3)
print(eyearray)

#the array which skips the number in the middle
arr3=np.arange(0,20,3)
print(arr3)

#to add 2 arrays
arra1=np.array([2,7,4,5,6,6])
arra2=np.array([1,2,3,4,5,7])
print(arra1+arra2)
print(arra1*arra2)
print(arra1*2)
print(arra1>3)
print(arra1[arra1>2])
print(arra1.sum())
print(arra1.mean())
print(arra1.min())
print(arra1.max())
print(np.unique(arra1))
print(np.sort(arra1))