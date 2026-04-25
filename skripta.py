# Create a phyton script that checks password strength based on length, digits, uppercase and lowercase letters and special characters. Print Weak, Medium or Strong using colorama and give one improvement suggestion
from colorama import Fore, Style
import re

def check_password_strength(password):
    if len(password) < 8:
        return "Weak"
    elif not re.search("[a-z]", password):
        return "Weak"
    elif not re.search("[A-Z]", password):
        return "Weak"
    elif not re.search("[0-9]", password):
        return "Weak"
    elif not re.search("[!@#$%^&*()_+]", password):
        return "Weak"
    else:
        return "Strong"

def give_improvement_suggestion(password):
    if len(password) < 8:
        return "Add more characters"
    elif not re.search("[a-z]", password):
        return "Add lowercase letters"
    elif not re.search("[A-Z]", password):
        return "Add uppercase letters"
    elif not re.search("[0-9]", password):
        return "Add digits"
    elif not re.search("[!@#$%^&*()_+]", password):
        return "Add special characters"
    else:
        return "Password is strong enough"

password = input("Enter password: ")
strength = check_password_strength(password)
print(Fore.GREEN + "Password strength: " + Style.RESET_ALL + strength)
improvement_suggestion = give_improvement_suggestion(password)
print(Fore.YELLOW + "Improvement suggestion: " + Style.RESET_ALL + improvement_suggestion)
