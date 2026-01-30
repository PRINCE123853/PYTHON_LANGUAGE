import os

# Directory path
path = "/"

# Get list of files and folders
contents = os.listdir(path)

# Print contents
for item in contents:
    print(item)
