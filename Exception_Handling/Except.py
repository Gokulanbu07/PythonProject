try:
    value = int(input("Enter a number: "))
    total_amount = 200 / value
    print(total_amount)
    print("Success!")
except Exception as e :
    print("Error" ,e)

