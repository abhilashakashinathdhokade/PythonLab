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

