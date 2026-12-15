
# CODSOFT PYTHON INTERNSHIP
# TASK 3 - CUSTOM PASSWORD CREATOR

import string


# Function to check password strength
def check_password(password):

    score = 0

    if len(password) >= 8:
        score += 1
    else:
        print("Password must contain at least 8 characters.")

    if any(char.isupper() for char in password):
        score += 1
    else:
        print("Add at least one uppercase letter.")

    if any(char.islower() for char in password):
        score += 1
    else:
        print("Add at least one lowercase letter.")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        print("Add at least one number.")

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        print("Add at least one special character.")

    return score


# Main application
def main():

    print("================================")
    print("      CUSTOM PASSWORD CREATOR")
    print("================================")

    while True:

        print("\n1. Create Your Password")
        print("2. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            password = input("Enter your own password: ")

            print("\n----- PASSWORD ANALYSIS -----")

            score = check_password(password)

            if score == 5:
                print("\nPassword Strength: Strong")
                print("Your password meets all requirements.")

            elif score >= 3:
                print("\nPassword Strength: Medium")

            else:
                print("\nPassword Strength: Weak")

            print("Password is not stored or saved.")

        elif choice == "2":

            print("Thank you for using Custom Password Creator!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
