# count = 1
# # while count < 11:
# #     if count == 5:
# #         count += 1
# #         break
# #     print(count)
# #     count += 1
# # if count < 20 :
# #     pass
# # names = ["yahya" , "marwa" , "ameera"]
# # name = {
# #     "id" : "2020",
# #     "name" : "yahya",
# #     "age" : 28
# # }

# # for key , value in name.items() :
# #     print(f"key is {key} => value is {value}")
    
# password = "1234"
# counter = 0
# # while counter <= 2 :
# #     user_pass = input("Enter Your password :")
# #     if user_pass == password :
# #         print("Access Granted")
# #         break
# #     if counter == 2 :
# #         print("Locked !!")
# #     counter += 1
# # for num in range(1,4):
# #     user_pass = input("Enter Your password :")
# #     if user_pass == password :
# #         print("Access Granted")
# #         break
# #     if num == 3 :
# #         print("Locked !!")

# # for num in range(1,51):
# #     if num %2 == 0 :
# #         print(f"numer {num} is even")
# #     else :
# #         print(f"numer {num} is odd")
# balance = 1000
# text = """
# ===== ATM  ====
# 1- Show Balance
# 2- Deposit Many
# 3- Withdrow Many
# 4- Exist
# """
# while True :
#     print(text)
#     ope = input("Enter Your Opration :")
#     if ope == "1":
#         print(f"Your Balance is {balance}")
#         print("*" * 50)
#     elif ope == "2":
#         new_balance = float(input("Enter Your Deposit Amount :"))
#         if new_balance <= 0:
#             print("Error : can't add balance less than zero")
#         balance += new_balance
#         print(f"Your Balance is {balance}")
#         print("*" * 50)
#     elif ope == "3" : 
#         new_balance = float(input("Enter Your Withdrow Amount :"))
#         if new_balance > balance:
#             print("Error : can't withdrow more than curent balance")
#         balance -= new_balance
#         print(f"Your Balance is {balance}")
#         print("*" * 50)
#     elif ope == "4" :
#         print("*" * 50)
#         break
#     else :
#         print("Wrong in your choise")

# def say_hello(name) :
#     return f"Welcome {name}"
















# result = say_hello("Marwa")
# print(say_hello("Ameera"))
# print(max(1,4,5,6))

def add(num1 , num2):
    return num1 + num2


result = add(10 , 15)
if result % 2 == 0 :
    print(f"result {result} is even")
else :
    print(f"result {result} is odd")
print(result)