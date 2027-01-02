# is a word in file and print whether it exits or not

with open("file6.txt", "r") as f:
    data = f.read()
    word = input("enter word that you wanna search : ")
    res = data.find(word)
    if(res != -1):
        print(f"yes '{word}' is present in file")
    else:
        print(f"no! '{word}' is not present in file")