def hotel_cost(nights):
    return 140*nights
def plane_cost(city):
    if "Los Angles":
        return 475
    elif "New York":
        return 300
    elif "New Delhi":
        return 350
    elif "Tokyo":
        return 500
def rental_vehicle(days):
    if days>=7:
        return 40*days-50
    elif days>=5:
        return 40*days-20
    else:
        return 40*days
def total_cost(nights, city, days, expenditure):
    return hotel_cost(nights)+plane_cost(city)+rental_vehicle(days)+expenditure
nights = float(input("Enter the amount of nights you will stay at the hotel:"))
city = str(input("Enter the city you would like to go out of Los Angles, New York, New Delhi or Tokyo:"))
days = int(input("Enter the amount of days you will rent a vehicle:"))
expenditure = 500
print("The hotel cost was:", hotel_cost(nights))
print("The plane_cost was:", plane_cost(city))
print("The rental vehicle cost was:", rental_vehicle(days))
print("The total cost was", total_cost(nights, city, days, expenditure))

