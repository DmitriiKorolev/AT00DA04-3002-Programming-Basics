# def greeting():
#     print("Hello,  world!")
#     return None
# greeting()

# def count_to_three():
#     print("1")
#     print("2")
#     print("3")
#     return None
# count_to_three()
# def show_math():
#     a=5
#     b=3
#     result=a+b
#     return result
# a=show_math()
# print(a)

# def greet_name(name):
#     print(f"hello {name}")
#     print(f"what you doing {name}")
#     return None
# greet_name("John")

# def double_number(num):
#     print(num*2)
#     return None
# double_number(4)
# double_number(5)

# def create_greeting(name):
#     gret=f"Hello {name}, how are you?"
#     return gret
# result=create_greeting("Alec")
# print(result)

# def calculate_sum(a,b):
#     sum=a+b
#     return sum
# result=calculate_sum(7,6)
# print(f"sum: {result}.")

# def check_age(age):
#     if age>18:
#         return "Child"
#     else:
#         return "Adult"
# result=check_age(7)
# print(result)
# def is_even(num):
#     if num%2==0:
#         return "Even"
#     else:
#         return"Odd"
# user_number=int(input("Insert number"))
# result= is_even(user_number)
# print(result)
# def calculate_list_sum(num):
#     a=0
#     for i in num:
#         a+=i
#     return a
# result=calculate_list_sum([10,20,30])
# print(result)

def find_max(num):
    maximum=num[0]
    for i in num:
        if i>maximum:
            maximum=i
    print (maximum)


        
find_max([1,2,3,4,5])