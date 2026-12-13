#Kason Bui
#Learned to properly use while loops
#Struggled to use while loops 

#Gathers proper data for deposit
while True:
    try:
        get_deposit = float(input("Enter a deposit: "))
        if get_deposit > 0:
            break
        else:
            print("Input must be a positive numeric value.")
    except ValueError:
        print("Input must be a positive numeric value.")

#Gathers proper data for interest rate
while True:
    try:
        get_interest_rate = float(input("Enter interest rate: "))
        if get_interest_rate > 0:
            break
        else:
            print("Input must be a positive numeric value.")
    except ValueError:
        print("Input must be a positive numeric value.")

#Gathers proper data for months
while True:
    try:
        get_months = int(input("Enter a number of months: "))
        if get_months > 0:
            break
        else:
            print("Input must be a positive numeric value.")
    except ValueError:
        print("Input must be a positive numeric value.")

#Gathers proper data for goals
while True:
    try:
        getGoal = float(input("Enter a goal: "))
        if getGoal >= 0:
            break
        else:
            print("Input must be a positive numeric value.")
    except ValueError:
        print("Input must be a positive numeric value.")

#Creates variables for monthly interest rate and account balance
monthlyInterest_rate = getInterestRate / 12
accountBalance = getDeposit

#Creates variables for months
#One for # of months displayed and a total month for goal
monthsPassed = 0
totalMonthsPassed = 0

#Number of months displayed with monthly interest
#Loops and adds 1 to a month passed counter
while getMonths > 0:
    monthsPassed += 1
    totalMonthsPassed += 1
#Balance increases by monthly interest rate each loop
    accountBalance *= (1 + monthlyInterest_rate / 100)
    print(f"Month: {months_passed} Account is: $ {account_balance:,.2f}")
#Will not repeat when reached the months inputted
    if monthsPassed == getMonths:
        break

#Continues repeating but no display
#Adds to total months
#How lomg it will take for balance to reach goal
while account_balance < get_goal:
    totalMonths_passed += 1
    accountBalance *= (1+ monthlyInterestRate / 100)
#Stops repeating when reaching goal and prints final statment of month requirement to reach goal
    if accountBalance >= getGoal:
        print(f"It will take {total_months_passed} months to reach the goal of $ {get_goal:.2f}")
