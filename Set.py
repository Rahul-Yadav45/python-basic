# set1 = {12,34,32,45,56}
# print(type(set1))
# no one value match in two set values not print
set2 = set("abbcdmn")
set3 = set("aeioupd")
set4 = set2 - set3
print(set4)

# all values print all two  set
set5  = set2 | set3
print(set5)

set5  = set2 & set3
print(set5)

# both set are not common value

set5 = set2 - set3

print(set5)