has_card = False
has_cash = True

print(has_card or has_cash)

is_logged_in = True

print(not is_logged_in)

#atm eligible checker
balance = 10000
withdraw = 5000

print(withdraw > 0 and withdraw <= balance)

#student scholarship eligibility checker
marks = float(input("Enter marks: "))
attendance = float(input("Enter attendance: "))

eligible = marks >= 85 and attendance >= 75
print("scholarship Eligible:", eligible)

#identity operators
a = None

print(a is None)
print(a is not None)
#bitwise operators
a = 5
b = 3

print(a & b)
print(a | b)
print(a ^ b)
#electricity city bill calculator
units = int(input("Enter electricity units: "))

rate = 6

bills = units * rate
print("Electricity Bill:", bills)

#travel expence calculator
travel = float(input("Travel expence: "))
food = float(input("food expence: "))
hotel = float(input("Hotel expence: "))

total = travel + food + hotel

print("Total Expence:", total)