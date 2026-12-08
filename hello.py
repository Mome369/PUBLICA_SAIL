# # Display a welcome banner
# print("=" * 40)
# print("    Welcome to My First Python Script")
# print("=" * 40)

# # Ask the user for their name
# name = input("Please enter your name: ")

# # Ask the user for their age
# age = input("Please enter your age: ")

# # Display a personalised message
# print("\nHello,", name + "!")
# print("You are", age, "years old.")
# print("Welcome to Python Programming!")


from functions import *

km = int(input("Enter distance in kilometres : "))
kg = int(input("Enter mass in kilograms : "))
F = int(input("Enter temperature in Fahrenheit : "))

print(f"Converting {km} kilometres to miles : {km_to_ml(km)}")
print(f"Converting {kg} kilograms to grams : {kg_to_g(kg)}")
print(f"Converting {F} Fahrenheit to Kelvin : {F_to_K(F)}")
