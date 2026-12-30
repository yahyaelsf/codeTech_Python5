# list 
favourite = ["chips" , "kola" , "sald" , "coffe" , ["apple" , "banana"]]
# add to list 
# 1- append()
# names.append(12)
# insert
# names.insert(1 ,"ali")
# delete element from list 
# names.pop(1)
# names.remove("ahmed")
# indx = names.index("ahmed")
# names[indx] = "newvalue"
# print(names)
# print("kolaa" in favourite)
# tuple 
# fav = tuple(favourite)
# print(type(fav))
# set 
# set1 = {1 , 2 , 4 , 4, 5 ,6 , 1.5}
# set2 = {1 , 3 , 4,7 , 8}
# set1.add(10)
# print(set1)

user = {
    "id" : "404024234",
    "name" : "yahya",
    "age" : 28,
    "isStudent" : False,
    "skills" : ["python" , "php" , "js" , "html"],
    "email" : "ali@gmail.com"
}
# add to dictionary :
moreInof = {
    "city" : "gaza" ,
    "country" : "Palestine"
}
user.update(moreInof)