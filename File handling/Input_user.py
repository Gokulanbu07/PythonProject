input_user = input("Enter the feed back please : ")

with open("user_feedback.txt","w") as file:
    file.write(input_user + "\n")

print("Thank you for the feed back")

