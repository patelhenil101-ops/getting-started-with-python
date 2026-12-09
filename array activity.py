import array as arr
array_number=arr.array('i',[1, 2, 3, 5, 3, 7, 9, 3])
print("Original array:"+str(array_number))

print("Number of occurences of 3 in said array:"+str(array_number.count(3)))

array_number.reverse()
print("Reverse the order of items:")
print(str(array_number))