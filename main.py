# a=int(input("Enter a Number: "))
# b=1
# for i in range(1,a+1):
#     b=i*b
# print(b)

def factorial(a):
   b=1 
   for i in range(1,a+1):
       b=i*b
   return b 
print(factorial(7))