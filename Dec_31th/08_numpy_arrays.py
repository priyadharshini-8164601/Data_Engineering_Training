import numpy as np

# arr = np.array([10,20,30,40,50])

# print(arr)
# print(type(arr))

# numbers = np.array([10,20,30])

# print(numbers * 2)

# #Zero DIm Array
# arr = np.array(10)

# print(arr)
# print(arr.ndim)

# # 1 Dim Array
# arr = np.array([10,20,30])

# print(arr)
# print(arr.ndim)

# # 2D array
# arr = np.array([
#     [10,20,30],
#     [40,50,60]
# ])

# print(arr)
# print(arr.ndim)

# arr = np.array([
#     [
#         [10,20],
#         [30,40]
#     ],
#     [
#         [50,60],
#         [70,80]
#     ]
# ])

# print(arr)
# print(arr.ndim)

# arr = np.array([
#     [10,20,30],
#     [40,50,60]
# ],dtype=np.int32)

# print(arr.ndim)
# print(arr.shape)
# print(arr.size)
# print(arr.dtype)
# print(arr.itemsize)
# print(arr.nbytes)

# arr = np.array([10,20,30,40,50])

# print(arr[0])
# print(arr[2])
# print(arr[-1])

# arr = np.array([
#     [10,20,30],
#     [40,50,60],
#     [70,80,90]
# ])

# print(arr[0,0])
# print(arr[1,2])
# print(arr[2,1])

# print(arr +5)
# print(arr -5)
# print(arr *2)
# print(arr /2)
# print(arr **2)

# a  =np.array([10,20,30])
# b = np.array([2,4,5])

# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)

# ########################################
# price = np.array([1000, 2000, 3000])
# quantity = np.array([2, 3, 4])
# revenue = price * quantity
# print(revenue)
# print(revenue.sum())

# marks = np.array([35,60,75,25,90])
# print(marks >= 40)

# marks  =np.array([35,60,75,25,90])
# print(marks[marks >= 40]) #Boolean Indexing

# print(marks[(marks >= 40) & (marks <= 80)])

# res = np.where(marks>=40,"Pass","Fail")
# print(res)

# salary = np.array([30000,45000,60000,80000])

# updated_salary = np.where(
#     salary < 50000,
#     salary * 1.10,
#     salary * 1.05
# )

# print(updated_salary)

# arr = np.array([4,9,16,25])

# print(np.sqrt(arr))
# print(np.square(arr))
# print(np.power(arr,3))

# a = np.array([10,20,30,40,50],dtype=np.int8)
# b = np.array([10,20,30,40,50],dtype=np.int16)
# c = np.array([10,20,30,40,50],dtype=np.int32)
# d = np.array([10,20,30,40,50],dtype=np.int64)

# print(a.nbytes)
# print(b.nbytes)
# print(c.nbytes)
# print(d.nbytes)

# arr = np.array([100,200,300],dtype=np.int64)
# res  =arr.astype(np.int8)
# print(res)
# print(np.iinfo(np.int8).min)
# print(np.iinfo(np.int8).max)

# a = np.array([10,20,30])

# b = a.copy()

# b[0] = 999

# print(a)
# print(b)

# a = np.array([10,20,30])

# b  = a.view()
# b[0]=99

# print(a)
# print(b)

# a = np.array([10,20,30])

# b = a.copy()
# c=a.view()

# print(np.shares_memory(a,b))
# print(np.shares_memory(a,c))

# a = np.array([10,20,30,40,50])

# b = a[1:4] # it is creating  a view

# b[0] = 999

# print(a)
# print(b)

# a = np.array([10,20,30])

# np.multiply(a,2,out=a)

# print(a)

