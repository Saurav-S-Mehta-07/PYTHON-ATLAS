# nested dictionary

student = {
    "name" : "saurav",
    "score" : {
        "chem" : 98,
        "phy" : 97,
        "math":95
    }
}

print(student["name"])
print(student["score"])
print(student["score"]["math"])