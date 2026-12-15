name = "Ishant chaurasiya"
grade = 'a'

"""python strings are immutable, 
which means that they cannot be changed after they are created. 
However, you can create a new string that is a modified version of the original string."""

#string oprns
print(name.upper()) #converts string to uppercase
print(name.lower()) #converts string to lowercase
print(name.title()) #converts string to title case
print(name) #prints original string

print(name.find("ant")) #finds the index of the first occurrence of the substring "ant" in the string name
print(name.find('I'))

print(name.replace("Ishant", "Ish0nt"))
print(name.replace("chaurasiya", "Codes"))
print(name.replace("Ishant", "Ish0nt").replace("chaurasiya", "Codes")) #chaining of replace method
print(name.replace('a', '0', 1)) #syntax: string.replace(old, new, count) - replaces the first occurrence of 'a' with '0'

#check for presence
print("a" in name) #provides bool value