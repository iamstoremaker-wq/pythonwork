print("====Atm Cash Dispenser====\n")
total_100 = total_50 = total_20 = total_10 = total_5 = total_1 = 0
customers_served = 0
total_dispensed = 0

serving = True
while serving:
    name = input("Enter Customer name:")
    amount = int(input(f"Hello {name}! Enter withdrawl amont: "))
    if amount <=0:
       print("invalid amount. Please Enter a valid amount.\n")
       continue 

    print(f"\nDispensing {amount} units for {name}:")
    remaining = amount
    idx = 1
    while idx <= 6:
        if idx == 1: value = 100
        elif idx == 2: value = 50
        elif idx == 3: value = 20
        elif idx == 4: value = 10
        elif idx == 5: value = 5
        else : value = 1
        count = remaining // value
        if count > 0:
            print(f" {count} x {value}- unit note(s) = {count*value} ")
            remaining -= count*value
            if value == 100: total_100 += count        
            elif value == 50: total_100 += count        
        
     
    