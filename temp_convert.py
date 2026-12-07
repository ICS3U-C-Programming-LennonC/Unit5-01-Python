#!/usr/bin/env python3
# Created By: Lennon Cehajic
# Date: December 1st, 2026
# This program calculates the temperature in fahrenheit from celsius entered by the user.


def calculate_temp():
    # Get the user temp in celsius.
    user_temp = input("Enter the temperature in celsius: ")

    # Convert the data to a float.
    temp_cel = float(user_temp)

    # Convert the temperature to fahrenheit.
    temp_fah = (9 / 5) * temp_cel + 32

    # Display temperature in fahrenheit.
    print("{} degrees celsius is {:.2f} degrees fahrenheit".format(temp_cel, temp_fah))


def main():
    # Call the calculate_temp function
    calculate_temp()


if __name__ == "__main__":
    main()
