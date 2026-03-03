import secrets
import string
import json
import os

file_name = "password_data.json"
password_vault = {}

def load_file():
    global password_vault
    if os.path.exists(file_name):
        try:
            with open (file_name, "r") as file:
                password_vault = json.load(file)
        except:
            print("File not found")

def save_file():
    with open (file_name, "w") as file:
        json.dump(password_vault, file, indent = 4)

def password_generator():
    password = ""
    characters = ""
    print("--------Let's generate a password--------")
    while True:
        length_input = input("Enter the length required for the password: ")
        try:
            length = int(length_input)
            print("Let's move on to the next step!!")
            break
        except ValueError:
            print("Please enter a valid number")


    while True:
        required = input("Enter the requirments (letter (l), numbers (m) or both (b)): ")
        if required.lower() == "l":
            characters += string.ascii_letters
            break
        elif required.lower() == "n":
            characters += string.digits
            break
        elif required.lower() == "b":
            characters += string.ascii_letters
            characters += string.digits
            break
        else:
            print("Please enter a valid input")

    s_requirment = input("Do you need to include special characters (y/n): ")
    if s_requirment == "y":
        characters += string.punctuation

    for i in range(length):
        password += secrets.choice(characters)

    print("---------You Password if ready---------")
    print(f"----------" + password + "------------")
    return password

def save_password(password):
    name = input(f"Where do you want to save the password {password}:")
    password_vault.update({name: password})
    return password_vault[name]

def search_password():
    print("Let's search for an already excisting password")
    name = input("What's the password used for?")
    return f"The information is {password_vault.get(name, 'Not found')}."


def main():
    load_file()
    print("Welcome to Password No Prob Terminal")
    print("How can we help you:")
    print("     1. Generate a password \n     2. Save a password \n     3. search a password ")

    choice_continue = "y"
    while (choice_continue.lower() != "n"):
        choice = input("Enter your choice: ")
        if choice == "1":
            password_generator()
            print("The password is generated successfully")
        elif choice == "2":
            need = input("Please type in the password you want to save: ")
            save_password(need)
            print("The password is saved successfully")
        elif choice == "3":
            print(search_password())
        else:
            print("Please enter a valid input")

        new_choice = input("Do you want to continue using our service (y/n): ")
        choice_continue = new_choice.lower()
    print(password_vault)
    print("Thanks for using Password No Prob Terminal")
    print("-------------Come back soon!--------------")
    save_file()


if __name__ == "__main__":
    main()
