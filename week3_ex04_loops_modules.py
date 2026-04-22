# Question 1 
fruits = ["apples","banana","cherry","date","elderberry"] # created the range 

for i in fruits : # used the for loop to print each list
  print(i)
# Question 1 end 

# Question 2 
count = 5 

while count>0 : 
  print(count)
  count -=1 
# Question 2 End 

# Question 3 
squares = [1,2,3,4,5,6,7,8,9,10]

for i in squares :
  print(i*i)

# Question 3 end 

# Question 4
import random  # Imported Random Module

colours = ["Red","Blue",'Orange','Yellow','Green','Purple','Pink','Brown'] # Created list 

for i in range(3) : #created for loop to display 3 results in range 
  print(random.choice(colours))  # Called on random function

# Question 4 end 

# Question 5

import math_operations # Imported the custom Module  


num1 = int(input("Please input a number "))  # created input values for numbers and operators 
num2 = int(input('Please input a number '))
operation = input("What is your operation? (+,*,/,-) ")


while num1 !="" and num2 != "" :  # created while loop by making sure the the varaibles arent empty
 if operation == '+' :         # if operation is selected use designated module 
  print(f'Your answer is: {math_operations.add(num1,num2)}')
 elif operation == '-' :
  print(f'Your answer is : {math_operations.subtract(num1,num2)}')
 elif operation == '*' : 
   print(f'Your answer is : {math_operations.multiply(num1,num2)}')
 else :
   print(f'Your answer is : {math_operations.divide(num1,num2)}')
 break  # stops while loop from running 

  









  
