# name = "yahya el saftawi"
# n = len(name)
# # Slicing  القطع 
# # print(name[:n])
# list = name.split() # ["yahya" , "el" , "saftawi"]
# new_string = "-".join(list)
# print(new_string)
# text = "weclome in python cource" # => "Welcome-In-Python-Cource"
# text = "weclome in python cource"
# text1 = text.title().replace(" ","-")
# print(text1)
# x = email.find("@")
# x1 = email.find(".")
# username = email[:x]
# gmail = email[x +1 : x1]
# com = email[x1+1 :]
# print(username)
# print(gmail)
# print(com)
email = input("Enter Your email :")
list1 = email.split("@")
username = list1[0]
list2 = list1[1].split(".")
gmail = list2[0]
com = list2[1]
print(username)
print(gmail)
print(com)