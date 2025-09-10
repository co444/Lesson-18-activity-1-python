try:
    num = int(input("Enter an number: "))
    print(f"The number entered is {num}")
except ValueError as ex:
    print(f"exception: {ex}")