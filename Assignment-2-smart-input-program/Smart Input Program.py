def get_valid_age():
    while True:
        try:
            age = int(input("Enter your age: "))
            if age <= 0 or age > 120:
                print("Please enter a realistic age.")
            else:
                return age
        except ValueError:
            print("Age must be a number.")


def categorize_age(age):
    if age < 13:
        return "a Child"
    elif age < 20:
        return "a Teenager"
    elif age < 35:
        return "a Young Adult"
    elif age < 60:
        return "an Adult"
    else:
        return "a Senior"


def main():
    print("=== Smart Input Program ===\n")

    name = input("Enter your name: ").strip().title()
    age = get_valid_age()
    hobby = input("Enter your hobby: ").strip().lower()

    category = categorize_age(age)

    print("\n--- Personalized Message ---")
    print(f"Hello {name}!")
    print(f"You are categorized as {category}.")
    print(f"Awesome! Enjoying {hobby} is a great hobby.")
    print("Keep learning and growing every day 🚀")


main()


"""
=== Smart Input Program ===

Enter your name: manju
Enter your age: 23
Enter your hobby: coding

--- Personalized Message ---
Hello Manju!
You are categorized as a Young Adult.
Awesome! Enjoying coding is a great hobby.
Keep learning and growing every day 🚀

"""