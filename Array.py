from array import * 

arr = array('i', [1, 2, 3, 4, 5])

arr1 = array(arr.typecode,(n*2 for n in arr))

arr.insert(2,88)
print(arr1)
print(arr)