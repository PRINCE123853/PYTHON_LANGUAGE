"""
a= "a very long emails
emails = []
3 second

jab ham search karenge to bahut hi kam time ke liye RAM me aayega aur execution kahtam hote hi khatam ho jayyega matlab persist nhi karega but agr ham persist karana chahte hai to nonvolatile means HDD ka use karna hoga
RAM = Volatile(no persist) --> fast
HDD = Non Volatile(persist)  ---> slow
"""

#if in 9(File_I_O) directory
# f  = open("file.txt")


# if in python directory
f  = open("9(File_I_O)/file.txt")

#by default "r"  ---> this is mode of writing/reading
# f  = open("9(File_I_O)/file.txt", "r")
# f  = open("9(File_I_O)/file.txt", "w")


data = f.read()

print(data)
f.close()