setx={"Blue", "Green"}
sety={"Yellow", "Blue"}
print("Original set elements:")
print(setx)
print(sety)
print("\nIntersection of said sets:")
setz=setx.intersection(sety)
print(setz)

print("\nUnion of said sets:")
seta=setx.union(sety)
print(seta)

print("\nDifference of said sets:")
setb=setx.difference(sety)
print(setb)

print("\nSymmetric difference of said sets:")
setc=setx.symmetric_difference(sety)
print(setc)