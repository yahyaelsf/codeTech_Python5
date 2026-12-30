# santance = input("Enter Your Santance :").lower()
# santance = "you takle to more people"
# voual = "aeiou"
# counter = 0
# for val in santance:
#     if val in voual :
#         counter +=1

# print(f"number of vouls in this santance is : {counter}")
# santance = "you takle to more people"
# count = 0 #starter piont
# voual = "aeiou"
# counter = 0
# while count < len(santance) : #condition
#     if santance[count] in voual :
#         counter +=1
#     count +=1 #counter

# print(f"number of vouls in this santance is : {counter}")

# counter = 1
# while counter <= 100 :
#     if counter % 3 == 0 and counter % 5 == 0 :
#         print(f"number {counter} => FizzBuzz")
        
#     elif counter % 5 == 0 :
#         print(f"number {counter} => Buzz")
#     elif counter % 3 == 0 :
#         print(f"number {counter} => Fizz")
        

#     counter +=1

# num = 5
# count = 1
# while count <=10 :
#     if count == 5 :
#         count +=1
#         continue
#     print(f"{count} * {num} = {count * num}")
#     count +=1


# def greeting(name="User"):
#     print(f"Welecome Deer. {name}")


# greeting("omar")

# def info(name , age , email="" ) :
#     print(f"""
#     my name is {name},
#     age is {age},
#     and my email is {email}
#     """)

# name = input("Enter Your Name :")
# age = input("Enter Your Age :")
# email = input("Enter Your Email :")
# info(name ,age ,email)
def calc(num1 , num2 , ope):
    # result = str(num1) + str(ope) + str(num2)
    result = f"{num1}  {ope}  {num2}"
    value = eval(result)
    print (value)

calc(5 , 10 , "*")
calc(10 , 5 , "-")
calc(5 , 10 , "+")
calc(10 , 5 , "/")