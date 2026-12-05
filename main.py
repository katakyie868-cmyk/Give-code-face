#Prepaid Electricity Calculator
print("Welcome to KT's Prepaid Electricity Calculator")
#Warning about minimum amount
min_amount = 500
print("Before we get started the minimum amount you can pay is GHS ", min_amount)
amount = float(input("How much are you paying for electricity today? "))
#Checking if amount input meets the requirement
if amount >= min_amount: 
    #Awarding a bonus       
    bonus = 10/100 * amount
    print("You were rewarded with a bonus of GHS ", bonus, "on us!")
    #Calculating total amount for electricity units
    total_amount = amount + bonus
#Checking the company for different pricing of units     
    company = input("Which electricity company are you using? (VRA/ECG) ").upper()                                                     
    if company == "VRA":
        units = (total_amount * 35)
        print("You will get ", units, " units if you pay GHS ", amount, " to VRA ")
    if company == "ECG":
        units = (total_amount * 38)
        print("You will get ", units, " units if you pay GHS ", amount, " to ECG ")
    elif company != "VRA" and company != "ECG":
        print("Still developing the system!, we don't support this company yet ")  
#Blocking request when minimum is not met        
else:
    print("Sorry, we cannot process this request because your money is less than GHS ", min_amount)
 #Final message to user
print("Thanks for using our service, come back next time!")