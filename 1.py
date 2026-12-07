def show_destinations():
    print("\n--------DESTINATIONS--------")
    print("1. Hyderabad")
    print("2. Bengalore")
    print("3. Mumbai")
    print("4. Delhi")
    print("5. Bogapuram")
    
    
def select_destination():
    choice = int(input("Enter your Destination: "))
    
    if choice == 1:
        return "Hyderabad"
    elif choice == 2:
        return "Bengalore"
    elif choice == 3:
        return "Mumbai"
    elif choice == 4:
        return "Delhi"
    elif  choice == 5:
        return "Bogapuram"
    else:
        return "Invalid Destination"
    
def select_class():
    print("\n------CLASS-------")
    print("1. Economy")
    print("2. Business")
    
    choice = int(input("Enter your Choice: "))
    
    if choice == 1:
        return "Economy"
    elif choice == 2:
        return "Business"
    else:
        return "Invalid class"
    

def calculate_fare(destination, travel_class, passengers):
    # Economy prices
    if travel_class ==  "Economy":
        
        if destination == "Hyderabad":
            price = 2000
        elif destination == "Bengalore":
            price = 2850
        elif destination == "Mumbai":
            price = 3250
        elif destination == "delhi":
            price = 4000
        elif destination == "Bogapuram":
            price = 2950
    #Business prices
    elif travel_class == "Business":
        if destination == "Hyderabad":
            price = 5000
        elif destination == "Bengalore":
            price = 6300
        elif destination == "Mumbai":
            price = 7000
        elif destination == "Delhi":
            price = 8000
        elif destination == "Bogapuram":
            price = 7500
    
    return  price * passengers

def calculate_tax(fare):
    tax = fare * 10 / 100
    return tax

def display_ticket(destination, travel_class, passengers, fare, tax):
    total = fare + tax

    print("\n========== BOOKING SUMMARY ==========")
    print("Destination :", destination)
    print("Class       :", travel_class)
    print("Passengers  :", passengers)
    print("Ticket Price: ₹", fare)
    print("Tax         : ₹", tax)
    print("Final Amount: ₹", total)
    print("=====================================")


# Main Program

show_destinations()

destination = select_destination()

travel_class = select_class()

passengers = int(input("Enter Passengers: "))

fare = calculate_fare(destination, travel_class, passengers)

tax = calculate_tax(fare)

display_ticket(destination, travel_class, passengers, fare, tax)