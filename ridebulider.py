print("=========================================")
print("        Welcome to Ride Builder!         ")
print("=========================================")
print()

print("Step 1: Pick your vehicle")
print("  1 - Bike")
print("  2 - Car")
print()

choice = int(input("Enter 1 or 2: "))
print()

if choice == 1:
    print("Step 2: Pick your bike type")
    print("  1 - Scooty")
    print("  2 - Mountain Bike")
    print()

    bike_choice = int(input("Enter 1 or 2: "))
    if bike_choice == 1:
        print("You built a Scooty!")
    elif bike_choice == 2:
        print("You built a Mountain Bike!")
    else:
        print("Invalid bike choice.")

elif choice == 2:
    print("Step 2: Pick your car type")
    print("  1 - Hatchback")
    print("  2 - Sedan")
    print()

    car_choice = int(input("Enter 1 or 2: "))
    if car_choice == 1:
        print("You built a Hatchback!")
    elif car_choice == 2:
        print("You built a Sedan!")
    else:
        print("Invalid car choice.")

else:
    print("Invalid vehicle choice.")
