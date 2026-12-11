#python Lecture 1

# marks=[78,85,53,95]
# total=0
# for m in marks:
#     total=total+m
# average=total/len(marks)
# print("Average:",average)    


import numpy as np
marks=np.array([78,85,53,95])
average=marks.mean()
print("Average:",average)



marks=np.array([90])
print(marks)
marks=np.array([78,85])
print(marks)


#create two dimensional array
marks=np.array([
    [78,85,94,82],
    [89,45,96,79],
    [63,65,68,69],
    [56,58,71,63]
])

#understand array properties
print(marks.ndim)
print(marks.shape)
print(marks.size)
print(marks.dtype)

#array creation function
print(np.zeros((3,3)))
print(np.ones((2,5)))
print(np.arange(1,16))
print(np.linspace(0,100,5))

#indexing and slicing
print(marks[0]) #marks of first student
print(marks[:,0]) #marks of first subject
print(marks[1,2]) #marks of second student,third subject
print(marks[0:2,:]) #marks of two students


#mathematical operations an array
print(marks)
print(marks+5)
print(marks*2)
print(marks-10)
print(marks/5)

#Axis operations
print(marks.mean(axis=0)) #subject wise average
print(marks.mean(axis=1))

#Aggreggation functions
print(marks.sum())
print(marks.mean())
print(marks.sum())
print(marks.max())


