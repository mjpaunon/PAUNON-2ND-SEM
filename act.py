user_input1= float(input("Enter 1st number:"))
user_input2= float(input("Enter 2nd number:"))

print("1. Multiplication")

print("2. Division")
print("3. Addition")
print("4. Subtraction")

user_input3= int(input("Choose an operation:"))
if user_input2 >1 and user_input3 == 4:
        print("cannot divided by 0:", input("Enter a number again"))
elif user_input3 == 1:
    print(user_input1, "*", user_input2, "=", user_input1 * user_input2)
elif user_input3 == 2:
    print(user_input1, "/", user_input2, "=", user_input1 / user_input2)
elif user_input3 == 3:
    print(user_input1, "+", user_input2, "=", user_input1 + user_input2)
elif user_input3 == 4:
        print(user_input1, "-", user_input2, "=", user_input1 - user_input2)
else:
    print("error")
