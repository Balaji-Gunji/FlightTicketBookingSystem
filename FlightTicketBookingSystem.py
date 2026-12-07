def show_destinations():
    print("________Destinations________")
    print("1.Hyderabad")
    print("2.Bangalore")
    print("3.Mumbai")
    print("4.Delhi")

show_destinations()

def select_destinations():
    destination = int(input("Select your destination (1-4): "))
    if destination == 1:
        return "Hyderabad"
    elif destination == 2:
        return "Bangalore"
    elif destination == 3:
        return "Mumbai"
    elif destination == 4:
        return "Delhi"
    else:
        print("Invalid selection. Please try again.")
        return select_destinations()

selected_destination = select_destinations()
print(f"You have selected: {selected_destination}")


def select_class():
    print("________Class Options________")
    print("1.Economy")
    print("2.Business")
    class_option = int(input("Select your class (1-2): "))
    if class_option == 1:
        return "Economy"
    elif class_option == 2:
        return "Business"
    else:
        print("Invalid selection. Please try again.")
        return select_class()

selected_class = select_class()
print(f"You have selected: {selected_class}")


def calculate_fare(destination, travel_class):
    base_fare = 0
    if destination == "Hyderabad":
        base_fare = 5000
    elif destination == "Bangalore":
        base_fare = 6000
    elif destination == "Mumbai":
        base_fare = 7000
    elif destination == "Delhi":
        base_fare = 8000

    if travel_class == "Business":
        base_fare *= 1.5  # Business class is 50% more expensive

    return base_fare

fare = calculate_fare(selected_destination, selected_class)
print(f"Your total fare is: ₹{fare}")

def calculate_tax(fare):
    tax = fare*10/100
    return tax
tax = calculate_tax(fare)
print(f"Your tax is: ₹{tax}")

def display_ticket():
    print("________Ticket Details________")
    print(f"Destination: {selected_destination}")
    print(f"Class: {selected_class}")
    print(f"Fare: ₹{fare}")
    print(f"Tax: ₹{tax}")
    print(f"Total Amount: ₹{fare + tax}")
display_ticket()
