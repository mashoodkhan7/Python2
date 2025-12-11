rent_amount = int(input('Enter Rent Amount = '))
food_ordered = int(input('Enter Amount of food ordered = '))
total_electricity_unit = int(input('Enter the amount spent on electricity '))
charge_per_unit = int(input('Enter the charge per unit '))
num_of_persons = int(input("Total Members staying in the flat "))

total_electricty_bill = total_electricity_unit*charge_per_unit

amount_per_person = (food_ordered+total_electricty_bill+rent_amount) // num_of_persons

print(f"Each Person will pay : {amount_per_person}")