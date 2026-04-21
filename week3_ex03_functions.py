#question 1 
def greet () :  
  print("Hello, World!") # defined the function 

greet() #called upon the funtion 
# Question 1 end 

# Question 2 
def personlized_greeting(name) :  #defined the funtion with a parameter 
  print("Hello " + name + ', How are you today ?')

personlized_greeting("Beckham")  # caled upon the funtion and told it what the parameter is 
# Question 2 end 

#Question 3 
def square (number) :  #defined the funtion and a paramater 
  return f"The sqaure of the number is {number*number}"  #defined what to return 

print(square(5))  # Called upon the funtion 
# Question 3 end 


# Question 4 
def rectangle_area (length,width) : 
  return f"The area of the rectangle is {length*width}cm"

print(rectangle_area(4,5))
# Question 4 End 

# Question 5 

def apply_operation (func,number) :  #Defined the functions 
  return func(number)

def double (number  ) :
  return number*2

print (f"Double the number is: {apply_operation (double,7)}")  

print(apply_operation(square,3))
# Question 5 End 
  


