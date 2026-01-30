s = {1,5,32,7,6,7,8,"prince"}

e= set() # empty set

print(s, type(s)) 

s.add(345)
print(s, type(s)) 
print(len(s))
s.remove(8)
print(s)
s.pop()
print(s)
s.clear()
print(s)

#mutable

s1={1,2,4,8}
s2={32,6,8,9}
print(s1.union(s2))

print(s1.intersection(s2))





# Initial sets
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("Original set1:", set1)
print("Original set2:", set2)

# 1. add() – add single element
set1.add(10)
print("After add(10):", set1)

# 2. update() – add multiple elements
set1.update([20, 30])
print("After update([20, 30]):", set1)

# 3. remove() – remove element (error if not found)
set1.remove(2)
print("After remove(2):", set1)

# 4. discard() – remove element (no error if not found)
set1.discard(100)
print("After discard(100):", set1)

# 5. pop() – removes random element
removed = set1.pop()
print("pop(): removed", removed)
print("After pop():", set1)

# 6. copy() – shallow copy
set_copy = set1.copy()
print("Copied set:", set_copy)

# 7. clear() – remove all elements
temp_set = set1.copy()
temp_set.clear()
print("After clear():", temp_set)

# 8. union() – combine sets
print("Union:", set1.union(set2))

# 9. intersection() – common elements
print("Intersection:", set1.intersection(set2))

# 10. difference() – elements in set1 not in set2
print("Difference:", set1.difference(set2))

# 11. symmetric_difference() – uncommon elements
print("Symmetric Difference:", set1.symmetric_difference(set2))

# 12. intersection_update()
set3 = {1, 2, 3}
set3.intersection_update({2, 3, 4})
print("intersection_update():", set3)

# 13. difference_update()
set4 = {1, 2, 3, 4}
set4.difference_update({2, 4})
print("difference_update():", set4)

# 14. symmetric_difference_update()
set5 = {1, 2, 3}
set5.symmetric_difference_update({3, 4, 5})
print("symmetric_difference_update():", set5)

# 15. issubset()
print("{1,2}.issubset(set1):", {1, 2}.issubset(set1))

# 16. issuperset()
print("set1.issuperset({1,2}):", set1.issuperset({1, 2}))

# 17. isdisjoint()
print("{100,200}.isdisjoint(set1):", {100, 200}.isdisjoint(set1))

# 18. len() – number of elements
print("Length of set1:", len(set1))

# 19. in keyword – membership test
print("10 in set1:", 10 in set1)
