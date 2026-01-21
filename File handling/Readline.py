# with open("data.txt", "r") as f:
#     print(f.readline())
#     print(f.readline())


with open("errorLog.txt","r") as file:
    while True:
        line = file.readline()
        if not line:
            break
        if "WARNING" in line:
            print(line)