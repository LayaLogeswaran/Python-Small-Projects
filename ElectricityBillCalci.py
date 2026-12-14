while True:
    print("Welcome to the Electricity Bill Calculator")
    print("Enter 1 to continue or 0 to terminate")
    n = int(input())
    if n == 0:
        print("Thank you!")
        break
    elif n == 1:
        print("Please enter the number of units consumed:")
        units = float(input())
        bill = 0
        if units < 0:
            print("Invalid input. Please enter a positive number.")
        elif units <= 500:
            if units <= 200:
                bill += 0
            elif units >= 201 and units <= 400:
                bill = (units - 200) * 4.95
            else:
                bill = 200 * 4.95 + (units - 400) * 6.65
        else:
            if units >= 101 and units <= 400:
                bill = (units - 100) * 4.95
            elif units >= 401 and units <= 500:
                bill = 300 * 4.95 + (units - 400) * 6.65
            elif units >= 501 and units <= 600:
                bill = 300 * 4.95 + 100 * 6.65 + (units - 500) * 8.80
            elif units >= 601 and units <= 800:
                bill = 300 * 4.95 + 100 * 6.65 + 100 * 8.80 + (units - 600) * 9.95
            elif units >= 801 and units <= 1000:
                bill = 300 * 4.95 + 100 * 6.65 + 100 * 8.80 + 200 * 9.95 + (units - 800) * 11.05
            else:
                bill = 300 * 4.95 + 100 * 6.65 + 100 * 8.80 + 200 * 9.95 + 200 * 11.05 + (units - 1000) * 12.15
        if units >= 0:
            print("Your electricity bill is: Rs.", round(bill, 2))
    else:
        print("Invalid choice. Enter 1 or 0.")

    