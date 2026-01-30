name = "Harry"

print(len(name))
print(name.endswith("rry"))
print(name.startswith("ha"))
print(name.startswith("Ha"))
print(name.capitalize()) #capitalize only 1st charactor


s = "hello world"
index = s.find("world")
print(index)  # Output: 6

# string.replace(old word, new word) – This function replace the old word with
# new word in the entire string.

s = "hello world"
replaced_string = s.replace("world", "python")
print(replaced_string)  # Output: "hello python"
