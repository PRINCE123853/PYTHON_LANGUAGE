# unordered , mutable , indexed , cannot contais dublicate key


# d= {}   #empty dictionary 
Marks = {
  "prince": 98,
  "subham": 78,
  "Samrat": 86,
  0:"smarat"
}
print(Marks, type(Marks))
print(Marks["prince"])
# print(Marks.items())

print(Marks.keys())
print(Marks.values())


Marks.update({"prince": 99, "kumar":50})
print(Marks) # dictinay is mutable


print(Marks.get("prince1"))  # none
print(Marks.get("prince"))
print(Marks["prince"])
# print(Marks["prince1"])    #error




# Initialize dictionary
my_dict = {'name': 'Prince', 'age': 25, 'city': 'Ranchi'}
print("Original dictionary:", my_dict)

# 1. clear() - remove all items
temp_dict = my_dict.copy()  # Copy first to demonstrate clear
temp_dict.clear()
print("After clear():", temp_dict)

# 2. copy() - shallow copy
dict_copy = my_dict.copy()
print("Shallow copy:", dict_copy)

# 3. fromkeys() - create new dictionary from keys
keys = ['a', 'b', 'c']
new_dict = dict.fromkeys(keys, 0)
print("fromkeys():", new_dict)

# 4. get() - get value for key
print("get('name'):", my_dict.get('name'))
print("get('country', 'Not Found'):", my_dict.get('country', 'Not Found'))

# 5. items() - returns key-value pairs
print("items():", my_dict.items())

# 6. keys() - returns all keys
print("keys():", my_dict.keys())

# 7. values() - returns all values
print("values():", my_dict.values())

# 8. pop() - remove specific key
popped_value = my_dict.pop('age')
print("pop('age'):", popped_value)
print("After pop:", my_dict)

# 9. popitem() - remove last inserted item
last_item = my_dict.popitem()
print("popitem():", last_item)
print("After popitem:", my_dict)

# 10. setdefault() - get value or set default
city = my_dict.setdefault('city', 'Delhi')  # exists, returns 'Ranchi'
country = my_dict.setdefault('country', 'India')  # does not exist, adds key
print("setdefault('city'):", city)
print("setdefault('country'):", country)
print("After setdefault:", my_dict)

# 11. update() - update dictionary with another dictionary
update_dict = {'name': 'Samrat', 'age': 30}
my_dict.update(update_dict)
print("After update():", my_dict)

# 12. del - delete key
del my_dict['age']
print("After del 'age':", my_dict)

# 13. dict() - create dictionary
dict_created = dict(one=1, two=2, three=3)
print("dict() constructor:", dict_created)
