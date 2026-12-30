# user = {
#     "id" : "12345",
#     "name" : "yahya"
# }
# print(user.items())
# age = 30
# if age >=50 and age <= 100 :
#     print("You are old man")
# elif age >= 18 and age < 50 :
#     print("You can access")
# else :
#     print("You are under age")

# fav = ["coffe" , "meat" , "sald"]
# print("""
# 1- add to faveriate
# 2- edit item in faveriate
# 3- delete from faverate
# """)
# ope = int(input("choise your operation :"))
# if ope == 1 :
#     new_item = input("Enter Your new item :")
#     fav.append(new_item)
#     print("New item add successfully")
# elif ope == 2 :
#     item = input("Enter Your item :")
#     if item in fav :
#         indx = fav.index(item)
#         new_item = input("Enter Your new item :")
#         fav[indx] = new_item
#         print(" item edit successfully")
#     else :
#         print("item not exist")
# elif ope == 3 :
#     item = input("Enter Your item :")
#     if item in fav :
#         fav.remove(item)
#         print("item deleted successfully")
#     else :
#         print("item not exist") 
# else :
#     print("Your Choise not exist")


# print(fav)

# """
# 3 input (num1 , num2 , operation )
# """
# if operation == "+":
    
#     result = int(num1) + int(num2)
#     print(result)
# elif operation == "-":
#     result = int(num1) - int(num2)
#     print(result)
# elif operation == "*":
#     result = int(num1) * int(num2)
#     print(result)
# elif operation == "/":
#     result = int(num1) / int(num2)
#     print(result)
# else :
#     print("Not Found")
# num1 = int(input("Enter your first number"))
# operation = input("Enter your operation")
# num2 = int(input("Enter your second number"))
# match operation :
#     case "+" :
#         result = num1+ num2
#         print(result)
#     case "*" :
#         result = num1* num2
#         print(result)
#     case "/" :
#         result = num1/ num2
#         print(result)
#     case "-" :
#         result = num1- num2
#         print(result)
#     case __ :
#         print("Not Found")

# starter piont
# condition 
# counter
# count = 1
# while count <= 10 :
#     print(count)
#     count = count + 1
fav = ["coffe" , "meat" , "sald"]
count = 0
while count < len(fav) :
    print(f"fivarite number is {count + 1} and value is {fav[count]}")
    count += 1