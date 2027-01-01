# dictionary

dict = {
    "name" : "saurav",
    "cgpa" : 9.7,
    "marks" : [98, 98, 100]
}
print(dict)

print(dict["name"])
print(dict["cgpa"])

dict["city"] = "mumbai"

print(dict)

print(type(dict))
print(dict.get("username"))

# empty dict
empty_dict = {}
print(empty_dict, type(empty_dict))

empty_dict["name"] = "saurav"
print(empty_dict)