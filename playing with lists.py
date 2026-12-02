list=[4,5,1,2,9,7,10,8]
print("Original list:", list)

count=0

for I in list:
    count+=1

avg=count/len(list)
print("Sum=", count)
print("average=", avg)
list.sort()
print("smallest element is:", list[0])
print("Largest element is:", list[-1])
