file = open("sample.txt", "w")
file.write("Hello! Welcome to File Handling in Python.\n")
file.write("This file is created for a Codingal project.\n")
file.close()

file = open("sample.txt", "r")
print("Reading the file:")
print(file.read())
file.close()

file = open("sample.txt", "a")
file.write("This line was added later using append mode.\n")
file.close()

file = open("sample.txt", "r")
print("\nFile after appending:")
for line in file:
    print(line)
file.close()
