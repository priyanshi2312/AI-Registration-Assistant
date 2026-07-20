import json
import os
import random

from utils.validation import (
    validate_name,
    validate_email,
    validate_phone,
    validate_year
)

from entity_extractor import (
    extract_name,
    extract_email,
    extract_phone
)


class Registration:

    def __init__(self):
        self.student = {}

    def collect_details(self):

        print("\n========== Internship Registration ==========\n")

        # Registration ID
        self.student["registration_id"] = "REG" + str(random.randint(1000, 9999))

        # Name
        while True:
            name = input("Enter your Full Name : ")

            if validate_name(name):
                self.student["name"] = name
            break

            print("❌ Invalid Name. Use only letters and spaces.")

        # Email
        while True:
            email = input("Enter your Email : ")

            if validate_email(email):
                self.student["email"] = email
                break

            print("❌ Invalid Email.")

        # Phone
        while True:
            phone = input("Enter your Phone Number : ")

            if validate_phone(phone):
                self.student["phone"] = phone
                break

            print("❌ Phone number must contain exactly 10 digits.")

        # College
        self.student["college"] = input("Enter your College Name : ")

        # Branch
        self.student["branch"] = input("Enter your Branch : ")

        # Year
        while True:
            year = input("Enter your Current Year : ")

            if validate_year(year):
                self.student["year"] = year
                break

            print("❌ Enter only 1, 2, 3 or 4.")

        # Skills
        self.student["skills"] = input("Enter your Skills (comma separated) : ")

        return self.student

    def show_summary(self):

        print("\n========== Registration Summary ==========\n")

        for key, value in self.student.items():
            print(f"{key.title()} : {value}")

    def save_registration(self):

        filename = "data/registrations.json"

        registrations = []

        if os.path.exists(filename):

            with open(filename, "r") as file:

                try:
                    registrations = json.load(file)

                except json.JSONDecodeError:
                    registrations = []

        registrations.append(self.student)

        with open(filename, "w") as file:
            json.dump(registrations, file, indent=4)

        print("\n✅ Registration Saved Successfully!")

    def start_registration(self):

        self.collect_details()

        self.show_summary()

        choice = input("\nConfirm Registration? (yes/no) : ").lower()

        if choice == "yes":

            self.save_registration()

            print(f"\n🎉 Congratulations {self.student['name']}!")
            print(f"Your Registration ID is {self.student['registration_id']}")

        else:
            print("\nRegistration Cancelled.")


if __name__ == "__main__":

    registration = Registration()
    registration.start_registration()



if __name__ == "__main__":

    registration = Registration()

    registration.start_registration()