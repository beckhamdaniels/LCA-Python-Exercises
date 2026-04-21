# question 1 
x = 10 
y = 20  # storing a value in the variable 

x += 3  # assigning a value to the variable 
y *= 2 

result = x/y # calculating using arithmetic sequences 

print(result)# displaying the sum of the equation
# question 1 end 

# question 2 
a = 10
b = 4
c = 5

final_condition = (a > b) or (b % 2 == 0 and c <= a) # assigned the varaible with the conditions 

print(final_condition)
# question 2 end 
      
# question 3 
score = int(input("What is your score? "))

if score >= 90  :  # used if statements to define the different grades based on scores entered 
  print('You scored an A')
elif score >= 80 : 
  print("You scored a B") # displayed the grade based on score entered 
elif score >= 70 :
  print("You scored a C")
elif score >= 60 :
  print("You scored a D")
else :
  print ("You scored a F")
 #Question 3 end 

#question 4 
num1 = int(input("Please input a number "))  # asked the user for the first number 
num2 = int(input("Please input a different random number ")) # asked the user for the second number 

operation = input("Please input one of the follow operations (+, -, *, /) ")  # asked the user for the operation 

if operation == "+" :  # based on users choice of operation, stored the calculation in a variable 
  result = num1 + num2
  print(f"The answer to your sum is {result}")  # displayed the results stored in the varible 
elif operation == "-" :
  result = num1 - num2
  print(f"The answer to your sum is {result}")
elif operation == "*" :
  result = num1 * num2 
  print(f"The answer to your sum is {result}")
elif operation == "/" :
  if num2 == 0 :
    print ("You cannot divide by Zero")
  else:
    result = num1/num2
  print(f"The answer to your sum is {result}")
# question 4 end       


  



