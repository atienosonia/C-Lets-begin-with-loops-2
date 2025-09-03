units = int(input("Please enter the number of units consumed: "))

if (units < 50):
    amount = units * 2.60
    surcharge = 25
elif (units > 50 and units < 100):
    amount = units * 3.25
    surcharge = 35
elif(units > 100 and units < 200):
    amount = units * 5.26
    surcharge = 45
else:
    amount = units * 8.45
    surcharge = 75

# total electricity bill
total_amount = amount + surcharge
print(f"\nElectricity Bill: {total_amount: .2f}")