with open("newfile.txt","r") as file:
    for lines in file:
        print(lines.strip())