temprature = int(input("Enter today's temprature in Celcius:"))

if temprature < 20:
    outfit = "Jacket"
    print("It is cold today.")
    print("Wear a", outfit)
else:
    outfit = "t-shirt"
    print ("It is warm today.")
    print ("Wear a,"outfit)

    is_raining = input("Is it raining today? (yes/no): ")

    if is_raining == "yes":
        print("Bring an umbrealla!")

        wind_speed = int(input("Enter the wind speed in km/h: "))

        if wind_speed > 30 :
            needs_windbreaker = "yes"
            print("It is windy today.")
            print ("No windbreaker needed over your" , outfit)

            has_puddles = input("Are there puddles on the ground? (yes/no): ")
            
        if  has_puddles == "yes":
            shoes = "boots"
            print("The ground is wet.")
            print("wear", shoes)
        else:
            shoes = "sneakers"
            print("The ground is dry .")
            print("Wear", shoes)

            print("")
            print("Weather check complete!")

            print("==== WEATHER OUTFIT PICKER ====")
            print("Temprature:", temprature)
            print("Outfit Chosen:", outfit)
            print("Raining:", is_raining)
            print("Windbreaker Needed:", needs_windbreaker)
            print("Shoes Chosen:", shoes)
            print("=========================")

            