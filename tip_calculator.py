def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That is not a valid number. Please try again. ")


def get_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value>0:
                return value
            else:
                print("Please enter a positive whole number.")
        except ValueError:
            print("That is a not a positive number. Please try again.")

def tip_calculator():
    print ("Let's calculate the tip!")
    
    bill_amount = get_float("Enter the bill amount: $") #gather datas
    tip_percentage= get_float("Enter the percentage of tip:")

    total_tip_amount = (tip_percentage/100 *bill_amount) #calculate datas
    bill_total = bill_amount + total_tip_amount


    split_bill_question = str(input("will you be splitting the bill? (yes/no): ")).lower() #splitting bills

    split_per_person = None
    if  split_bill_question == "yes":
        split_amount_people= get_int("How many people are splitting the bill? :")
        split_per_person = bill_total/ split_amount_people
    
    #printing all statistics
    print("\n---Final Summary---") 
    print(f"Total tip : ${total_tip_amount:.2f}")
    print(f"Total fees, including tips is: ${bill_total:.2f}")
    if split_per_person:
        print(f"Each person will pay: ${split_per_person:.2f}")

tip_calculator()