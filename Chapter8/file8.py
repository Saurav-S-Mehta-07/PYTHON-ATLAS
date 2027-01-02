# find in which line of the file does the word occur first.

def find_line_of_word(word):
    with open("file6.txt","r") as f:
        line_no = 1
        flag = True
        for line in f.readlines():
            res = line.find(word)
            if(res!=-1):
                print(f"{word} found in line {line_no}")
                flag = False
                break
            line_no = line_no + 1

        if flag == True:
            print(f"{word} isn't present in the file")


word = input("enter word : ")
find_line_of_word(word)
