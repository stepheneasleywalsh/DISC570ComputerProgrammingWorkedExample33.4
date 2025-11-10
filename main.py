import csv
import os

details = []

if os.path.exists("personalinfo.csv"):
    # Read details from the CSV file
    with open("personalinfo.csv", encoding="utf-8-sig") as f:
        csvRead = csv.reader(f)
        for row in csvRead:
            details.append(row[0])

    # Prompt for login
    print("Welcome, please login,", details[0])
    email = input("Email: ")
    password = input("Password: ")

    # Check credentials
    if email == details[1] and password == details[2]:
        print("Welcome")
    else:
        print("Invalid")
else:
    # First-time setup
    print("Thank you for installing me. Please enter your information.")
    name = input("Name: ")
    email = input("Email: ")
    password = input("Password: ")

    f = open("personalinfo.csv", "w")
    f.write(name + "\n")
    f.write(email + "\n")
    f.write(password)
    f.close()