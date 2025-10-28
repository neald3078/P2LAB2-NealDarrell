# Darrell Neal II
# Date: 10/28/2025
# Assignment: P2LAB2
# Description: Program that uses a dictionary to store vehicle MPG values, allows the user to select a vehicle, and calculates gas needed for a trip.


vehicle_mpg = {
    "Camaro": 18.21,
    "Prius": 52.36,
    "Model S": 110,
    "Silverado": 26
}

keys = vehicle_mpg.keys()
print("Available vehicles:")
print(keys)

vehicle = input("Enter a vehicle from the list above: ")

if vehicle in vehicle_mpg:
    mpg = vehicle_mpg[vehicle]
    print(f"The {vehicle} gets {mpg} miles per gallon.")

    miles = float(input("Enter the number of miles you will drive: "))
                  
    gallons_needed = miles / mpg

    print(f"{gallons_needed:.2f} gallon(s) of gas are needed to drive the {vehicle} {miles} miles.")
else:
    print("Error: Vehicle not found in the dictionary. Please check capitalization and spelling.")
