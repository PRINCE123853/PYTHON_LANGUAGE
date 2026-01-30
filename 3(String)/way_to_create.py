a ="Samrat"
b ='Prince '
c ='''Singh'''
print(a,b,c)

sliceofA = a[0:3]   # 0 to 3 exclude 3
slice2ofA =a[1]
print(sliceofA)
print(slice2ofA)

slice3A =a[-3:-1]
slice4ofA = a[3:5]# corresponding +ve
print(slice3A)
print(slice4ofA)

slice5ofA =a[ :4] # if starting index not written means 0
slice6ofA =a[3: ] # ending is vacant means compkete length from 3
slice7ofA =a[-3: ] # again same complete for -3
print(slice5ofA)
print(slice6ofA)
print(slice7ofA)


print(a[1:4:2]) #take the 1st value and jump by 2 and again take the value