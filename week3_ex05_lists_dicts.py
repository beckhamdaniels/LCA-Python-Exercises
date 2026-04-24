## question 1 

fruits = ["Strawberry","Banana","Apple","Orange"]  # Created List 

fruits.append("Blueberry")  # Added a fruit 

fruits.insert(0 ,"Kiwi")   # Inserted fruit to beginning 

fruits.remove("Apple")  # removed a fruit 

print(fruits)  # printed modified list 

# Question 1 End 

# Question 2 

num = [1,2,3,4,5]  # Created list with 1-5

num2 = [1,4,9,16,25]  # Created list with the numbers squared 

sum = sum(num)  # Used built in sum func for the sum of original list 
number_num = len(num)  # Used built in len function to determine number of items in list 
average_num = sum/number_num  # average = Sum/Total number of items 

print(f"The sum of the numbers is: {sum}")   # Displayed Sum of numbers 
print(f"The average of the number is: {average_num}")  # Displayed Average of numbers 

# Question 2 End 

# Question 3 

count_cap = {
  "Afghanistan" : "Kabul",
  "Bahamas" : "Nassau",
  "South Africa" : "Pretoria",
  "Germany" : "Berlin"
}  # Created the Dictionary 

count_cap["France"] = "Paris"  # Added a new country-capital pair

count_cap["South Africa"] = "Cape Town"  # Updated a capital of an Existing country

del count_cap["Afghanistan"]  # deleted a country-capital pair 

print(count_cap)  # printed modified dictionary 

# Question 3 end 

# Question 4 

fruit_col = {
  "Strawberry" : "Red",
  "Apple" : "Green",
  "Orange" : "Orange",
  "Banana" : "Yellow"
}   # Created the dictionary 

print(fruit_col.keys())  # used the Key function to display only the keys 

print(fruit_col.values())  # used the items function to display only the Values 

for fruit, colours  in fruit_col.items() :   # used a for loop and 2 variables to store the value and key respecively 
  print(f"{fruit} : {colours}")  # Printed the variables 

search = input("What fruit are you looking for? ")  # Asked which fruit colour we are looking for 

if search in fruit_col :  # used if statement to search dictionary for given fruit 
    print(fruit_col[search])  # displayed only the value for the given fruit 
else : 
   print("Sorry we do not have that fruit colour")  # If we dont have it display a message that we dont have it 

#  Question 4 End 