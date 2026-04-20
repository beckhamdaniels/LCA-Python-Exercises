name = input("What is your Name? ") # Question 1 beginning 

age = input("How old are you? ")

print("Hi " + name +", you are " + age + ". Welcome to life choices") # Question 1 end 

#Question 2 beginning 
length = int(input("What is the length of the rectangle? ")) #converted the length of the rectangle from string input to an int variable 


width = int(input("What is the width of the rectangle? ")) #converted the width of the rectangle from string input to an int variable 


area = length * width # Calculated using the integers

print(f"The area of the rectangle is {area} cm.") # converted the area to str as we cant add str and int together 
# Question 2 end 

#Question 3
temp_celsius = float(input("Enter the temperature in Celcius ")) # Stored the temperature input as float 
print(temp_celsius) # Displayed the amount the user entered 

temp_farenheit = (temp_celsius * 9/5) + 32  #converted the temperature from Celsius to Farenheit

print("The temperature in Farenheit is: " + str(round(temp_farenheit,2))) #displayed the temperature in farenheit to 2 decimal points 


