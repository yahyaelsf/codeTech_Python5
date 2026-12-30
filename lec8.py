# def info(**kwargs):
#     result = ""
#     for key , value in kwargs.items():
#         result += f"the key is {key} => {value} \n"
#     return result

# user = {
#     "id" : "102030",
#     "mobile" : "0599141212",
#     "age" : 28
# }
# value = info(**user)
# print(value)
# x = 3.6
# rsult = round(x)
# def roundd(num):
#     if num % 1 >= 0.5 :
#         return int(num + 1)
#     else : 
#         return int(num)

# x = roundd(3.1)
# args => arguments
# x = 10
# def add(*nums):
#     sum = 0 
#     for item in nums:
#         sum +=item
    
#     return sum /len(nums)


# list1 = [10 , 15 , 20 , 30 , 40]
# print(add(*list1))
# print(add(10 , 15 , 20 , 30 , 40))
# print(max(10 , 15 , 20 , 30))
# nums = []
# while True :
#     num = int(input("Enter Number :"))
#     nums.append(num)
# nums = [10 , 20 , 30]
# def max(*nums):
#     max = 0
#     for indx , val in enumerate(nums) :
#         if indx < len(nums) - 1 :
#             if nums[indx] >  nums[indx + 1] :
#                 max = nums[indx]
#             else :
#                 max = nums[indx + 1]
#         else :
#             return max
#     return max


# result = max(10 , 2 , 15 ,7 , 30)
# print(result)
# number = 5
# def fact(n):
#     if n==1 :
#         return n
#     else :
#         return n * fact(n-1)

# result = fact(number)
# print(result)

def add(num1 , num2) :
    return num1 + num2

result = lambda num1 , num2 : num1 + num2
print(result(10,20))